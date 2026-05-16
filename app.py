import os

import mlflow.sklearn
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

model_path = os.path.join(os.path.dirname(__file__), "model")
model = mlflow.sklearn.load_model(model_path)


class DataInput(BaseModel):
    feature1: float
    feature2: float


@app.post("/predict")
def predict(data: DataInput):
    df = pd.DataFrame([data.model_dump()])
    prediction = model.predict(df)
    return {"prediction": int(prediction[0])}


@app.get("/")
def health_check():
    return {"status": "API is operational"}
