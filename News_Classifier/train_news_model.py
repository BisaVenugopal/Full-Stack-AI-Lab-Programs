import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
data = pd.read_csv("BBCNews.csv")

print(data.columns)  # confirm once

# Drop unwanted index column
data = data.drop(columns=['Unnamed: 0'])

# Rename columns to standard names
data = data.rename(columns={
    'descr': 'text',
    'tags': 'category'
})

# Features and labels
X = data['text']
y = data['category']

# Vectorization
vectorizer = TfidfVectorizer(
    stop_words='english',
    max_features=6000
)
X_vec = vectorizer.fit_transform(X)

# Train model
model = MultinomialNB()
model.fit(X_vec, y)

# Save model and vectorizer
pickle.dump(model, open("news_model.pkl", "wb"))
pickle.dump(vectorizer, open("news_vectorizer.pkl", "wb"))

print("✅ News classification model trained and saved successfully")
