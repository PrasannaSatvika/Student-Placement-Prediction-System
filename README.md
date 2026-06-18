# 🎓 Student Placement Prediction System

## 📌 Project Overview
This is a simple Streamlit-based web application that predicts whether a student is likely to be placed based on academic and project information.

## 🚀 Features
- Enter student details:
  - Age
  - Gender
  - CGPA
  - Number of Projects
- Predict placement status
- Display model accuracy
- Show feature importance using:
  - Table
  - Bar Chart

## 🛠️ Technologies Used
- Python
- Streamlit
- Pandas

## 📂 Project Structure

Student-Placement-Prediction-System/
│
├── app.py
├── train.csv
├── test.csv
└── README.md

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/PrasannaSatvika/Student-Placement-Prediction-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Student-Placement-Prediction-System
```

### 3. Install Dependencies

```bash
pip install streamlit pandas
```

### 4. Run the Application

```bash
streamlit run app.py
```

## 📊 Sample Prediction Logic

Currently, the application predicts:

- Placed if:
  - CGPA ≥ 7
  - Projects ≥ 2

- Not Placed otherwise.

## 📸 Application Preview

Student Placement Prediction System built using Streamlit.

## 👩‍💻 Author

**B. Prasanna Satvika**

GitHub: https://github.com/PrasannaSatvika
