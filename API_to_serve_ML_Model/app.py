from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

app = Flask(__name__)
CORS(app)   # ⭐ THIS IS THE FIX ⭐

model = pickle.load(open("logistic_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    text = data['text']

    vectorized = vectorizer.transform([text])
    prediction = model.predict(vectorized)

    return jsonify({"prediction": prediction[0]})

if __name__ == '__main__':
    app.run(debug=True)

