# Deep learning projects

**Ahmad Hassan** | AI Engineer and mentor

Neural networks on tabular data and medical images, each compared with a simpler model on the same split.

| Project | What it does | Live app |
|---|---|---|
| [Bank churn with a neural network](#bank-churn-with-a-neural-network) | A PyTorch network that predicts which bank customers leave | Notebook |
| [Alzheimer's disease detection](#alzheimers-disease-detection) | Classifies brain MRI slices by dementia stage | Notebook |

## Projects

### Bank churn with a neural network

A feed-forward network (32-16-8, Adam, class weights, early stopping) chosen by validation PR-AUC, with the alert threshold set on validation and the network compared with gradient boosting and logistic regression on the same split.

**Result.** Catches 72.5% of the customers who left in the test set, and 51% of its flags really leave (PR-AUC 0.70, ROC-AUC 0.86). Gradient boosting does slightly better (PR-AUC 0.72), which the notebook reports.

**Tools:** Python, PyTorch, scikit-learn

[Notebook](Churn%20prediction%20using%20neural%20network/Bank%20Churn%20Prediction.ipynb) · [Project folder](Churn%20prediction%20using%20neural%20network)

### Alzheimer's disease detection

A first version that classifies preprocessed brain MRI slices into four dementia stages (non, very mild, mild and moderate) with VGG16 transfer learning and an experimental CNN. A new version, split by patient so that no person's scans appear in both training and test, is in progress.

**Tools:** Python, TensorFlow / Keras, VGG16

[Notebook](alzheimer%20Disease%20Detection/alzheimer%20.ipynb) · [Project folder](alzheimer%20Disease%20Detection)

## Skills shown

- Building and training networks in PyTorch with early stopping and class weights
- Comparing a neural network honestly with tree ensembles and linear models
- Transfer learning for medical images

Computer vision apps built with deep learning are in [4. Computer Vision Projects](../4.%20Computer%20Vision%20Projects).

## Contact

**Ahmad Hassan** | AI Engineer and mentor

- Website: [ahmadhassanrx.com](https://ahmadhassanrx.com)
- Learning platform: [learn.ahmadhassanrx.com](https://learn.ahmadhassanrx.com)
- LinkedIn: [ahmad-hassan-79a44b1a3](https://www.linkedin.com/in/ahmad-hassan-79a44b1a3)
- GitHub: [ahmadhassan-aiops](https://github.com/ahmadhassan-aiops)
- All live apps: [Streamlit profile](https://share.streamlit.io/user/ahmadhassan-aiops)
