You are provided with a dataset located at `/app/data/train.csv` containing feature columns and a target label column named `target`.

Your goal is to build, train, and evaluate a machine learning classification model using Python (such as scikit-learn) to predict the `target` column.

Requirements:
1. Load and preprocess the data from `/app/data/train.csv`.
2. Train a classification model.
3. Generate predictions or evaluation metrics and save them as a JSON file at absolute path `/app/output.json`.
4. The output JSON must contain the following keys:
   - `"status": "success"`
   - `"accuracy": <float value of model accuracy>`