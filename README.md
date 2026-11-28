# Credit Card Default Prediction: End-to-End ML Pipeline

Predicts whether a credit-card client will **default on next month's payment** from their credit limit, demographics, repayment status and bill/payment history (a 1,001-row Kaggle sample of the UCI "Default of Credit Card Clients" dataset, 21% positive class).

> The repository name says "fraud", but the task is payment-default prediction.

## What it does
- **Ingestion:** data stored in MongoDB Atlas, pulled into pandas, split into train/test (`src/components/ingestion.py`).
- **Preprocessing:** scikit-learn pipeline with `StandardScaler`, saved with `dill` (`src/components/processing.py`).
- **Model:** Random Forest (80 trees, depth 8), chosen after experiments in `notebook/EDA.ipynb` (`src/components/trainer.py`).
- **Serving:** Flask app. `GET /train` retrains; `/predict` takes a CSV upload and returns it with a predicted class column.
- **Delivery:** Dockerfile and a GitHub Actions workflow that builds the image and pushes it to Amazon ECR. The CI lint/test steps are placeholders.

## Run locally
```bash
pip install -r requirements.txt
export MONGODB_URI="mongodb+srv://<user>:<password>@<cluster>/"   # never commit credentials
python upload.py      # one-off: load notebook/ccFraud.csv into MongoDB
python app.py         # http://localhost:8089/train  and  /predict
```

## Limitations
- Small sample (1,001 rows) and accuracy-only evaluation on an imbalanced target; recall/F1 and class weighting would be the next step.
- Built in 2023 as part of the PW Skills Data Science Masters programme.

**Stack:** Python · pandas · scikit-learn · Flask · MongoDB · Docker · GitHub Actions · AWS ECR
