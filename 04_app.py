import streamlit as st
import pickle
import pandas as pd

# Page config
st.set_page_config(
    page_title="News Category Classification",
    page_icon="📰",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #1f77b4;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    color: gray;
}
.box {
    padding: 20px;
    border-radius: 10px;
    background-color: white;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("<div class='title'>📰 News Category Classification</div>", unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Classify news articles using Naive Bayes & NLP</div>", unsafe_allow_html=True)

st.write("")

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Layout
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### ✍️ Enter News Text")

    news_text = st.text_area(
        "",
        height=220,
        placeholder="Type or paste a news article here..."
    )

    classify_button = st.button("🚀 Classify News")

with col2:
    st.markdown("### 📚 Categories")

    st.info("""
    🏏 Sports  
    💻 Technology  
    💼 Business  
    🏛 Politics
    """)

# Prediction
if classify_button:

    if news_text.strip() == "":
        st.warning("⚠️ Please enter news text")
    else:

        transformed = vectorizer.transform([news_text])

        prediction = model.predict(transformed)

        probability = model.predict_proba(transformed)

        categories = model.classes_

        st.markdown("---")

        st.subheader("🧠 Prediction Result")

        st.success(f"Predicted Category: **{prediction[0]}**")

        st.subheader("📊 Prediction Probability")

        prob_df = pd.DataFrame({
            "Category": categories,
            "Probability (%)": [
                round(p * 100, 2)
                for p in probability[0]
            ]
        })

        st.table(prob_df.sort_values(
            by="Probability (%)",
            ascending=False
        ))

        st.subheader("📖 About Naive Bayes")

        st.write("""
        Naive Bayes is a probabilistic machine learning algorithm commonly used for text classification tasks.

        It works by:
        - Calculating word probabilities
        - Identifying patterns in text
        - Predicting the most likely category

        Naive Bayes performs efficiently for NLP applications like:
        - Spam detection
        - Sentiment analysis
        - News classification
        """)

# Footer
st.markdown("---")
st.caption("Built using Python, Scikit-learn, NLP & Streamlit")