# Iris Species Prediction API with FastAPI

This project is about deploying a machine learning model using FastAPI.  
I trained a simple Decision Tree classifier on the Iris dataset and created a REST API that predicts flower species from measurements.

The API is built with FastAPI and can be tested using the built-in Swagger docs.

---
## Features
- Train and save an Iris classifier (Decision Tree)
- FastAPI app to serve predictions
- Interactive API docs at `/docs`

---
##How to run locally
Install dependencies:
pip install -r requirements.txt
2️ Train and save the model:

bash
Copy
Edit
python model_training.py
3️ Start the FastAPI app:

bash
Copy
Edit
uvicorn main:app --reload
4 Open your browser and test the API at:

arduino
Copy
Edit
http://127.0.0.1:8000/docs
 Example request
json
Copy
Edit
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
Response:

json
Copy
Edit
{
  "predicted_species": "setosa"
}
Tech stack
Python

scikit-learn

FastAPI

Uvicorn

joblib

Notes
This was done as part of my AI Engineering internship assignment
to learn how to deploy ML models with FastAPI.

