"""
========================================================
Plant Disease Detection and Agricultural Advisory System
Using Deep Learning (CNN) - Main Application
========================================================
Backend: Flask + TensorFlow/Keras + SQLite History
========================================================
"""

import os
import json
import sqlite3
import numpy as np
from datetime import datetime
from flask import Flask, request, jsonify, render_template, send_from_directory, g
from werkzeug.utils import secure_filename
from PIL import Image
import io
import tensorflow as tf
from tensorflow import keras

# Import advisory rules
from advisory.advisory_rules import get_advisory, get_all_diseases

# ===================== APP CONFIGURATION =====================

app = Flask(__name__,
            template_folder='templates',
            static_folder='static')

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
app.config['DATABASE'] = 'history.db'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ===================== SQLITE DATABASE =====================

def get_db():
    """Get database connection for current request."""
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    """Close database connection at end of request."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def ensure_history_schema(db):
    """Add missing columns when history.db was created by an older app version."""
    existing_columns = {
        row[1] for row in db.execute('PRAGMA table_info(scan_history)').fetchall()
    }
    required_columns = {
        'filename': 'TEXT',
        'image_path': 'TEXT',
        'status': 'TEXT',
        'confidence': 'REAL',
        'disease': 'TEXT',
        'disease_confidence': 'REAL',
        'advisory_fertilizer': 'TEXT',
        'advisory_water': 'TEXT',
        'advisory_soil': 'TEXT',
        'advisory_climate': 'TEXT',
        'advisory_pollution': 'TEXT',
        'scanned_at': 'TIMESTAMP DEFAULT CURRENT_TIMESTAMP'
    }
    for column_name, column_type in required_columns.items():
        if column_name not in existing_columns:
            db.execute(f'ALTER TABLE scan_history ADD COLUMN {column_name} {column_type}')
            print(f"⚠️ Added missing history column: {column_name}")


def init_db():
    """Initialize SQLite history table and migrate legacy schema if needed."""
    db = sqlite3.connect(app.config['DATABASE'])
    db.execute('''
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            image_path TEXT NOT NULL,
            status TEXT NOT NULL,
            confidence REAL NOT NULL,
            disease TEXT,
            disease_confidence REAL,
            advisory_fertilizer TEXT,
            advisory_water TEXT,
            advisory_soil TEXT,
            advisory_climate TEXT,
            advisory_pollution TEXT,
            scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    ensure_history_schema(db)
    db.commit()
    db.close()
    print("✅ SQLite history database initialized")

def save_to_history(data, filename, image_path):
    """Save scan result to history database."""
    db = get_db()
    advisory = data.get('advisory') or {}
    db.execute('''
        INSERT INTO scan_history 
        (filename, image_path, status, confidence, disease, disease_confidence,
         advisory_fertilizer, advisory_water, advisory_soil, advisory_climate, advisory_pollution)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        filename,
        image_path,
        data.get('status', ''),
        data.get('confidence', 0),
        data.get('disease', ''),
        data.get('disease_confidence', 0),
        advisory.get('fertilizer', ''),
        advisory.get('water', ''),
        advisory.get('soil', ''),
        advisory.get('climate', ''),
        advisory.get('pollution', ''),
    ))
    db.commit()

# ===================== MODEL LOADING =====================

disease_model = None
IMG_SIZE = (128, 128)

# PlantVillage 34 classes for 10 crops (exact folder names from dataset)
PLANTVILLAGE_CLASSES = [
    'Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_',
    'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

# Friendly display names
CLASS_DISPLAY_NAMES = {
    'Apple___Apple_scab': 'Apple Scab',
    'Apple___Black_rot': 'Apple Black Rot',
    'Apple___Cedar_apple_rust': 'Apple Cedar Rust',
    'Apple___healthy': 'Healthy Apple',
    'Cherry_(including_sour)___Powdery_mildew': 'Cherry Powdery Mildew',
    'Cherry_(including_sour)___healthy': 'Healthy Cherry',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot': 'Corn Cercospora Leaf Spot',
    'Corn_(maize)___Common_rust_': 'Corn Common Rust',
    'Corn_(maize)___Northern_Leaf_Blight': 'Corn Northern Leaf Blight',
    'Corn_(maize)___healthy': 'Healthy Corn',
    'Grape___Black_rot': 'Grape Black Rot',
    'Grape___Esca_(Black_Measles)': 'Grape Esca (Black Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': 'Grape Leaf Blight',
    'Grape___healthy': 'Healthy Grape',
    'Peach___Bacterial_spot': 'Peach Bacterial Spot',
    'Peach___healthy': 'Healthy Peach',
    'Pepper,_bell___Bacterial_spot': 'Pepper Bell Bacterial Spot',
    'Pepper,_bell___healthy': 'Healthy Pepper Bell',
    'Potato___Early_blight': 'Potato Early Blight',
    'Potato___Late_blight': 'Potato Late Blight',
    'Potato___healthy': 'Healthy Potato',
    'Squash___Powdery_mildew': 'Squash Powdery Mildew',
    'Strawberry___Leaf_scorch': 'Strawberry Leaf Scorch',
    'Strawberry___healthy': 'Healthy Strawberry',
    'Tomato___Bacterial_spot': 'Tomato Bacterial Spot',
    'Tomato___Early_blight': 'Tomato Early Blight',
    'Tomato___Late_blight': 'Tomato Late Blight',
    'Tomato___Leaf_Mold': 'Tomato Leaf Mold',
    'Tomato___Septoria_leaf_spot': 'Tomato Septoria Leaf Spot',
    'Tomato___Spider_mites Two-spotted_spider_mite': 'Tomato Spider Mites',
    'Tomato___Target_Spot': 'Tomato Target Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': 'Tomato Yellow Leaf Curl Virus',
    'Tomato___Tomato_mosaic_virus': 'Tomato Mosaic Virus',
    'Tomato___healthy': 'Healthy Tomato'
}

HEALTHY_CLASSES = [c for c in PLANTVILLAGE_CLASSES if 'healthy' in c.lower()]


def load_models():
    """Load pre-trained CNN model. Model MUST exist."""
    global disease_model

    model_path = 'models/plant_disease_model.h5'

    if os.path.exists(model_path):
        try:
            disease_model = keras.models.load_model(model_path)
            print(f"✅ Plant disease model loaded ({len(PLANTVILLAGE_CLASSES)} classes)")
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            raise SystemExit(f"Failed to load model at {model_path}. Exiting.")
    else:
        print(f"❌ Model not found at {model_path}")
        print("   Run 'python train_model.py' to train the model first.")
        raise SystemExit(f"Model file not found: {model_path}")


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def preprocess_image(image_path):
    """Preprocess image for CNN prediction: Load → Resize → Normalize."""
    try:
        img = Image.open(image_path).convert('RGB')
        img = img.resize((128,128))
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        return img_array
    except Exception as e:
        raise ValueError(f"Image preprocessing failed: {e}")


def predict_plant(img_array):
    """
    Single-stage prediction using PlantVillage 34-class model.
    Returns: (status, confidence, disease_name, disease_confidence)
    """
    prediction = disease_model.predict(img_array, verbose=0)
    class_idx = np.argmax(prediction[0])
    confidence = float(prediction[0][class_idx]) * 100

    class_name = PLANTVILLAGE_CLASSES[class_idx]
    display_name = CLASS_DISPLAY_NAMES.get(class_name, class_name)

    is_healthy = class_name in HEALTHY_CLASSES

    if is_healthy:
        return 'Healthy', round(confidence, 2), display_name, round(confidence, 2)
    else:
        return 'Diseased', round(confidence, 2), display_name, round(confidence, 2)


# ===================== ROUTES =====================

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/scan')
def scan():
    return render_template('scan.html')

@app.route('/advisory')
def advisory_page():
    diseases = get_all_diseases()
    return render_template('advisory.html', diseases=diseases)

@app.route('/history')
def history_page():
    return render_template('history.html')

@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/predict', methods=['POST'])
def predict():
    """
    POST /predict - Process uploaded image and return prediction + advisory.
    Also saves result to SQLite history.
    """
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type'}), 400

    try:
        filename = secure_filename(file.filename)
        # Add timestamp to avoid overwriting
        name, ext = os.path.splitext(filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{name}_{timestamp}{ext}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        img_array = preprocess_image(filepath)
        status, confidence, disease_name, disease_confidence = predict_plant(img_array)

        result = {
            'status': status,
            'confidence': confidence,
            'disease': None,
            'disease_confidence': None,
            'advisory': None
        }

        if status == 'Diseased':
            advisory = get_advisory(disease_name)
            result['disease'] = disease_name
            result['disease_confidence'] = disease_confidence
            result['advisory'] = advisory
        else:
            result['disease'] = disease_name  # e.g. "Healthy Tomato"

        # Save to SQLite history
        save_to_history(result, filename, filepath)

        return jsonify(result)

    except Exception as e:
        app.logger.exception("Prediction failed")
        return jsonify({'error': str(e)}), 500


@app.route('/api/history')
def get_history():
    """Get all scan history from SQLite database."""
    db = get_db()
    rows = db.execute(
        'SELECT * FROM scan_history ORDER BY scanned_at DESC'
    ).fetchall()

    history = []
    for row in rows:
        history.append({
            'id': row['id'],
            'filename': row['filename'],
            'image_path': row['image_path'],
            'status': row['status'],
            'confidence': row['confidence'],
            'disease': row['disease'],
            'disease_confidence': row['disease_confidence'],
            'advisory': {
                'fertilizer': row['advisory_fertilizer'],
                'water': row['advisory_water'],
                'soil': row['advisory_soil'],
                'climate': row['advisory_climate'],
                'pollution': row['advisory_pollution']
            } if row['advisory_fertilizer'] else None,
            'scanned_at': row['scanned_at']
        })

    return jsonify({'history': history, 'total': len(history)})


@app.route('/api/history/<int:record_id>', methods=['DELETE'])
def delete_history(record_id):
    """Delete a single history record."""
    db = get_db()
    row = db.execute('SELECT image_path FROM scan_history WHERE id = ?', (record_id,)).fetchone()
    if row:
        # Delete the uploaded image file
        if os.path.exists(row['image_path']):
            os.remove(row['image_path'])
        db.execute('DELETE FROM scan_history WHERE id = ?', (record_id,))
        db.commit()
        return jsonify({'success': True})
    return jsonify({'error': 'Record not found'}), 404


@app.route('/api/history/clear', methods=['DELETE'])
def clear_history():
    """Clear all scan history."""
    db = get_db()
    rows = db.execute('SELECT image_path FROM scan_history').fetchall()
    for row in rows:
        if os.path.exists(row['image_path']):
            os.remove(row['image_path'])
    db.execute('DELETE FROM scan_history')
    db.commit()
    return jsonify({'success': True, 'message': 'All history cleared'})


@app.route('/api/advisory/<disease_name>')
def get_advisory_api(disease_name):
    advisory = get_advisory(disease_name)
    if advisory:
        return jsonify({'disease': disease_name, 'advisory': advisory})
    return jsonify({'error': f'No advisory found for: {disease_name}'}), 404


@app.route('/api/diseases')
def list_diseases():
    diseases = get_all_diseases()
    return jsonify({'diseases': diseases})


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


# ===================== MAIN =====================

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🌿 Plant Disease Detection & Advisory System")
    print("=" * 60)
    init_db()
    load_models()
    print("=" * 60)
    print("🚀 Starting server at http://localhost:5000")
    print("=" * 60 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
