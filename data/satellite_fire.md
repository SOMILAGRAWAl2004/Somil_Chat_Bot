# Project: Forest Fire Detection via Satellite Imagery

## Overview
A deep learning project that uses Convolutional Neural Networks (CNNs) to detect forest fires from satellite images.

- **Repository:** [Forest_fire_detection](https://github.com/SOMILAGRAWAl2004/Forest_fire_detection)
- **Language:** Python (Jupyter Notebook)
- **Type:** Computer Vision / Binary Image Classification
- **Status:** Complete

---

## Problem Statement
Forest fires cause widespread environmental damage and loss of life. Early detection using satellite imagery can significantly reduce response time. This project builds an automated detection model to classify satellite images as fire or no-fire.

---

## Approach

### Model Architecture
- **Type:** Convolutional Neural Network (CNN)
- **Task:** Binary classification (Fire / No Fire)
- **Input:** Satellite images

### Pipeline
1. Load and preprocess satellite image dataset
2. Augment training data (flips, rotations, etc.)
3. Design CNN architecture (convolutional layers → pooling → dense layers → sigmoid output)
4. Train the model with validation split
5. Evaluate accuracy, precision, and recall
6. Visualize predictions on test images

---

## Technologies Used

| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| Jupyter Notebook | Development & experimentation environment |
| TensorFlow / Keras | Deep learning framework for CNN |
| NumPy | Numerical operations |
| Matplotlib | Visualization of training curves and predictions |
| OpenCV / PIL | Image preprocessing |

---

## Key Skills Demonstrated
- CNN design and training
- Satellite image preprocessing
- Binary classification with deep learning
- Model evaluation (accuracy, loss curves)
- Python and Jupyter Notebook proficiency

---

## Somil's Role
- Solo developer
- Designed model architecture
- Handled data preprocessing and augmentation
- Trained, evaluated, and visualized the model

---

## Potential Extensions
- Multi-class classification (fire intensity levels)
- Real-time detection pipeline with drone/satellite feed
- Integration with alert systems (SMS / email notifications)
- Web interface for uploading images and viewing predictions
