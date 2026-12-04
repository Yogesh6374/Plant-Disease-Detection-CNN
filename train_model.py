"""
========================================================
PlantVillage CNN Model Training Script
Pretrained MobileNetV2 Transfer Learning
10 Crops, 34 Classes
========================================================

INSTRUCTIONS:
1. Download PlantVillage dataset from Kaggle:
   https://www.kaggle.com/datasets/emmarex/plantdisease

2. Extract and place the 'PlantVillage' folder so structure is:
   dataset/
   ├── Apple___Apple_scab/
   ├── Apple___Black_rot/
   ├── Apple___Cedar_apple_rust/
   ├── Apple___healthy/
   ├── Cherry_(including_sour)___Powdery_mildew/
   ├── Cherry_(including_sour)___healthy/
   ├── Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot/
   ├── Corn_(maize)___Common_rust_/
   ├── Corn_(maize)___Northern_Leaf_Blight/
   ├── Corn_(maize)___healthy/
   ├── Grape___Black_rot/
   ├── Grape___Esca_(Black_Measles)/
   ├── Grape___Leaf_blight_(Isariopsis_Leaf_Spot)/
   ├── Grape___healthy/
   ├── Peach___Bacterial_spot/
   ├── Peach___healthy/
   ├── Pepper,_bell___Bacterial_spot/
   ├── Pepper,_bell___healthy/
   ├── Potato___Early_blight/
   ├── Potato___Late_blight/
   ├── Potato___healthy/
   ├── Squash___Powdery_mildew/
   ├── Strawberry___Leaf_scorch/
   ├── Strawberry___healthy/
   ├── Tomato___Bacterial_spot/
   ├── Tomato___Early_blight/
   ├── Tomato___Late_blight/
   ├── Tomato___Leaf_Mold/
   ├── Tomato___Septoria_leaf_spot/
   ├── Tomato___Spider_mites Two-spotted_spider_mite/
   ├── Tomato___Target_Spot/
   ├── Tomato___Tomato_Yellow_Leaf_Curl_Virus/
   ├── Tomato___Tomato_mosaic_virus/
   └── Tomato___healthy/

3. Run: python train_model.py
4. Model saved to: models/plant_disease_model.h5
========================================================
"""

import os
import json
import numpy as np

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers, models
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    from tensorflow.keras.callbacks import (
        EarlyStopping, ReduceLROnPlateau, ModelCheckpoint, TensorBoard
    )
except ImportError:
    print("TensorFlow is required. Install with: pip install tensorflow")
    exit(1)

# ===================== CONFIGURATION =====================

IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 30
LEARNING_RATE = 0.001
FINE_TUNE_EPOCHS = 10
FINE_TUNE_LR = 0.0001

DATASET_PATH = 'dataset'  # Path to PlantVillage dataset
MODEL_PATH = 'models/plant_disease_model.h5'
CLASSES_PATH = 'models/class_indices.json'


# ===================== DATA PREPARATION =====================

def prepare_data(dataset_path):
    """
    Prepare train and validation generators with augmentation.
    Uses 80/20 train/val split.
    """
    # Training data with augmentation
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=30,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        vertical_flip=False,
        fill_mode='nearest',
        brightness_range=[0.8, 1.2],
        validation_split=0.2
    )

    train_gen = train_datagen.flow_from_directory(
        dataset_path,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training',
        shuffle=True,
        seed=42
    )

    val_gen = train_datagen.flow_from_directory(
        dataset_path,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation',
        shuffle=False,
        seed=42
    )

    return train_gen, val_gen


# ===================== MODEL BUILDING =====================

def build_model(num_classes):
    """
    Build CNN using MobileNetV2 pretrained on ImageNet.
    Transfer learning approach for high accuracy on PlantVillage.
    """
    # Load pretrained MobileNetV2 (excluding top classification layer)
    base_model = keras.applications.MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights='imagenet'
    )

    # Freeze all base model layers initially
    base_model.trainable = False

    # Build classification head
    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.BatchNormalization(),
        layers.Dense(512, activation='relu'),
        layers.Dropout(0.5),
        layers.BatchNormalization(),
        layers.Dense(256, activation='relu'),
        layers.Dropout(0.3),
        layers.Dense(num_classes, activation='softmax')
    ])

    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=LEARNING_RATE),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model, base_model


def fine_tune_model(model, base_model, num_classes):
    """
    Fine-tune the last 30 layers of MobileNetV2 for better accuracy.
    This step significantly improves prediction quality.
    """
    # Unfreeze the last 30 layers of the base model
    base_model.trainable = True
    for layer in base_model.layers[:-30]:
        layer.trainable = False

    # Recompile with lower learning rate
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=FINE_TUNE_LR),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model


# ===================== TRAINING =====================

def train():
    """Main training function."""
    print("\n" + "=" * 60)
    print("🌿 PlantVillage Disease Detection - Model Training")
    print("=" * 60)
    print(f"TensorFlow version: {tf.__version__}")
    print(f"GPU available: {len(tf.config.list_physical_devices('GPU')) > 0}")

    if not os.path.exists(DATASET_PATH):
        print(f"\n❌ Dataset not found at '{DATASET_PATH}'")
        print("Please download PlantVillage dataset from Kaggle:")
        print("https://www.kaggle.com/datasets/emmarex/plantdisease")
        print(f"\nPlace extracted folders in: {DATASET_PATH}/")
        return

    os.makedirs('models', exist_ok=True)

    # Prepare data
    print("\n📂 Loading dataset...")
    train_gen, val_gen = prepare_data(DATASET_PATH)
    num_classes = train_gen.num_classes

    print(f"   Classes found: {num_classes}")
    print(f"   Training samples: {train_gen.samples}")
    print(f"   Validation samples: {val_gen.samples}")
    print(f"   Class names: {list(train_gen.class_indices.keys())[:5]}...")

    # Save class indices
    with open(CLASSES_PATH, 'w') as f:
        json.dump(train_gen.class_indices, f, indent=2)
    print(f"   Class indices saved to {CLASSES_PATH}")

    # Build model
    print("\n🏗️  Building MobileNetV2 transfer learning model...")
    model, base_model = build_model(num_classes)
    model.summary()

    # Callbacks
    callbacks = [
        EarlyStopping(
            monitor='val_accuracy',
            patience=5,
            restore_best_weights=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=3,
            min_lr=1e-7,
            verbose=1
        ),
        ModelCheckpoint(
            MODEL_PATH,
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        )
    ]

    # Stage 1: Train classification head (base frozen)
    print("\n" + "=" * 60)
    print("📊 Stage 1: Training classification head (base frozen)")
    print("=" * 60)

    history1 = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=EPOCHS,
        callbacks=callbacks
    )

    print(f"\n   Stage 1 Best Val Accuracy: {max(history1.history['val_accuracy']):.4f}")

    # Stage 2: Fine-tune last 30 layers of MobileNetV2
    print("\n" + "=" * 60)
    print("🔧 Stage 2: Fine-tuning last 30 layers of MobileNetV2")
    print("=" * 60)

    model = fine_tune_model(model, base_model, num_classes)

    fine_tune_callbacks = [
        EarlyStopping(
            monitor='val_accuracy',
            patience=5,
            restore_best_weights=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=2,
            min_lr=1e-8,
            verbose=1
        ),
        ModelCheckpoint(
            MODEL_PATH,
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        )
    ]

    history2 = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=FINE_TUNE_EPOCHS,
        callbacks=fine_tune_callbacks
    )

    # Final results
    print("\n" + "=" * 60)
    print("✅ Training Complete!")
    print("=" * 60)
    print(f"   Model saved to: {MODEL_PATH}")
    print(f"   Stage 1 Best Val Accuracy: {max(history1.history['val_accuracy']):.4f}")
    print(f"   Stage 2 Best Val Accuracy: {max(history2.history['val_accuracy']):.4f}")
    print(f"   Total classes: {num_classes}")
    print(f"   Class indices: {CLASSES_PATH}")
    print("\n🎉 You can now run 'python app.py' to use the trained model!")


if __name__ == '__main__':
    train()
