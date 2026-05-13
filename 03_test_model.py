import pickle

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Sample text
sample_news = [
    "The government introduced a new education policy"
]

# Transform
sample_vector = vectorizer.transform(sample_news)

# Predict
prediction = model.predict(sample_vector)

print("📰 Predicted Category:", prediction[0])