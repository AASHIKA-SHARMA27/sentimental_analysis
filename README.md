# Sentiment Analysis using NLP

This project is a beginner-friendly implementation of **Sentiment Analysis** using **Natural Language Processing (NLP)** and **Machine Learning**. It classifies user-entered text as **Positive** or **Negative** using a Logistic Regression model trained on a labeled sentiment dataset.

The project was built to understand the complete NLP workflow—from text preprocessing and feature extraction to model training and deployment with Streamlit.

**Try the app here:** [Sentiment Analysis](https://my-sentiment.streamlit.app/)
---

## Project Objectives

- Learn the fundamentals of Natural Language Processing (NLP)
- Convert text data into numerical features using TF-IDF
- Train a machine learning model for text classification
- Deploy the trained model using Streamlit
- Understand the end-to-end workflow of an NLP project

---

## Features

- Classifies text as Positive or Negative
- Uses TF-IDF Vectorization for feature extraction
- Logistic Regression classifier
- Interactive Streamlit web application
- Loads a pre-trained model for fast predictions

---

## Technologies Used

- Python
- Natural Language Processing (NLP)
- Scikit-learn
- Streamlit
- Pandas
- Joblib

---

## Machine Learning Workflow

1. Load the sentiment dataset
2. Split text and labels
3. Convert text into numerical vectors using **TF-IDF**
4. Split the dataset into training and testing sets
5. Train a **Logistic Regression** model
6. Save the trained model and vectorizer
7. Build a Streamlit interface for predictions

---

## Project Structure

```
Sentiment_Analysis/
│── app.py
│── model.pkl
│── vect.pkl
│── sentimentData.csv
│── requirements.txt
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/AASHIKA-SHARMA27/Sentiment_Analysis.git
```

### Navigate to the project folder

```bash
cd Sentiment_Analysis
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

---

## Example

**Input**

```
I really enjoyed this movie.
```

**Output**

```
Positive
```

---

**Input**

```
The service was terrible.
```

**Output**

```
Negative
```

---

## Concepts Learned

- Natural Language Processing (NLP)
- Text Preprocessing
- Feature Extraction
- TF-IDF Vectorization
- Logistic Regression
- Model Serialization using Joblib
- Streamlit Deployment

---


---

> **Note:** This project was developed for learning and practicing Natural Language Processing (NLP) concepts using classical machine learning techniques.
