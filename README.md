# Smart Agri-Facility XAI 🚜🤖

## Explainable AI-Based Smart Agriculture and Facility Maintenance System

Smart Agri-Facility XAI is a machine learning and explainable AI-based web application designed to monitor agricultural or facility conditions and predict whether maintenance is required.

The system analyzes sensor-related parameters such as:

* Soil Moisture
* Ambient Temperature
* Machine Vibration
* Flow Rate

A **Random Forest Machine Learning model** predicts the health condition of the system, while **SHAP (SHapley Additive exPlanations)** explains which features contributed to the prediction.

The application also stores diagnostic results in an SQLite database, displays recent analysis history, and allows users to export a maintenance report.

---

# 📌 Features

* 🚜 Interactive Smart Agriculture Dashboard
* 🤖 Machine Learning-based health prediction
* 🌳 Random Forest Classifier
* 🔍 Explainable AI using SHAP
* 📊 Feature contribution visualization using Chart.js
* 🟢 Healthy state simulation
* 🔴 Mechanical wear simulation
* 🟡 Environmental stress simulation
* ✍️ Manual sensor value input
* 🗄️ SQLite database for storing diagnostic history
* 📜 Recent maintenance log history
* 📄 PDF maintenance report export
* 🔌 REST API endpoints for backend communication

---

# 🏗️ Project Architecture

```text
                    ┌─────────────────────┐
                    │       User          │
                    │  Farmer / Operator  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Web Dashboard     │
                    │ HTML + Bootstrap +  │
                    │    JavaScript       │
                    └──────────┬──────────┘
                               │
                      POST /analyze
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Flask Backend     │
                    │      app.py         │
                    └──────────┬──────────┘
                               │
             ┌─────────────────┼─────────────────┐
             │                 │                 │
             ▼                 ▼                 ▼
      ┌──────────────┐  ┌──────────────┐ ┌──────────────┐
      │ Random Forest│  │ SHAP XAI     │ │ SQLite DB    │
      │ ML Model     │  │ Explanation  │ │ SQLAlchemy   │
      └──────────────┘  └──────────────┘ └──────────────┘
             │                 │                 │
             └─────────────────┼─────────────────┘
                               │
                               ▼
                       JSON Response
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Prediction Result   │
                    │ + SHAP Chart        │
                    │ + Log History       │
                    └─────────────────────┘
```

---

# 📂 Project Structure

```text
XAI_Agri/
│
├── app.py
│
├── agri_xai.db
│
├── README.md
│
├── templates/
│   └── index.html
│
└── venv/
```

## File Description

| File/Folder            | Description                                                                      |
| ---------------------- | -------------------------------------------------------------------------------- |
| `app.py`               | Main Flask backend, ML model, SHAP analysis, API routes, and database operations |
| `templates/index.html` | Frontend dashboard containing HTML, Bootstrap, and JavaScript                    |
| `agri_xai.db`          | SQLite database storing maintenance and diagnostic logs                          |
| `README.md`            | Project documentation                                                            |
| `venv/`                | Python virtual environment                                                       |

> Note: The `venv` folder should generally not be uploaded to GitHub.

---

# 🛠️ Technology Stack

## Backend

* Python
* Flask
* Flask-SQLAlchemy

## Machine Learning

* Scikit-learn
* Random Forest Classifier
* NumPy

## Explainable AI

* SHAP

## Frontend

* HTML5
* JavaScript
* Bootstrap 5
* Chart.js

## Database

* SQLite
* SQLAlchemy ORM

## Additional Library

* jsPDF for PDF report generation

---

# ⚙️ Installation and Setup

## 1. Clone or Download the Project

Place the project inside a folder:

```text
XAI_Agri
```

Open the folder in Visual Studio Code.

---

## 2. Create a Virtual Environment

Open the VS Code terminal and run:

```bash
python -m venv venv
```

---

## 3. Activate the Virtual Environment

### Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell shows an execution policy error, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
venv\Scripts\Activate.ps1
```

After activation, the terminal should display:

```text
(venv)
```

---

## 4. Install Required Libraries

Run:

```bash
pip install flask flask-sqlalchemy numpy shap scikit-learn
```

---

## 5. Run the Application

Run:

```bash
python app.py
```

The Flask server should start with:

```text
Running on http://127.0.0.1:5000
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

---

# 🧠 Machine Learning Model

The application uses a **Random Forest Classifier** to predict whether the agricultural or facility system requires maintenance.

The input features are:

```text
[Soil Moisture, Temperature, Vibration, Flow Rate]
```

The model is trained using sample data representing different operating conditions.

## Healthy Condition

Example:

```text
Moisture: 50%
Temperature: 22°C
Vibration: 1.0
Flow Rate: 500 L/h
```

Expected result:

```text
Category: Healthy
Status: Optimal Health
```

---

## Mechanical Wear

Example:

```text
Moisture: 30%
Temperature: 30°C
Vibration: 9.5
Flow Rate: 350 L/h
```

Expected result:

```text
Category: Mechanical Wear
Status: Maintenance Required
```

High vibration is considered an important indicator of possible mechanical wear.

---

## Environmental Stress

Example:

```text
Moisture: 10%
Temperature: 45°C
Vibration: 1.5
Flow Rate: 200 L/h
```

Expected result:

```text
Category: Environmental Stress
Status: Maintenance Required
```

Low moisture and high temperature indicate environmental stress.

---

# 🔍 Explainable AI Using SHAP

Traditional machine learning models can provide predictions without clearly explaining why a prediction was made.

This project uses **SHAP** to explain the contribution of each input feature.

The features analyzed are:

* Soil Moisture
* Ambient Temperature
* Vibration
* Flow Rate

For example:

```text
Vibration        +0.80
Temperature      +0.35
Flow Rate        +0.20
Soil Moisture    -0.10
```

A positive contribution indicates that a feature contributed toward the predicted failure or maintenance requirement, while a negative contribution indicates a contribution in the opposite direction.

The SHAP values are displayed as a horizontal bar chart using Chart.js.

---

# 🌐 API Endpoints

The backend provides the following API endpoints.

## 1. Home Dashboard

### Endpoint

```text
GET /
```

### Description

Loads the Smart Agri-Facility XAI dashboard.

---

## 2. Analyze Sensor Data

### Endpoint

```text
POST /analyze
```

### Description

Receives sensor values, performs machine learning prediction, generates a SHAP explanation, saves the result in the database, and returns the result as JSON.

### Request Body

```json
{
    "m": 50,
    "t": 22,
    "v": 1.0,
    "f": 500
}
```

### Parameters

| Parameter | Description         |
| --------- | ------------------- |
| `m`       | Soil Moisture       |
| `t`       | Ambient Temperature |
| `v`       | Vibration           |
| `f`       | Flow Rate           |

### Example Response

```json
{
    "status": "Optimal Health",
    "prob": "10.0%",
    "category": "Healthy",
    "explanation": {
        "Soil Moisture": -0.1,
        "Ambient Temp": -0.05,
        "Vibration": -0.2,
        "Flow Rate": -0.1
    }
}
```

The exact probability and SHAP values may vary depending on the model output.

---

## 3. Get Analysis History

### Endpoint

```text
GET /get_history
```

### Description

Retrieves the latest five diagnostic records stored in the SQLite database.

### Example Response

```json
[
    {
        "time": "16:56",
        "cat": "Healthy",
        "stat": "Optimal Health"
    },
    {
        "time": "16:55",
        "cat": "Mechanical Wear",
        "stat": "Maintenance Required"
    }
]
```

---

# 🧪 API Testing

The APIs can be tested using:

* Browser for GET APIs
* Postman
* Thunder Client
* curl

## Test 1: Healthy Condition

### Request

```json
{
    "m": 50,
    "t": 22,
    "v": 1.0,
    "f": 500
}
```

### Expected Result

```text
Category: Healthy
Status: Optimal Health
HTTP Status: 200 OK
```

---

## Test 2: Mechanical Wear

### Request

```json
{
    "m": 30,
    "t": 30,
    "v": 9.5,
    "f": 350
}
```

### Expected Result

```text
Category: Mechanical Wear
Status: Maintenance Required
HTTP Status: 200 OK
```

---

## Test 3: Environmental Stress

### Request

```json
{
    "m": 10,
    "t": 45,
    "v": 1.5,
    "f": 200
}
```

### Expected Result

```text
Category: Environmental Stress
Status: Maintenance Required
HTTP Status: 200 OK
```

---

# 🗄️ Database

The project uses SQLite as the database.

The database file is automatically created as:

```text
agri_xai.db
```

The database table is:

```text
maintenance_log
```

## Database Fields

| Column        | Description                                       |
| ------------- | ------------------------------------------------- |
| `id`          | Unique record ID                                  |
| `timestamp`   | Time of analysis                                  |
| `category`    | Healthy, Mechanical Wear, or Environmental Stress |
| `status`      | Optimal Health or Maintenance Required            |
| `probability` | Predicted maintenance probability                 |
| `details`     | Additional diagnostic details                     |

Every time `/analyze` is called, the diagnostic result is stored in the database.

---

# 🔄 Application Workflow

```text
User
 │
 │ Enters Sensor Values
 ▼
Frontend Dashboard
 │
 │ POST /analyze
 ▼
Flask Backend
 │
 ├── Receive JSON Data
 │
 ├── Random Forest Prediction
 │
 ├── Calculate Maintenance Probability
 │
 ├── Determine Condition Category
 │
 ├── Generate SHAP Explanation
 │
 └── Save Result to SQLite
 │
 ▼
JSON Response
 │
 ▼
Frontend Dashboard
 │
 ├── Display Status
 ├── Display Probability
 ├── Display Category
 ├── Display SHAP Chart
 │
 └── Retrieve Log History
```

---

# 📊 Dashboard Functions

The dashboard provides three simulation modes.

## 🟢 Simulate Healthy State

Generates sensor values within approximately normal operating ranges.

Typical values:

```text
Moisture: 40–60%
Temperature: 20–25°C
Vibration: 0.5–1.5
Flow Rate: 450–500 L/h
```

---

## 🔴 Simulate Mechanical Wear

Generates values with high vibration and abnormal operating conditions.

Typical values:

```text
Moisture: 30–40%
Temperature: 25–35°C
Vibration: 7–11
Flow Rate: 300–400 L/h
```

---

## 🟡 Simulate Environmental Stress

Generates dry and high-temperature conditions.

Typical values:

```text
Moisture: 5–15%
Temperature: 40–50°C
Vibration: 1–2
Flow Rate: 100–200 L/h
```

---

# 📄 PDF Report

The application includes an **Export Report** feature.

The generated PDF contains:

* Current system status
* Prediction probability
* Analysis category

The report is generated using:

```text
jsPDF
```

The default output file name is:

```text
Maintenance_Log.pdf
```

---

# 🖥️ Frontend Components

The frontend is located in:

```text
templates/index.html
```

It contains:

```text
HTML
├── Dashboard Layout
├── Simulation Buttons
├── Manual Input Fields
├── Prediction Display
├── Log History
└── SHAP Chart

Bootstrap
├── Cards
├── Buttons
├── Grid Layout
└── Responsive Design

JavaScript
├── simulate()
├── triggerAnalysis()
├── updateChart()
├── updateHistory()
└── generatePDF()
```

---

# 🔮 Future Improvements

The project can be improved by adding:

* Real IoT sensor integration
* Live sensor data streaming
* Larger real-world agricultural datasets
* Advanced machine learning models
* Deep learning models
* User authentication
* Farmer or administrator login
* Separate frontend CSS and JavaScript files
* REST API documentation using Swagger/OpenAPI
* Docker containerization
* Cloud deployment
* Email or SMS maintenance alerts
* Real-time notifications
* Advanced PDF reports
* Model training with historical sensor data

---

# ⚠️ Current Limitations

The current version is a prototype.

The Random Forest model is trained using a small manually created sample dataset. Therefore, the predictions should be considered **demonstration results** rather than production-grade agricultural recommendations.

For real-world deployment, the project should use:

* Large real sensor datasets
* Proper data preprocessing
* Model validation
* Accuracy evaluation
* Feature engineering
* Hyperparameter tuning
* Continuous model monitoring

---

# 🎯 Learning Outcomes

This project demonstrates practical implementation of:

* Python backend development
* Flask web development
* REST API development
* API testing
* Machine Learning integration
* Random Forest classification
* Explainable AI using SHAP
* Frontend and backend integration
* SQLite database integration
* SQLAlchemy ORM
* JavaScript Fetch API
* Data visualization using Chart.js
* PDF report generation

---

# 🚀 How to Stop the Application

In the VS Code terminal, press:

```text
CTRL + C
```

To run the project again:

```bash
venv\Scripts\Activate.ps1
```

Then:

```bash
python app.py
```

---

# 👩‍💻 Author

**Hasini Oruganti**

B.Tech – Computer Science Engineering
Artificial Intelligence and Machine Learning

---

# 📜 License

This project is created for educational, academic, and demonstration purposes.

---

## ⭐ Project Summary

**Smart Agri-Facility XAI** combines Machine Learning, Explainable AI, Web Development, APIs, and Database Management into a single application.

```text
Sensor Data
     ↓
Machine Learning
     ↓
Maintenance Prediction
     ↓
SHAP Explanation
     ↓
Database Storage
     ↓
Interactive Dashboard
```

The project demonstrates how Explainable Artificial Intelligence can make machine learning predictions more understandable by showing the factors that contribute to a maintenance decision.
