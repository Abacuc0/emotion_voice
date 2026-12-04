# Emotion Voice – AI Emotion Recognition from Speech

> A simple yet fascinating project where Artificial Intelligence learns to **recognize human emotions from voice recordings**.

---

## Overview

**Emotion Voice** is a beginner-friendly AI project that explores the intersection between **audio processing** and **machine learning**.
The goal is to build a model that can listen to a voice and predict the **emotion** expressed (joy, sadness, anger, etc.).

I made this project to learn how to:

- Load and visualize sound data 🎵
- Extract meaningful features from audio (MFCC, chromxa, etc.) 🔍
- Train a machine learning model to classify emotions 🤖

## Datasets

The dataset used is [The Ryerson Audio-Visual Database of Emotional Speech and Song (RAVDESS)](https://zenodo.org/records/1188976)

**File naming convention**

Each of the RAVDESS files has a unique filename. The filename consists of a 7-part numerical identifier (e.g., 02-01-06-01-02-01-12.mp4). These identifiers define the stimulus characteristics:

*Filename identifiers*

* Modality (01 = full-AV, 02 = video-only, 03 = audio-only).
* Vocal channel (01 = speech, 02 = song).
* Emotion (01 = neutral, 02 = calm, 03 = happy, 04 = sad, 05 = angry, 06 = fearful, 07 = disgust, 08 = surprised).
* Emotional intensity (01 = normal, 02 = strong). NOTE: There is no strong intensity for the 'neutral' emotion.
* Statement (01 = "Kids are talking by the door", 02 = "Dogs are sitting by the door").
* Repetition (01 = 1st repetition, 02 = 2nd repetition).
* Actor (01 to 24. Odd numbered actors are male, even numbered actors are female).

*Filename example: 02-01-06-01-02-01-12.mp4*

1. Video-only (02)
2. Speech (01)
3. Fearful (06)
4. Normal intensity (01)
5. Statement "dogs" (02)
6. 1st Repetition (01)
7. 12th Actor (12)
8. Female, as the actor ID number is even.

## Project structure

emotion_voice/

  notebooks/

    data_process.ipynb    # Data processing

    explore_data.ipynb    # Data exploration

    model_training.ipynb  # Model training

  data_extract.py         # Data extraction

  .gitignore
  
  readme.Md

## Technologies Used

* **Python 3.12.1**
* **Librosa** → audio loading, trimming, feature extraction (MFCC, Mel spectrogram)
* **Scikit-learn** → classical ML models (SVM, Random Forest, Logistic Regression, etc.)
* **Matplotlib / Seaborn** → visualization
* **NumPy / Pandas** → data manipulation and processing

## Main Steps

### 1. **Data Exploration**

* Loading and visualizing the dataset
* Checking class distribution
* Analyzing amplitude variations

  More details available in the **`explore_data.ipynb`** notebook.

### 2. **Data Preprocessing**

* Normalization of audio signals
* Fixing audio duration (to ensure consistency)
* Silence trimming
* Resampling and feature extraction (MFCC & Mel spectrogram)

  See **`data_process.ipynb`** for implementation.

### 3. **Model Training & Evaluation**

* Training classical ML models (Random Forest, SVM, etc.)
* Evaluating performance on both feature sets (MFCC & Mel spectrogram)
* Comparing models based on accuracy and hyperparameter tuning (GridSearchCV)

  see **`model_training.ipynb`** for training and results.
