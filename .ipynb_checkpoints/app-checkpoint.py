
import streamlit as st
import joblib

# Load saved model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vect.pkl")

st.set_page_config(page_title="Sentiment Analysis")

st.title("Sentiment Analysis")

text = st.text_area("Enter your text")

if st.button("Predict"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        vector = vectorizer.transform([text])
        prediction = model.predict(vector)[0]

        if str(prediction).lower() == "positive":
            st.success("Positive Sentiment")
        elif str(prediction).lower() == "negative":
            st.error("Negative Sentiment")
        else:
            st.info("Neutral Sentiment")