from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
# Load the model
model = joblib.load("iris_model.pkl")
# Define input schema
class IrisRequest(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float
# Class labels
labels = ['setosa', 'versicolor', 'virginica']
# Initialize FastAPI app
app = FastAPI(title="Iris Species Prediction API", version="1.0")
@app.post("/predict")
def predict_species(data: IrisRequest):
    features = np.array([[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]])
    prediction = model.predict(features)[0]
    predicted_species = labels[prediction]
    return {"predicted_species": predicted_species}
