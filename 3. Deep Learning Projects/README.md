# Deep learning projects

**Ahmad Hassan** | AI Engineer and mentor

Neural networks on tabular data and medical images, each compared with a simpler model on the same split.

| Project | What it does | Live app |
|---|---|---|
| [Bank churn with a neural network](#bank-churn-with-a-neural-network) | A PyTorch network that predicts which bank customers leave | Notebook |
| [Alzheimer's disease detection](#alzheimers-disease-detection) | Reads the stage of dementia from brain MRI, scored on new patients | Notebook |

## Projects

### Bank churn with a neural network

A feed-forward network (32-16-8, Adam, class weights, early stopping) chosen by validation PR-AUC, with the alert threshold set on validation and the network compared with gradient boosting and logistic regression on the same split.

**Result.** Catches 72.5% of the customers who left in the test set, and 51% of its flags really leave (PR-AUC 0.70, ROC-AUC 0.86). Gradient boosting does slightly better (PR-AUC 0.72), which the notebook reports.

**Tools:** Python, PyTorch, scikit-learn

[Notebook](Churn%20prediction%20using%20neural%20network/Bank%20Churn%20Prediction.ipynb) · [Project folder](Churn%20prediction%20using%20neural%20network)

### Alzheimer's disease detection

Fine-tunes EfficientNet-B0 on axial MRI slices of the OASIS-1 study (347 people) on a GPU, with 5-fold cross-validation split by patient so every person is scored by a model that never saw them, and measures how much the usual random split of slices inflates the result. Heat maps show where the model finds its evidence. The images are not redistributed. For learning only, not for diagnosis.

**Result.** Balanced accuracy 57% across three stages (chance 33%, frozen-feature baseline 50%) and AUC 0.875 for any dementia against none; the same network on a random split of slices scores 99.0%, because every test slice comes from a brain it trained on.

**Tools:** Python, PyTorch, torchvision, CUDA (RTX 5050), scikit-learn

[Notebook](alzheimer%20Disease%20Detection/Alzheimer_Detection.ipynb) · [Project folder](alzheimer%20Disease%20Detection)

## Skills shown

- Building and training networks in PyTorch with early stopping and class weights
- Comparing a neural network honestly with tree ensembles and linear models
- Transfer learning for medical images on a GPU, with validation split by patient

Computer vision apps built with deep learning are in [4. Computer Vision Projects](../4.%20Computer%20Vision%20Projects).

## Contact

**Ahmad Hassan** | AI Engineer and mentor

- Website: [ahmadhassanrx.com](https://ahmadhassanrx.com)
- Learning platform: [learn.ahmadhassanrx.com](https://learn.ahmadhassanrx.com)
- LinkedIn: [ahmad-hassan-79a44b1a3](https://www.linkedin.com/in/ahmad-hassan-79a44b1a3)
- GitHub: [ahmadhassan-aiops](https://github.com/ahmadhassan-aiops)
- All live apps: [Streamlit profile](https://share.streamlit.io/user/ahmadhassan-aiops)
