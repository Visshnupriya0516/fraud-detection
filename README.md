
# Fraud Detection System

A machine learning–powered fraud detection system with API services, dashboard visualization, and database integration.

---

## 📂 Project Structure

```
fraud-detection/
│── api/                 # REST API (Flask/FastAPI + Kafka)
│── dashboard/           # Web dashboard (Flask + HTML templates)
│── database/            # DB connection, schema, and test scripts
│── model/               # Trained model, preprocessing, training/testing scripts
│── docker/              # Docker & docker-compose setup
│── data/raw/            # Raw datasets
│── venv/                # Python virtual environment
│── README.md            # Project documentation
│── project_tree.txt      # Project structure
```

---

## ⚙️ Requirements

* Python **3.11+**
* Docker & Docker Compose (if using containers)
* Kafka (for streaming pipeline, optional)

---

## 🚀 Running the Project

### **Option A: Run Locally with Virtual Environment**

1. **Activate virtual environment**

   ```bash
   # Windows PowerShell
   .\venv\Scripts\activate  

   # Linux/Mac
   source venv/bin/activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r api/requirements.txt
   pip install -r dashboard/requirements.txt
   ```

3. **Start services**

   * Run the API:

     ```bash
     python api/app.py
     ```
   * Run the Dashboard:

     ```bash
     python dashboard/dashboard.py
     ```

4. Open your browser at:

   * API → `http://localhost:8000` (or the port defined in `app.py`)
   * Dashboard → `http://localhost:5000`

---

### **Option B: Run with Docker (Recommended)**

1. **Build and start containers**

   ```bash
   docker-compose up --build
   ```

2. **Access services**

   * API → `http://localhost:8000`
   * Dashboard → `http://localhost:5000`

3. **Stop containers**

   ```bash
   docker-compose down
   ```

---

## 📊 Services Overview

* **API** → Fraud detection REST service (uses ML model & Kafka streaming).
* **Dashboard** → Visualizes fraud detection insights.
* **Database** → Stores schema, transactions, and logs.
* **Model** → Pretrained ML model (`fraud_model.pkl`) + training scripts.

---




