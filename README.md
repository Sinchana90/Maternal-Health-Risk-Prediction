# Maternal Health Risk Prediction

## 📌 Project Overview

Maternal Health Risk Prediction is a machine learning-based healthcare application designed to predict the risk level of pregnant women using various health and clinical parameters.

The system helps identify whether a patient's maternal health risk is **Low, Mid, or High** and provides a platform where patients and doctors can manage health-related information.

## 🎯 Objective

The main objective of this project is to use machine learning to assist in the early identification of maternal health risks and provide a user-friendly platform for monitoring and managing maternal healthcare information.

## 🛠️ Technologies Used

* **Python**
* **Machine Learning**
* **Flask**
* **HTML**
* **CSS**
* **JavaScript**
* **SQLite / Database**
* **Pandas**
* **NumPy**
* **Scikit-learn**

## ✨ Key Features

### 👩‍🍼 Patient Module

* Patient registration and login
* Patient dashboard
* Enter health information
* Predict maternal health risk
* View prediction results
* View previous health records
* Manage patient profile
* Book appointments
* Chatbot support

### 👨‍⚕️ Doctor Module

* Doctor registration and login
* Doctor dashboard
* View patient information
* View patient health results
* Manage doctor profile
* View appointments

### 🤖 Machine Learning

The application uses a machine learning classification model to predict maternal health risk based on health-related input parameters such as:

* Age
* Systolic Blood Pressure
* Diastolic Blood Pressure
* Blood Sugar
* Body Temperature
* Heart Rate

The model classifies the patient's risk level into:

* **Low Risk**
* **Mid Risk**
* **High Risk**

## 📂 Project Structure

```text
Maternal-Health-Risk-Prediction/
│
├── CODE/
│   ├── templates/
│   │   ├── doctor/
│   │   │   ├── doctor_profile.html
│   │   │   └── doctor_view.html
│   │   │
│   │   └── patient/
│   │       ├── appointments.html
│   │       ├── chatbot.html
│   │       ├── dashboard_pregnant.html
│   │       ├── health_entry.html
│   │       ├── my_results.html
│   │       ├── patient_profile.html
│   │       └── patient_results.html
│   │
│   └── [Python source files]
│
├── README.md
└── requirements.txt
```

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Sinchana90/Maternal-Health-Risk-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd Maternal-Health-Risk-Prediction
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

The application will start on the local server.

Open the URL shown in the terminal in your web browser.

## 🔄 System Workflow

```text
Patient
   ↓
Login / Registration
   ↓
Enter Health Information
   ↓
Machine Learning Model
   ↓
Risk Prediction
   ↓
Low / Mid / High Risk
   ↓
Store & Display Results
   ↓
Doctor Can View Patient Results
```

## 📊 Machine Learning

The machine learning model is trained using maternal health data containing different physiological and clinical parameters.

The workflow includes:

1. Data collection
2. Data preprocessing
3. Feature selection
4. Model training
5. Model evaluation
6. Prediction
7. Integration with the web application

## 💡 Future Enhancements

* Improve prediction accuracy using advanced machine learning and deep learning techniques
* Add real-time health monitoring
* Integrate wearable health devices
* Add personalized healthcare recommendations
* Improve chatbot capabilities
* Deploy the application on a cloud platform
* Add notifications and reminders for appointments

## 👩‍💻 Project Contribution

This project demonstrates the application of **machine learning and web development in healthcare** to support early maternal health risk identification and provide an accessible platform for patients and doctors.

## 📄 License

This project is developed for educational and project purposes.
