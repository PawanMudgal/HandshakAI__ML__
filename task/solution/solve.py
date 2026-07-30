import json
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

def main():
    # Ensure app directory exists
    os.makedirs("/app", exist_ok=True)
    
    # Path to the dataset (will be provided via Docker/environment)
    data_path = "/app/data/train.csv"
    
    # Fallback/creation if running locally without data yet
    if not os.path.exists(data_path):
        os.makedirs(os.path.dirname(data_path), exist_ok=True)
        # Create a dummy dataset for local validation testing
        from sklearn.datasets import make_classification
        X, y = make_classification(n_samples=100, n_features=5, random_state=42)
        df = pd.DataFrame(X, columns=[f"feature_{i}" for i in range(5)])
        df["target"] = y
        df.to_csv(data_path, index=False)

    # Load data
    df = pd.read_csv(data_path)
    X = df.drop(columns=["target"])
    y = df["target"]

    # Train/Test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    preds = model.predict(X_test)
    acc = float(accuracy_score(y_test, preds))

    # Write output JSON to absolute path required by instruction.md
    output_data = {
        "status": "success",
        "accuracy": acc
    }
    
    with open("/app/output.json", "w") as f:
        json.dump(output_data, f, indent=4)

if __name__ == "__main__":
    main()