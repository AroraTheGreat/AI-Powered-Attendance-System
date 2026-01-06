# 📌 AI-Powered Attendance System

An AI-powered face recognition attendance system built using **Python** and **OpenCV** that automatically marks attendance in real time using a webcam.

---

## 🔍 Problem Statement

Traditional attendance systems are time-consuming and prone to proxy or manual errors.  
This project automates the attendance process using **computer vision and face recognition**, ensuring accuracy, efficiency, and ease of use.

---

## 💡 Solution Overview

The system uses **LBPH (Local Binary Patterns Histogram)** face recognition to identify registered users through a live webcam feed and automatically records their attendance with **date and time** in a CSV file.

---

## 🚀 Features

- Face registration using webcam  
- Face recognition using LBPH algorithm  
- Real-time face detection & recognition  
- Automatic attendance logging  
- CSV-based attendance storage  
- Simple & modular code structure  

---

## 🛠️ Tech Stack

- Python  
- OpenCV (opencv-contrib-python)  
- Haar Cascade Classifier  
- CSV file handling  

---

## 📂 Project Structure

```
AI-Powered-Attendance-System/
│── main.py              # Attendance marking logic
│── register.py          # Face registration
│── train.py             # Model training
│── requirements.txt
│── README.md
│── .gitignore
│
├── data/
│   └── haarcascade_frontalface.xml
│
├── dataset/             # Face images (ignored in GitHub)
├── model/               # Trained model (ignored)
└── attendance/          # attendance.csv (ignored)
```

---

## ⚙️ How It Works (Flow)

1. User registers their face using the webcam  
2. Face images are stored locally in a dataset  
3. LBPH model is trained on registered faces  
4. Live webcam feed is matched against the trained model  
5. Recognized user’s **name, date, and time** are stored in `attendance.csv`

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Register a user
```bash
python register.py
```

### 3️⃣ Train the model
```bash
python train.py
```

### 4️⃣ Mark attendance
```bash
python main.py
```

---

## 🧾 Attendance Format (CSV)

```
Name,Date,Time
```

**Example:**
```
Sarthak,2025-01-01,10:15:42
```

---

## 📸 Screenshots

(Add screenshots of face registration, recognition window, and CSV output)

```
screenshots/
├── register.png
├── recognition.png
└── attendance.png
```

---

## 🔮 Future Improvements

- Prevent duplicate attendance per day  
- GUI using Streamlit or Tkinter  
- Database integration (SQLite/MySQL)  
- Cloud deployment using Flask  

---

## 👤 Author

**Sarthak Arora**  
GitHub: https://github.com/AroraTheGreat  

---

## ⭐ Why This Project Matters

This project demonstrates:
- Practical use of **AI & Computer Vision**
- End-to-end system design
- Real-world problem solving
- Clean and maintainable Python code
