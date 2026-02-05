import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset with correct encoding
data = pd.read_csv("spam.csv", encoding='latin-1')

# Select and rename required columns
data = data[['v1', 'v2']]
data.columns = ['label', 'text']

X = data['text']
y = data['label']

# Vectorization
vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
X_vectorized = vectorizer.fit_transform(X)

# Train Naive Bayes model
model = MultinomialNB()
model.fit(X_vectorized, y)

# Save model and vectorizer
pickle.dump(model, open("naive_bayes_model.pkl", "wb"))
pickle.dump(vectorizer, open("tfidf_vectorizer_nb.pkl", "wb"))

print("Naive Bayes model trained and saved successfully")
