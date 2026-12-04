# Plant Disease Detection & Agricultural Advisory System

A CNN-based deep learning application that detects plant diseases from leaf images and provides agricultural advisory recommendations to support better crop management.

## Project Overview

The Plant Disease Detection & Agricultural Advisory System is a final-year B.Sc. Computer Science project developed using Python, Convolutional Neural Networks (CNN), and Flask.

The application analyzes uploaded leaf images, predicts plant health conditions, and provides relevant agricultural recommendations.

## Key Features

- **Plant Disease Detection:** Identifies plant diseases from uploaded leaf images using a trained CNN model.
- **Agricultural Advisory:** Provides recommendations related to fertilizer, soil, watering, climate, and pollution.
- **Image Upload:** Allows users to upload leaf images for analysis.
- **Prediction History:** Stores previous scan results using SQLite.
- **Web Interface:** User-friendly interface built with HTML, CSS, and JavaScript.
- **Disease Information:** Provides disease-related information and agricultural guidance.

## Technology Stack

| Component | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | CNN, TensorFlow, Keras |
| Backend | Flask |
| Database | SQLite |
| Image Processing | OpenCV, Pillow, NumPy |
| Frontend | HTML, CSS, JavaScript |

## Project Structure

```text
Plant-Disease-Detection-CNN/
│
├── plant_disease_pro/
│   ├── app.py
│   ├── train_model.py
│   ├── requirements.txt
│   ├── models/
│   │   └── plant_disease_model.h5
│   ├── advisory/
│   │   └── advisory_rules.py
│   ├── static/
│   │   ├── style.css
│   │   └── script.js
│   └── templates/
│       ├── index.html
│       ├── scan.html
│       ├── history.html
│       ├── advisory.html
│       └── about.html
│
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Plant-Disease-Detection-CNN.git
```

### 2. Navigate to the Project Folder

```bash
cd Plant-Disease-Detection-CNN/plant_disease_pro
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

Visit:

http://127.0.0.1:5000

## Application Pages

| Page | Description |
|---|---|
| Home | Project overview and features |
| Scan Leaf | Upload images and detect diseases |
| History | View previous scan results |
| Advisory | Browse agricultural recommendations |
| About | Project and technology information |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/predict` | Predict plant disease from an uploaded image |
| GET | `/api/history` | Retrieve scan history |
| DELETE | `/api/history/<id>` | Delete a history record |
| DELETE | `/api/history/clear` | Clear scan history |
| GET | `/api/advisory/<disease>` | Retrieve agricultural advisory |
| GET | `/api/diseases` | List supported diseases |

## Model Training

The project includes `train_model.py`, which contains the CNN model training implementation.

The trained model is stored in:

```text
models/plant_disease_model.h5
```

## Project Purpose

The main objective is to support early plant disease identification and provide useful agricultural recommendations through a simple web-based application.

## License

This project was developed for academic and educational purposes.