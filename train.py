import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

X_train = pd.DataFrame(
    {"feature1": [1.5, 2.0, 1.8, 2.2], "feature2": [5.0, 5.2, 5.1, 4.9]}
)
y_train = [0, 1, 0, 1]

mlflow.set_experiment("mlops-quickstart")
with mlflow.start_run():
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)

    mlflow.log_param("n_estimators", 100)
    mlflow.sklearn.log_model(clf, "model")

    print("Model trained and logged successfully.")
