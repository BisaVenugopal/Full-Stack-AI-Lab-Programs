from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import sqlite3

app = Flask(__name__)
CORS(app)

# Load ML model
model = pickle.load(open("logistic_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

# Database initialization
def init_db():
    conn = sqlite3.connect("predictions.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            prediction TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# Prediction API
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    text = data['text']

    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]

    conn = sqlite3.connect("predictions.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO history (text, prediction) VALUES (?, ?)", (text, pred))
    conn.commit()
    conn.close()

    return jsonify({"prediction": pred})

# History API
@app.route('/history', methods=['GET'])
def history():
    conn = sqlite3.connect("predictions.db")
    cur = conn.cursor()
    cur.execute("SELECT text, prediction FROM history")
    rows = cur.fetchall()
    conn.close()

    data = [{"text": r[0], "prediction": r[1]} for r in rows]
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
