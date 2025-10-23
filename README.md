# **Iris Species Prediction API with FastAPI**

An end-to-end **Machine Learning Deployment Project** built using **FastAPI**.  
This project demonstrates how to train, save, and deploy a **Decision Tree Classifier** on the **Iris dataset**, enabling real-time predictions through a RESTful API.

---

## 🚀 **Overview**

This API predicts the **species of an Iris flower** based on four input measurements — *sepal length, sepal width, petal length,* and *petal width*.  
It serves as a lightweight, scalable demonstration of deploying ML models using **FastAPI** with **interactive Swagger documentation** for testing.

---

## ✨ **Features**

- 🌿 **Decision Tree Classifier** trained on the Iris dataset  
- ⚡ **FastAPI-based REST API** for fast predictions  
- 🧠 **Model persistence** using `joblib`  
- 🧾 **Interactive documentation** at `/docs`  
- 🔄 **Easy local setup and testing**

---

## 🛠️ **Tech Stack**

| Component | Description |
|------------|-------------|
| **Python** | Core programming language |
| **scikit-learn** | Machine learning model training |
| **FastAPI** | Framework for serving APIs |
| **Uvicorn** | ASGI server for running FastAPI |
| **joblib** | For model serialization and loading |

---

## ⚙️ **Setup and Run Locally**

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/iris-fastapi.git
cd iris-fastapi
2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Train and save the model
python model_training.py

4️⃣ Run the FastAPI application
uvicorn main:app --reload

5️⃣ Open the API documentation

Visit:

http://127.0.0.1:8000/docs

🌼 Example Request

POST Request:

{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}


Response:

{
  "predicted_species": "setosa"
}

🧩 Project Structure
📦 iris-fastapi
├── main.py                # FastAPI app file
├── model_training.py      # Script to train and save the model
├── iris_model.joblib      # Saved model file
├── requirements.txt       # Dependencies
└── README.md              # Project documentation

💡 Notes

This project was developed as part of my AI Engineering Internship Assignment,
focusing on deploying machine learning models efficiently using FastAPI.

📬 Contact

👨‍💻 Developed by: Vushakola Phanindra
🔗 LinkedIn: linkedin.com/in/vushakola-phanindra-144319298

💻 GitHub: github.com/vushakolaPhanindra
