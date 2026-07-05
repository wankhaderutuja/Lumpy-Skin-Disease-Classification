# 🐄 Lumpy Skin Disease Classification Using Deep Learning (DenseNet121)

## 📖 Overview

This project is a deep learning-based web application that detects **Lumpy Skin Disease (LSD)** in cattle using skin images.

The application is developed using **PyTorch** and **Streamlit**, and uses a **DenseNet121** model to classify cattle images into:

- Healthy
- Lumpy Skin Disease (LSD)

## ✨ Features

- Detects Lumpy Skin Disease from cattle images
- Uses DenseNet121 deep learning model
- Interactive Streamlit web application
- Displays prediction confidence
- Easy image upload interface
- Sample images included

## 🛠 Technologies Used

- Python
- PyTorch
- TorchVision
- Streamlit
- Pillow (PIL)
- NumPy

## 📂 Project Structure

```text
Lumpy-Skin-Disease-Classification/
│
├── assets/
├── code/
├── model/
│   └── lsd_densenet121_model.pth
├── screenshots/
├── test/
│
├── app.py
├── utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/wankhaderutuja/Lumpy-Skin-Disease-Classification.git
```

Navigate to the project folder:

```bash
cd Lumpy-Skin-Disease-Classification
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open your browser and visit:

```text
http://localhost:8501
```

## 🚀 Usage

1. Launch the application.
2. Upload a cattle image.
3. Click **Predict**.
4. View the predicted class and confidence score.

## 🧠 Model Information

| Property | Value |
|----------|-------|
| Model | DenseNet121 |
| Framework | PyTorch |
| Classes | Healthy, LSD |
| Input Image Size | 224 × 224 |

## 📊 Dataset

The dataset used for training contains two classes:

- Healthy
- Lumpy Skin Disease (LSD)

The dataset is hosted on Google Drive because of its size.

**Download Dataset:**

https://drive.google.com/drive/folders/1f6MC6swnDq6R-PEKTTf6QmpiP7sD-8j3?usp=sharing


## 🔮 Future Improvements

- Improve model accuracy with more training data.
- Deploy the application to the cloud.
- Add support for multiple cattle diseases.
- Develop a mobile-friendly interface.

---

# 📸 Application Screenshots

## 🏠 Home Page

This is the landing page of the application.

![Home Page](screenshots/home.png)

---

## 📤 Upload Healthy Image

Upload a healthy cattle image for prediction.

![Upload Healthy](screenshots/upload_healthy.png)

---

## 📤 Upload LSD-Affected Image

Upload an infected cattle image for prediction.

![Upload LSD](screenshots/upload_lsd.png)

---

## ✅ Prediction Result - Healthy

The model predicts the uploaded image as **Healthy** along with the confidence score.

![Healthy Prediction](screenshots/prediction_healthy.png)

---

## ✅ Prediction Result - Lumpy Skin Disease

The model predicts the uploaded image as **Lumpy Skin Disease (LSD)** along with the confidence score.

![LSD Prediction](screenshots/prediction_lsd.png)


## © Copyright

This project, **Lumpy Skin Disease Classification Using Deep Learning**, is an original work developed by **Team AgroVision**.

The project has been officially registered with the **Copyright Office, Government of India**.


**Registration Number:**  LD-44920/2025-CO

**Registration Year:** 2025

© 2025 Team AgroVision. All rights reserved.


## 👥 Authors

Developed by **Team AgroVision**

### Team Members

- Rutuja Wankhade
- Pranav Mhetre
- Harshada Shinde
- Sejal Sawant