# Computer vision projects

**Ahmad Hassan** | AI Engineer and mentor

Image classifiers fine-tuned from ImageNet weights, compared with a frozen-feature baseline, calibrated, exported to ONNX and served on CPU in live apps.

Free Streamlit apps sleep when nobody has used them for a while, so the first visit can take up to a minute to wake. Each app's own repository holds the code, the saved model, a training script and tests.

| Project | What it does | Live app |
|---|---|---|
| [SproutCheck](#sproutcheck) | Names 12 seedling species and says crop or weed | [Open](https://sproutcheck-seedling-classifier-application.streamlit.app/) |
| [Lung Cancer Detection](#lung-cancer-detection) | Reads lung tissue images as benign or one of two cancers | [Open](https://lung-tissue-cancer-detection.streamlit.app/) |

## Projects

### SproutCheck

From one top-down photo of a seedling, names its species among 12 (three crops, nine weeds) and says whether to keep it or remove it. Fine-tuned EfficientNet-B0 compared with frozen features and logistic regression, temperature-scaled and exported to ONNX.

**Result.** 97.2% of 713 held-out photos named correctly (macro F1 0.969), against 82.9% for the frozen baseline; only 3 photos were a crop called a weed or the reverse.

**Tools:** Python, PyTorch, torchvision, ONNX Runtime, Streamlit

[Live app](https://sproutcheck-seedling-classifier-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/sproutcheck-seedling-classifier-application) · [Notebook](plant-seedling-classification-model/Seedling_Classification.ipynb) · [Project folder](plant-seedling-classification-model)

### Lung Cancer Detection

From an H&E-stained lung tissue image, names it benign tissue, adenocarcinoma or squamous cell carcinoma, and shows where the evidence is with a class activation map. The data is split by original photo, because the public dataset's images are augmented copies of 750 photos and a random split leaks. For learning and demonstration only, not for diagnosis.

**Result.** 97.6% of 2,188 test tiles correct (macro F1 0.976) and 110 of 111 test photos; no cancer tile was read as benign.

**Tools:** Python, PyTorch, torchvision, ONNX Runtime, Streamlit

[Live app](https://lung-tissue-cancer-detection.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/lung-cancer-detection-application) · [Notebook](Lung%20Cancer%20Detection/Lung_Cancer_Detection.ipynb) · [Project folder](Lung%20Cancer%20Detection)

## Skills shown

- Transfer learning with EfficientNet in PyTorch, with augmentation and per-epoch checkpoints
- Splits that prevent leakage between near-duplicate images
- Temperature scaling and checking that confidence matches accuracy
- Class activation maps that show what the model looked at
- ONNX export so apps run without PyTorch

## Contact

**Ahmad Hassan** | AI Engineer and mentor

- Website: [ahmadhassanrx.com](https://ahmadhassanrx.com)
- Learning platform: [learn.ahmadhassanrx.com](https://learn.ahmadhassanrx.com)
- LinkedIn: [ahmad-hassan-79a44b1a3](https://www.linkedin.com/in/ahmad-hassan-79a44b1a3)
- GitHub: [ahmadhassan-aiops](https://github.com/ahmadhassan-aiops)
- All live apps: [Streamlit profile](https://share.streamlit.io/user/ahmadhassan-aiops)
