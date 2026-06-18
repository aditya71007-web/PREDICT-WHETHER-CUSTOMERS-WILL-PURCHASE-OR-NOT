# Eye Problem Prediction System

## Overview

The Eye Problem Prediction System is a simple Machine Learning web application that predicts whether a person is likely to have eye problems based on:

* Age
* Daily screen time (hours spent on a computer or digital devices)
* Screen addiction status

The project uses a Logistic Regression model built with Scikit-learn and exposes predictions through a FastAPI backend. A simple HTML, CSS, and JavaScript frontend allows users to interact with the model.

---

## Features

* Predicts the likelihood of eye problems using Machine Learning.
* REST API built with FastAPI.
* Interactive frontend using HTML, CSS, and JavaScript.
* Automatic API documentation with Swagger UI.
* Input validation using Pydantic schemas.
* CORS enabled for frontend-backend communication.

---

## Project Structure

```text
eye-problem-prediction/
│
├── main.py                 # FastAPI application
├── model.py                # Machine Learning model and prediction logic
├── schema.py               # Pydantic request and response schemas
├── index.html              # Frontend interface
├── index.css               # Frontend styling
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

---

## Technologies Used

* Python
* FastAPI
* Scikit-learn
* NumPy
* Pydantic
* HTML
* CSS
* JavaScript

---

## Installation

### Clone the Repository

```bash
git clone <your-repository-url>
cd eye-problem-prediction
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Virtual Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux/Mac

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the FastAPI Server

```bash
python -m uvicorn main:app --reload
```

The server will start at:

```text
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

## API Endpoint

### Predict Eye Problems

**Endpoint**

```http
POST /predict
```

**Request Body**

```json
{
  "age": 22,
  "hours": 5,
  "addiction_status": 1
}
```

### Parameters

| Field            | Type    | Description                    |
| ---------------- | ------- | ------------------------------ |
| age              | Integer | Age of the person              |
| hours            | Integer | Daily screen time in hours     |
| addiction_status | Integer | 1 = Addicted, 0 = Not Addicted |

---

## Example Response

```json
{
  "prediction": "The person is likely to have eye problems."
}
```

---

## Frontend Usage

1. Open `index.html` in your browser.
2. Enter:

   * Age
   * Hours spent on the computer
   * Addiction status (1 or 0)
3. Click **Predict**.
4. The prediction result will be displayed on the screen.

---

## Machine Learning Model

Algorithm Used:

* Logistic Regression

Input Features:

1. Age
2. Hours on Computer
3. Addiction Status

Target:

* 1 → Likely to have eye problems
* 0 → Unlikely to have eye problems

---

## Future Improvements

* Train on a larger real-world dataset.
* Add more health-related features.
* Save and load the trained model using Pickle.
* Improve UI with React or Streamlit.
* Deploy using Docker and cloud platforms.

---

## Author

Aditya Kumar

Machine Learning | Data Science | FastAPI | Python Developer
