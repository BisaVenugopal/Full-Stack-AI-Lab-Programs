import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.utils import shuffle

# Load datasets
fake = pd.read_csv("Fake.csv")
true = pd.read_csv("True.csv")

# Combine title + text (IMPORTANT)
fake['content'] = fake['title'] + " " + fake['text']
true['content'] = true['title'] + " " + true['text']

# Add labels
fake['label'] = 'fake'
true['label'] = 'real'

# Combine and shuffle
data = pd.concat([fake[['content','label']], true[['content','label']]])
data = shuffle(data, random_state=42)

X = data['content']
y = data['label']

# Vectorization
vectorizer = TfidfVectorizer(
    stop_words='english',
    max_features=8000
)

X_vec = vectorizer.fit_transform(X)

# Train model
model = LogisticRegression(max_iter=2000)
model.fit(X_vec, y)

# Save
pickle.dump(model, open("fake_news_model.pkl", "wb"))
pickle.dump(vectorizer, open("fake_news_vectorizer.pkl", "wb"))

print("✅ Fake News model trained correctly")
