# Bengaluru House Price Prediction

A Machine Learning project that predicts house prices in Bengaluru based on property details such as location, total square footage, number of bedrooms, bathrooms, and balconies.

## Project Overview

This project uses a trained Machine Learning model to estimate house prices in Bengaluru.

It provides two ways to make predictions:
- **Streamlit:** An interactive web application.
- **FastAPI:** A REST API for sending property details and receiving price predictions.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- FastAPI
- Uvicorn
- Pickle
- Git and GitHub

## Project Structure

```text
Bengaluru_House_Price/
│
├── 01_data_exploration.ipynb
├── app.py
├── main.py
├── house_price_model.pkl
├── model_columns.pkl
└── .gitignore
```

## Run the Streamlit Application

Open the terminal in the project folder and run:

```bash
streamlit run app.py
```

## Run the FastAPI Application

Run:

```bash
python -m uvicorn main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Prediction Example

**Endpoint:** `POST /predict`

Example request:

```json
{
  "location": "1st Phase JP Nagar",
  "total_sqft": 1200,
  "bhk": 2,
  "bath": 2,
  "balcony": 1
}
```

Example response:

```json
{
  "location": "1st Phase JP Nagar",
  "predicted_price_lakhs": 63.46
}
```

## Model Files

- `house_price_model.pkl` – Trained Machine Learning model.
- `model_columns.pkl` – Model feature columns used during prediction.

## Author

**Ashlesha Bojja**

GitHub: [ashleshabojja06-hehe](https://github.com/ashleshabojja06-hehe)