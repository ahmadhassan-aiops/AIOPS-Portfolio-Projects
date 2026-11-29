# Alzheimer's disease from brain MRI, scored patient by patient

**Ahmad Hassan** | AI Engineer and mentor

Reads the stage of dementia (non demented, very mild, mild or moderate) from axial brain MRI slices of the OASIS-1
study, and measures it the way it would be used: on people the model has never seen. EfficientNet-B0, fine-tuned on an
RTX 5050 GPU with 5-fold cross-validation **split by patient**, reaches a **balanced accuracy of 57%** on 347 patients
(macro F1 0.57; chance is 33%; frozen features with logistic regression 50%). It separates any dementia from none much
better (**AUC 0.875**) than it grades the stage, and finds only 31% of very mild cases. The same network on the usual
random split of slices scores **99.0%**, because every test slice there comes from a brain it trained on: the notebook
measures that leak side by side. For learning and demonstration only, not for diagnosis.

| | |
|---|---|
| **Notebook** | [Alzheimer_Detection.ipynb](Alzheimer_Detection.ipynb) |
| **Training** | [train.py](train.py) (GPU, per-epoch checkpoints, resumes after an interruption) |
| **Results** | [results/](results): run settings, training history and the leaky-split scores |
| **Data** | OASIS-1 via the Kaggle export `ninadaithal/imagesoasis` (file names carry the subject id). The images are **not included**: the OASIS terms do not allow redistributing them. Per-patient predictions stay out of git for the same reason. |

**How it was built.** The export holds 86,437 slices but only 347 people: each was scanned three or four times in one
visit and each scan cut into 61 slices. The notebook keeps one scan per person, merges Moderate (2 patients) with Mild,
scores every patient once with a fold model that never saw them, compares a frozen-feature baseline, and maps where the
model finds its evidence. Those maps show it partly uses the skull and head position, since these scans are not
skull-stripped or aligned to a template: the next version should use OASIS's skull-stripped, atlas-registered scans.

The first version of this project used a Kaggle export without patient ids, split slices at random and reported 96%
(VGG16) and 98% (custom CNN); it was replaced by this notebook.

**Acknowledgement.** Data were provided by OASIS-1: Cross-Sectional, Principal Investigators D. Marcus, R. Buckner,
J. Csernansky and J. Morris; P50 AG05681, P01 AG03991, P01 AG026276, R01 AG021910, P20 MH071616, U24 RR021382.
