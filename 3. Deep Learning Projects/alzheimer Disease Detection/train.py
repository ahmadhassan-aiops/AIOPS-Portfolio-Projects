"""Alzheimer's stage from brain MRI slices (OASIS-1), scored by patient.

Usage (GPU environment):
    python train.py --images W:/archive/oasis --work W:/archive/oasis_work

The images are the Kaggle "imagesoasis" export of OASIS-1 (61 axial slices per scan, file names carry the subject id).
They are not redistributed: keep them outside this repository. Outputs that are safe to publish go to ./results.

Steps
1. One scan per patient (first session, first acquisition): the other acquisitions are repeats of the same visit.
2. Classes: Non demented, Very mild, Mild or moderate (Moderate has only 2 patients, so it is merged with Mild).
3. Honest estimate: 5-fold cross-validation split by patient, stratified by class. Each fold fine-tunes EfficientNet-B0,
   picks its epoch on validation patients taken from the training folds, and scores the held-out patients once.
   A patient's prediction is the mean of the probabilities over their 61 slices.
4. Baseline: frozen ImageNet EfficientNet-B0 features averaged per patient + logistic regression, same folds.
5. The leak: the same network trained on a random 80/20 split of slices (patients in both parts), scored per slice.
Checkpoints are written after every epoch, so an interrupted run resumes where it stopped.
"""
from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F
from PIL import Image
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from torchvision import models

SEED = 42
H, W = 192, 384  # slices are 248 x 496 (height x width); halved, keeping the shape
EPOCHS = 10
BATCH = 64
FOLDS = 5
CLASSES = ["Non demented", "Very mild", "Mild or moderate"]
FOLDER_TO_CLASS = {"Non Demented": 0, "Very mild Dementia": 1, "Mild Dementia": 2, "Moderate Dementia": 2}
NAME = re.compile(r"(OAS1_\d{4})_(MR\d)_mpr-(\d)_(\d+)\.jpg")
MEAN = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
STD = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)
DEV = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def log(msg: str, path: Path) -> None:
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")


# ---------------------------------------------------------------- data
def index(images: Path) -> pd.DataFrame:
    rows = []
    for folder, label in FOLDER_TO_CLASS.items():
        for f in (images / folder).iterdir():
            m = NAME.fullmatch(f.name)
            if m:
                rows.append(dict(path=str(f), patient=m[1], session=m[2], mpr=int(m[3]), slice=int(m[4]),
                                 folder=folder, label=label))
    df = pd.DataFrame(rows)
    first = df.groupby("patient")[["session", "mpr"]].min().reset_index()
    first = df.merge(first, on=["patient", "session", "mpr"])
    return first.sort_values(["patient", "slice"]).reset_index(drop=True)


def load(df: pd.DataFrame, cache: Path) -> np.ndarray:
    if cache.exists():
        arr = np.load(cache, mmap_mode=None)
        if len(arr) == len(df):
            return arr
    arr = np.empty((len(df), H, W), dtype=np.uint8)
    for i, p in enumerate(df["path"]):
        arr[i] = np.asarray(Image.open(p).convert("L").resize((W, H), Image.BILINEAR))
    np.save(cache, arr)
    return arr


def to_input(x: torch.Tensor, train: bool) -> torch.Tensor:
    """uint8 (N, H, W) on GPU -> normalised (N, 3, H, W), with augmentation when training."""
    x = x.float().div_(255).unsqueeze(1)
    if train:
        n = x.shape[0]
        ang = (torch.rand(n, device=x.device) - 0.5) * (2 * np.pi * 10 / 360)
        scale = 1 + (torch.rand(n, device=x.device) - 0.5) * 0.2
        tx, ty = [(torch.rand(n, device=x.device) - 0.5) * 0.1 for _ in range(2)]
        flip = torch.where(torch.rand(n, device=x.device) < 0.5, -1.0, 1.0)  # up-down = the brain's left-right
        cos, sin = torch.cos(ang) / scale, torch.sin(ang) / scale
        theta = torch.stack([torch.stack([cos, -sin, tx], 1), torch.stack([sin * flip, cos * flip, ty], 1)], 1)
        grid = F.affine_grid(theta, list(x.shape), align_corners=False)
        x = F.grid_sample(x, grid, align_corners=False)
        x = x * (1 + (torch.rand(n, 1, 1, 1, device=x.device) - 0.5) * 0.3) + \
            (torch.rand(n, 1, 1, 1, device=x.device) - 0.5) * 0.1
        x = x.clamp_(0, 1)
    x = x.expand(-1, 3, -1, -1)
    return (x - MEAN.to(x.device)) / STD.to(x.device)


# ---------------------------------------------------------------- model
def network() -> nn.Module:
    net = models.efficientnet_b0(weights=models.EfficientNet_B0_Weights.IMAGENET1K_V1)
    net.classifier[1] = nn.Linear(net.classifier[1].in_features, len(CLASSES))
    return net


@torch.no_grad()
def predict(net: nn.Module, x: torch.Tensor) -> np.ndarray:
    net.eval()
    out = []
    for i in range(0, len(x), 256):
        with torch.autocast("cuda", dtype=torch.float16, enabled=DEV.type == "cuda"):
            out.append(torch.softmax(net(to_input(x[i:i + 256].to(DEV), False)).float(), 1).cpu())
    return torch.cat(out).numpy()


def by_patient(probs: np.ndarray, patients: np.ndarray) -> pd.DataFrame:
    frame = pd.DataFrame(probs, columns=CLASSES)
    frame["patient"] = patients
    return frame.groupby("patient", sort=True)[CLASSES].mean()


def macro_f1(y: np.ndarray, p: np.ndarray) -> float:
    from sklearn.metrics import f1_score
    return float(f1_score(y, p, average="macro"))


def train_run(tag: str, x: torch.Tensor, y: np.ndarray, groups: np.ndarray, tr: np.ndarray, va: np.ndarray,
              work: Path, logf: Path, patient_level: bool) -> nn.Module:
    """Fine-tune on rows `tr`, keep the epoch with the best validation macro F1 on rows `va`."""
    ckpt, best_path = work / f"{tag}_last.pt", work / f"{tag}_best.pt"
    torch.manual_seed(SEED)
    net = network().to(DEV)
    opt = torch.optim.AdamW(net.parameters(), lr=3e-4, weight_decay=1e-4)
    steps = EPOCHS * int(np.ceil(len(tr) / BATCH))
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=3e-4, total_steps=steps, pct_start=0.15)
    scaler = torch.amp.GradScaler(enabled=DEV.type == "cuda")
    counts = np.bincount(y[tr], minlength=len(CLASSES))
    weight = torch.tensor((counts.sum() / counts) ** 0.5, dtype=torch.float32, device=DEV)
    weight = weight / weight.mean()
    start, best, history = 0, -1.0, []
    if ckpt.exists():
        state = torch.load(ckpt, map_location=DEV, weights_only=False)
        net.load_state_dict(state["net"]); opt.load_state_dict(state["opt"])
        sched.load_state_dict(state["sched"]); scaler.load_state_dict(state["scaler"])
        start, best, history = state["epoch"] + 1, state["best"], state["history"]
        log(f"{tag}: resuming at epoch {start + 1}", logf)
    rng = np.random.default_rng(SEED)
    for _ in range(start):
        rng.permutation(len(tr))
    yt = torch.from_numpy(y)
    for epoch in range(start, EPOCHS):
        t0, net = time.time(), net.train()
        order, total = tr[rng.permutation(len(tr))], 0.0
        for i in range(0, len(order), BATCH):
            idx = order[i:i + BATCH]
            xb, yb = to_input(x[idx].to(DEV, non_blocking=True), True), yt[idx].to(DEV)
            with torch.autocast("cuda", dtype=torch.float16, enabled=DEV.type == "cuda"):
                loss = F.cross_entropy(net(xb), yb, weight=weight, label_smoothing=0.05)
            opt.zero_grad(set_to_none=True)
            scaler.scale(loss).backward(); scaler.step(opt); scaler.update(); sched.step()
            total += loss.item() * len(idx)
        probs = predict(net, x[va])
        if patient_level:
            pp = by_patient(probs, groups[va])
            truth = pd.Series(y[va], index=groups[va]).groupby(level=0).first().loc[pp.index].to_numpy()
            score = macro_f1(truth, pp.to_numpy().argmax(1))
        else:
            score = macro_f1(y[va], probs.argmax(1))
        history.append(dict(epoch=epoch + 1, loss=total / len(tr), val_macro_f1=score, seconds=time.time() - t0))
        if score > best:
            best = score
            torch.save(net.state_dict(), best_path)
        torch.save(dict(net=net.state_dict(), opt=opt.state_dict(), sched=sched.state_dict(),
                        scaler=scaler.state_dict(), epoch=epoch, best=best, history=history), ckpt)
        log(f"{tag}: epoch {epoch + 1}/{EPOCHS} loss {total / len(tr):.4f} val macro F1 {score:.3f} "
            f"({time.time() - t0:.0f}s)", logf)
    net.load_state_dict(torch.load(best_path, map_location=DEV, weights_only=True))
    (work / f"{tag}_history.json").write_text(json.dumps(history, indent=1))
    return net


@torch.no_grad()
def features(x: torch.Tensor) -> np.ndarray:
    net = models.efficientnet_b0(weights=models.EfficientNet_B0_Weights.IMAGENET1K_V1).to(DEV).eval()
    out = []
    for i in range(0, len(x), 256):
        with torch.autocast("cuda", dtype=torch.float16, enabled=DEV.type == "cuda"):
            f = net.avgpool(net.features(to_input(x[i:i + 256].to(DEV), False))).flatten(1)
        out.append(f.float().cpu())
    return torch.cat(out).numpy()


# ---------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--results", type=Path, default=Path(__file__).parent / "results")
    a = ap.parse_args()
    a.work.mkdir(parents=True, exist_ok=True); a.results.mkdir(parents=True, exist_ok=True)
    logf = a.work / "train_log.txt"
    log(f"device {DEV} ({torch.cuda.get_device_name(0) if DEV.type == 'cuda' else 'cpu'})", logf)

    df = index(a.images)
    x_np = load(df, a.work / f"slices_{H}x{W}.npy")
    x = torch.from_numpy(x_np).pin_memory() if DEV.type == "cuda" else torch.from_numpy(x_np)
    y, groups = df["label"].to_numpy(), df["patient"].to_numpy()
    patients = df.groupby("patient").agg(label=("label", "first"), folder=("folder", "first")).reset_index()
    log(f"{len(patients)} patients, {len(df)} slices; patients per class "
        f"{patients['label'].value_counts().sort_index().tolist()}", logf)

    # 1. patient-level cross-validation
    skf = StratifiedKFold(FOLDS, shuffle=True, random_state=SEED)
    oof = []
    for k, (tr_p, te_p) in enumerate(skf.split(patients, patients["label"])):
        out_csv = a.work / f"fold{k}_test.csv"
        if out_csv.exists():
            oof.append(pd.read_csv(out_csv, index_col=0)); continue
        trp = patients.iloc[tr_p]
        fit_p, val_p = train_test_split(trp["patient"], test_size=0.15, stratify=trp["label"], random_state=SEED)
        rows = lambda ids: np.flatnonzero(np.isin(groups, np.asarray(ids)))  # noqa: E731
        net = train_run(f"fold{k}", x, y, groups, rows(fit_p), rows(val_p), a.work, logf, True)
        te_rows = rows(patients.iloc[te_p]["patient"])
        pp = by_patient(predict(net, x[te_rows]), groups[te_rows])
        pp["fold"] = k
        pp.to_csv(out_csv); oof.append(pp)
        del net; torch.cuda.empty_cache()
    oof = pd.concat(oof).join(patients.set_index("patient")[["label", "folder"]])
    oof["pred"] = oof[CLASSES].to_numpy().argmax(1)
    oof.to_csv(a.results / "patient_predictions.csv")

    # 2. frozen-feature baseline on the same folds
    base_csv = a.work / "baseline.csv"
    if not base_csv.exists():
        f = pd.DataFrame(features(x)).groupby(groups).mean()
        fy = patients.set_index("patient").loc[f.index, "label"].to_numpy()
        pred = np.empty(len(f), dtype=int)
        for tr_p, te_p in skf.split(patients, patients["label"]):
            ids_tr, ids_te = patients.iloc[tr_p]["patient"], patients.iloc[te_p]["patient"]
            clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=5000, class_weight="balanced"))
            clf.fit(f.loc[ids_tr], patients.set_index("patient").loc[ids_tr, "label"])
            pred[f.index.get_indexer(ids_te)] = clf.predict(f.loc[ids_te])
        pd.DataFrame({"label": fy, "pred": pred}, index=f.index).to_csv(base_csv)
    pd.read_csv(base_csv, index_col=0).to_csv(a.results / "baseline_predictions.csv")

    # 3. the leak: random split of slices
    leak_json = a.work / "leaky.json"
    if not leak_json.exists():
        tr, te = train_test_split(np.arange(len(df)), test_size=0.2, stratify=y, random_state=SEED)
        fit, val = train_test_split(tr, test_size=0.15, stratify=y[tr], random_state=SEED)
        net = train_run("leaky", x, y, groups, fit, val, a.work, logf, False)
        probs = predict(net, x[te])
        shared = float(np.isin(groups[te], groups[tr]).mean())
        leak_json.write_text(json.dumps(dict(
            slice_accuracy=float((probs.argmax(1) == y[te]).mean()), slice_macro_f1=macro_f1(y[te], probs.argmax(1)),
            test_slices=int(len(te)), test_slices_whose_patient_is_in_training=shared), indent=1))
        del net; torch.cuda.empty_cache()
    (a.results / "leaky_split.json").write_text(leak_json.read_text())

    hist = {p.stem.replace("_history", ""): json.loads(p.read_text()) for p in sorted(a.work.glob("*_history.json"))}
    (a.results / "training_history.json").write_text(json.dumps(hist, indent=1))
    (a.results / "run.json").write_text(json.dumps(dict(
        patients=int(len(patients)), slices=int(len(df)), classes=CLASSES, image_size=[H, W], epochs=EPOCHS,
        batch=BATCH, folds=FOLDS, seed=SEED, device=torch.cuda.get_device_name(0) if DEV.type == "cuda" else "cpu",
        torch=torch.__version__), indent=1))
    log("done", logf)


if __name__ == "__main__":
    main()
