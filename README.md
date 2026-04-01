# 🏠 HOUSE PRICE PREDICTION WEB APPLICATION

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-green)
![ML](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![Deployment](https://img.shields.io/badge/Deployed-Render-purple)

## 🚀 Live Demo

🔗 https://your-app-name.onrender.com

## 📌 Project Overview

This project is an **end-to-end Machine Learning Web Application** that predicts house prices based on key property features.
The system integrates:
* 🧠 A trained **Random Forest Regression model**
* ⚙️ A **Flask backend** for handling predictions
* 🎨 A **modern interactive frontend UI**
* ☁️ Deployment on **Render cloud platform**

## 🎯 Problem Statement

Accurately estimating house prices is crucial in real estate.
This project aims to build a predictive system that helps users estimate property prices based on important features like size, quality, and construction year.

## 🧠 Machine Learning Approach

* **Dataset:** Ames Housing Dataset

* **Features Used:**

  * Overall Quality
  * Ground Living Area
  * Garage Capacity
  * Basement Area
  * Number of Bathrooms
  * Year Built

* **Model Used:** Random Forest Regressor

* **Why Random Forest?**

  * Handles non-linear relationships
  * Reduces overfitting
  * Provides stable predictions

## ⚙️ How It Works

1. User enters property details
2. Data is sent to Flask backend
3. Input is converted into DataFrame 
4. Model predicts house price
5. Result is displayed with animations on UI 

## 🎨 Features

✨ Interactive and modern UI
📈 Animated price counter
💚 Dynamic color feedback based on price
⚡ Loading spinner for better UX
📊 Confidence percentage display
🔊 Sound effect on prediction completion
🌐 Fully deployed web application

## 📂 Project Structure

project/
│── app.py
│── train_model.py
│── best_house_price_model.pkl
│── requirements.txt
│── Procfile
│── templates/
│     └── index.html
│── dataset/
│     └── AmesHousing.csv

## 📸 Screenshots

### 🏠 Home Page

👉 ![Home](home.png)<img width="1920" height="1080" alt="home" src="https://github.com/user-attachments/assets/eab00d20-36aa-4ac8-ac36-82fb0d7c55c9" />

### 📊 Prediction Result
👉 ![Result](result.png)<img width="1920" height="952" alt="result" src="https://github.com/user-attachments/assets/850e9f4e-f9bf-4db0-88ca-d3a73d376a26" />

### 🌐 Live Deployment
👉 ![Live](live.png)<img width="1919" height="1028" alt="live" src="https://github.com/user-attachments/assets/6db5b1ab-c4cc-44d6-a158-1356cf254511" />


## ⚙️ Installation & Setup:
### 1️⃣ Clone Repository

git clone https://github.com/Harika-Satti/Regression-Ames-House-Pricing.git
cd Regression-Ames-House-Pricing

### 2️⃣ Install Dependencies
pip install -r requirements.txt

### 3️⃣ Run Application
python app.py

### 4️⃣ Open Browser
http://127.0.0.1:5000/

## 🧪 Model Training

To retrain the model:
python train_model.py

This will:
* Train Random Forest model 
* Save it as `.pkl` file
* 
## 🌐 Deployment

This project is deployed using **Render**:

* Build Command:
pip install -r requirements.txt

* Start Command:
gunicorn app:app

## 💡 Future Enhancements

* 📊 Feature importance visualization
* 🎤 Voice-based input system
* 📱 Mobile-friendly dashboard
* 🔐 User authentication
* 🤖 API integration for external apps

## 💼 Resume Highlights

* Built and deployed an end-to-end ML application
* Integrated ML model with Flask backend
* Designed interactive UI with real-time feedback
* Deployed production-ready app on cloud platform

## 👩‍💻 Author
**Harika** 🚀
Aspiring Data Scientist passionate about building real-world ML solutions

## 📜 License
This project is licensed under the Apache License 2.0.

