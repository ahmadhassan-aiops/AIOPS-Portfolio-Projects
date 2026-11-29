# Machine learning projects

**Ahmad Hassan** | AI Engineer and mentor

End-to-end machine learning on tabular and time series data: problem framing, exploratory analysis, leak-free validation, model comparison against a baseline, threshold choice for the business decision, and explanations. Most of these projects are live apps, and every notebook was audited and re-run so its outputs are real.

Free Streamlit apps sleep when nobody has used them for a while, so the first visit can take up to a minute to wake. Each app's own repository holds the code, the saved model, a training script and tests.

| Project | What it does | Live app |
|---|---|---|
| [Bank Churn Radar](#bank-churn-radar) | Flags credit card customers likely to close their card | [Open](https://bank-churn-radar-application.streamlit.app/) |
| [Beta Bank Retention Desk](#beta-bank-retention-desk) | Ranks bank customers by deposits at risk of leaving | [Open](https://beta-retention-desk-application.streamlit.app/) |
| [LoanLift](#loanlift) | Targets a personal loan campaign at the customers who will say yes | [Open](https://loanlift-campaign-application.streamlit.app/) |
| [StrokeScope](#strokescope) | Screens patients for stroke risk from routine health data | [Open](https://strokescope-screening-application.streamlit.app/) |
| [FairTag](#fairtag) | Values a used car with a price range | [Open](https://fairtag-car-valuation-application.streamlit.app/) |
| [RankCast](#rankcast) | Forecasts airport taxi orders 1 to 24 hours ahead | [Open](https://rankcast-demand-forecast-application.streamlit.app/) |
| [WellScout](#wellscout) | Chooses the oil region with the best profit at an acceptable risk | [Open](https://wellscout-region-selection-application.streamlit.app/) |
| [TurboLife](#turbolife) | Predicts a jet engine's remaining useful life | [Open](https://turbolife-engine-health-application.streamlit.app/) |
| [Predictive maintenance](#predictive-maintenance) | Warns which devices will fail in the next week | Notebook |
| [Mobile plan recommendation](#mobile-plan-recommendation) | Recommends the Smart or Ultra plan from usage | Notebook |
| [Gold recovery prediction](#gold-recovery-prediction) | Predicts gold recovery from ore processing data | Notebook |
| [Insurance benefits](#insurance-benefits) | Similar customers, benefit prediction and data masking | Notebook |
| [Microsoft marketplace segments](#microsoft-marketplace-segments) | Publisher segments and what drives revenue | Notebook |

## Projects

### Bank Churn Radar

Predicts which credit card customers will leave, explains each score with SHAP and turns it into a call, watch or clear decision for a retention team.

**Result.** On 2,026 held-out customers it catches 94% of churners, and 84% of the customers it flags really churn (PR-AUC 0.968).

**Tools:** Python, scikit-learn, XGBoost, SHAP, Streamlit

[Live app](https://bank-churn-radar-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/bank-churn-radar-application) · [Notebook](Bank%20churners%20project/bank%20churners.ipynb) · [Project folder](Bank%20churners%20project)

### Beta Bank Retention Desk

Predicts which bank customers will leave and ranks them by the deposits at risk, comparing SMOTE, undersampling, class weights and threshold moving inside cross-validation.

**Result.** Test F1 0.631 against a project target of 0.59, AUC-ROC 0.864, calibrated probabilities.

**Tools:** Python, scikit-learn, XGBoost, imbalanced-learn, SHAP, Streamlit

[Live app](https://beta-retention-desk-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/beta-retention-desk-application) · [Notebook](customer%20attrition%20at%20Beta%20Bank%20using%20ML/customer%20attrition%20at%20Beta%20Bank%20using%20ML.ipynb) · [Project folder](customer%20attrition%20at%20Beta%20Bank%20using%20ML)

### LoanLift

Ranks a bank's depositors by their chance of accepting a personal loan and plans the campaign by profit: who to contact, what it costs and what it brings in.

**Result.** On 1,000 held-out customers it finds 97% of the buyers, 90% of the customers it targets take the loan (PR-AUC 0.991), and the top 10% of scores hold 97% of the buyers.

**Tools:** Python, scikit-learn, XGBoost, decision trees, SHAP, Streamlit

[Live app](https://loanlift-campaign-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/loanlift-campaign-application) · [Notebook](ML%20project%20%28Bank%20Loan%20Model%29/PG_AIML_ML_Project_full_code_notebook.ipynb) · [Project folder](ML%20project%20%28Bank%20Loan%20Model%29)

### StrokeScope

A calibrated stroke risk screen with two lines (check and priority) chosen out of fold, a results table for every patient and an analysis of who the model still misses.

**Result.** Finds 42 of the 50 stroke patients in the test set (recall 84%), AUC-ROC 0.839. About 1 flagged patient in 8 had a stroke, 2.5 times the base rate.

**Tools:** Python, scikit-learn, logistic regression, KNN imputation, Streamlit

[Live app](https://strokescope-screening-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/strokescope-screening-application) · [Notebook](Stroke%20Prediction/Stroke%20data%20Analysis%20%2B%20Stroke%20Prediction%20model%20%28Complete%20code%20with%20loops%20based%20graph%29.ipynb) · [Project folder](Stroke%20Prediction)

### FairTag

Prices a used car from its listing details, with an 80% price range, an itemised build-up of the price and a deal finder for underpriced ads. Six models compared on quality, speed and training time.

**Result.** On 61,861 held-out ads: RMSE €1,502, R² 0.891, and the 80% range holds 80.3% of real asking prices.

**Tools:** Python, LightGBM, XGBoost, CatBoost, scikit-learn, SHAP, Streamlit

[Live app](https://fairtag-car-valuation-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/fairtag-car-valuation-application) · [Notebook](Rusty%20Bargain%20Company%20ML%20Model%20To%20Attract%20New%20Buyers%20For%20The%20Used%20Cars/Rusty%20Bargain%20Company%20ML%20Model%20To%20Attract%20New%20Buyers%20For%20The%20Used%20Cars.ipynb) · [Project folder](Rusty%20Bargain%20Company%20ML%20Model%20To%20Attract%20New%20Buyers%20For%20The%20Used%20Cars)

### RankCast

One ridge regression per horizon forecasts hourly taxi orders at an airport, with lag and rolling features, time-ordered cross-validation and an 80% forecast range.

**Result.** Next-hour RMSE 34.8 orders on the held-out weeks, against the brief's limit of 48 and 39.5 for repeating the same hour last week. The 80% range holds 81.7% of actual counts.

**Tools:** Python, scikit-learn, time series features, Streamlit

[Live app](https://rankcast-demand-forecast-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/rankcast-demand-forecast-application) · [Notebook](Forecasting%20Orders%20of%20Sweet%20Lift%20Taxi%20Company%20Using%20ML/Forecasting%20Orders%20of%20Sweet%20Lift%20Taxi%20Company%20Using%20ML.ipynb) · [Project folder](Forecasting%20Orders%20of%20Sweet%20Lift%20Taxi%20Company%20Using%20ML)

### WellScout

Picks one of three regions for 200 new wells by simulating 10,000 surveys with a bootstrap, under a $100 million budget and a risk of loss below 2.5%, and shows how the choice depends on the model.

**Result.** Linear regression picks region 1 ($4.8M mean profit, risk 0.9%); LightGBM, which captures region 2's curved pattern, picks region 2 ($6.6M, risk 0.8%).

**Tools:** Python, scikit-learn, LightGBM, bootstrap simulation, Streamlit

[Live app](https://wellscout-region-selection-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/wellscout-region-selection-application) · [Notebook](optimal%20oil%20well%20location%20selection%20using%20ML/optimal%20oil%20well%20location%20selection%20using%20ML.ipynb) · [Project folder](optimal%20oil%20well%20location%20selection%20using%20ML)

### TurboLife

Reads each turbofan engine's sensor history (NASA C-MAPSS FD001) and predicts how many flight cycles it has left, with a safe-life range that sorts engines into ground, plan or fly.

**Result.** Test RMSE 13.8 cycles (MAE 9.8) against 41.9 for an average-life baseline; none of the 16 test engines within 20 cycles of failure is cleared to fly.

**Tools:** Python, LightGBM, scikit-learn (GroupKFold), SHAP, Streamlit

[Live app](https://turbolife-engine-health-application.streamlit.app/) · [App code](https://github.com/ahmadhassan-aiops/turbolife-engine-health-application) · [Notebook](RLU%20jet%20prediction/RUL_Safety_Application.ipynb) · [Project folder](RLU%20jet%20prediction)

### Predictive maintenance

A daily risk score for 1,169 devices from nine telemetry readings: from everything known about a device up to today, will it fail in the next 7 days? Features use only the past, and the split is by device.

**Result.** A random forest flags 15 of 26 test failures in the week before they happen, at about 0.8 alerts a day for 291 devices (31% of alerts are real), with fewer false alarms than a hand rule on the failure counters.

**Tools:** Python, pandas, scikit-learn (random forest, grouped cross-validation)

[Notebook](Maintenance%20cost%20reduction%20through%20predictive%20techniques/Predictive_Maintenance.ipynb) · [Project folder](Maintenance%20cost%20reduction%20through%20predictive%20techniques)

### Mobile plan recommendation

Classifies a telecom subscriber's month of calls, minutes, messages and internet traffic into the plan that suits them, with candidates compared by cross-validation and the test set used once.

**Result.** A tuned SVM recommends the right plan for 81.1% of held-out customers, against 69.4% for always recommending Smart and the required 75%.

**Tools:** Python, scikit-learn (SVM, random forest, gradient boosting)

[Notebook](Mobile%20company%20users%20classification%20model/mobile%20company%20users%20classification%20model.ipynb) · [Project folder](Mobile%20company%20users%20classification%20model)

### Gold recovery prediction

Predicts rougher and final gold recovery from the process inputs of a flotation plant, scored with a weighted sMAPE (25% rougher, 75% final), after checking the recovery formula and how metals concentrate through the stages.

**Result.** A random forest scores a weighted sMAPE of 6.65 on the test period, against 7.38 for always predicting the training median: about 10% less error.

**Tools:** Python, pandas, scikit-learn

[Notebook](Predict%20recovery%20of%20gold%20during%20mining%20proces%20using%20ML/Predict%20recovery%20of%20gold%20during%20mining%20proces%20using%20ML.ipynb) · [Project folder](Predict%20recovery%20of%20gold%20during%20mining%20proces%20using%20ML)

### Insurance benefits

Four tasks on insurance customers: find similar customers with kNN, predict whether a customer will receive a benefit, predict the number of benefits, and mask personal data with a matrix transformation that leaves linear regression unchanged (proved and checked).

**Result.** Scaled kNN predicts whether a customer receives any benefit with a test F1 of 0.91, against at most 0.21 for a random model.

**Tools:** Python, NumPy, scikit-learn (kNN, linear regression), linear algebra

[Notebook](Regression%20Analysis%20on%20Insurance%20Benifits%20Data/Regression%20Analysis%20on%20Insurance%20Benifits%20Data.ipynb) · [Project folder](Regression%20Analysis%20on%20Insurance%20Benifits%20Data)

### Microsoft marketplace segments

A client project on Microsoft commercial marketplace billing (467,875 rows, 2,397 publishers): K-Means segments of publishers, and which listing attributes, known without looking at revenue, tell a top-earning publisher apart. The client data is private and not included.

**Result.** Five segments, from 186 leaders with 65% of revenue to two no-revenue groups; listing attributes alone predict a top-quarter publisher with ROC-AUC 0.77.

**Tools:** Python, pandas, scikit-learn (K-Means, feature selection)

[Notebook](Clustering%20and%20Faeture%20Selection%20of%20Microsoft%20SaaS%20Products/Feature_selection_project_%28Finalized%29.ipynb) · [Project folder](Clustering%20and%20Faeture%20Selection%20of%20Microsoft%20SaaS%20Products)

## Skills shown

- Classification, regression, forecasting and risk simulation with scikit-learn, XGBoost and LightGBM
- Validation that matches how a model is used: grouped by device or engine, time-ordered, or stratified, with the test set scored once
- Imbalanced data: class weights, resampling inside cross-validation and thresholds chosen out of fold
- Calibrated probabilities, prediction ranges and SHAP explanations
- Turning a model into a deployed app with tests and CI

## Contact

**Ahmad Hassan** | AI Engineer and mentor

- Website: [ahmadhassanrx.com](https://ahmadhassanrx.com)
- Learning platform: [learn.ahmadhassanrx.com](https://learn.ahmadhassanrx.com)
- LinkedIn: [ahmad-hassan-79a44b1a3](https://www.linkedin.com/in/ahmad-hassan-79a44b1a3)
- GitHub: [ahmadhassan-aiops](https://github.com/ahmadhassan-aiops)
- All live apps: [Streamlit profile](https://share.streamlit.io/user/ahmadhassan-aiops)
