"""
CNN Model Architecture for Healthcare Anomaly Detection
Implements a 1D CNN suitable for time-series medical data (e.g., ECG signals)
"""

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    Conv1D, MaxPooling1D, Flatten, Dense, 
    Dropout, BatchNormalization, InputLayer
)
from tensorflow.keras.metrics import Precision, Recall
from typing import Tuple


def create_cnn_model(input_shape: Tuple[int, int] = (187, 1)) -> tf.keras.Model:
    """
    Create a 1D CNN model for binary classification of time-series data.
    
    Architecture:
    - Input: Time-series data of shape (sequence_length, 1)
    - Conv1D layers with increasing filters (32, 64, 128)
    - Batch normalization for stable training
    - Max pooling for dimensionality reduction
    - Dense layers for classification
    
    Args:
        input_shape: Tuple of (sequence_length, channels). Default (187, 1) for ECG-like data.
        
    Returns:
        Compiled Keras model ready for training.
    """
    model = Sequential([
        InputLayer(input_shape=input_shape),
        
        # First convolutional block
        Conv1D(32, kernel_size=5, activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling1D(pool_size=2),
        
        # Second convolutional block
        Conv1D(64, kernel_size=5, activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling1D(pool_size=2),
        
        # Third convolutional block
        Conv1D(128, kernel_size=3, activation='relu', padding='same'),
        
        # Classification head
        Flatten(),
        Dense(128, activation='relu'),
        Dropout(0.3),
        Dense(1, activation='sigmoid')
    ])
    
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy', Precision(name='precision'), Recall(name='recall')]
    )
    
    return model


def get_model_summary(model: tf.keras.Model) -> str:
    """
    Get a formatted string representation of the model architecture.
    
    Args:
        model: Keras model instance.
        
    Returns:
        String containing model summary.
    """
    import io
    import sys
    
    old_stdout = sys.stdout
    sys.stdout = buffer = io.StringIO()
    model.summary()
    sys.stdout = old_stdout
    
    return buffer.getvalue()

