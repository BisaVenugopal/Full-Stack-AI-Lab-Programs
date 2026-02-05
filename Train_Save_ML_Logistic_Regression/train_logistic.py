import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load dataset with correct encoding
data = pd.read_csv("spam.csv", encoding='latin-1')

# Keep only required columns and rename them
data = data[['v1', 'v2']]
data.columns = ['label', 'text']

# Split data
X = data['text']
y = data['label']

# Vectorization
vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
X_vectorized = vectorizer.fit_transform(X)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_vectorized, y)

# Save model
pickle.dump(model, open("logistic_model.pkl", "wb"))
pickle.dump(vectorizer, open("tfidf_vectorizer.pkl", "wb"))

print("Logistic Regression model trained and saved successfully")

