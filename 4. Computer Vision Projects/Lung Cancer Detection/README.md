# Lung Cancer Detection: from lung tissue images

From a square tile of H&E-stained lung tissue, name it benign tissue, adenocarcinoma or squamous cell carcinoma.
Split by original photo, so no test photo was seen in training in any form, EfficientNet-B0 fine-tuned from ImageNet
weights reads **97.6%** of 2,188 test tiles correctly (macro F1 **0.976**; 110 of 111 test photos), against 96.7% for
frozen features with logistic regression. No cancer tile was read as benign. Exported to ONNX (16 MB) with an exact
class activation map, it runs on CPU in the app. For learning and demonstration only, not for diagnosis.

| | |
|---|---|
| **Live app** | [lung-cancer-detection-application.streamlit.app](https://lung-cancer-detection-application.streamlit.app/) |
| **App code** | [ahmadhassan-aiops/lung-cancer-detection-application](https://github.com/ahmadhassan-aiops/lung-cancer-detection-application) (training in `train.py`) |
| **Notebook** | [Lung_Cancer_Detection.ipynb](Lung_Cancer_Detection.ipynb) |
| **Model** | [model/](model): `lung_cancer_detection.onnx`, `cam_weights.npy` and `metadata.json` (classes, split, scores, calibration) |
| **Data** | Not in git. The lung part of LC25000 (Borkowski et al., 2019, arXiv:1912.12142) and the photo groups from [LC25000-clean](https://github.com/GeorgeBatch/LC25000-clean) (`kaggle/lc25000_image_groups.csv`). Set `IMAGES` and `GROUPS` at the top of the notebook to run it. |

This replaces the earlier "Lungs cancer Prediction App" (a symptom table with 848 duplicate rows of 1,000 and a
reported 100% accuracy). The notebook explains why, and why most published scores on LC25000 are inflated.
