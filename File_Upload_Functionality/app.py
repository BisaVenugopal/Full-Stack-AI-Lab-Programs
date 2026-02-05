from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

app = Flask(__name__)
CORS(app)

model = pickle.load(open("logistic_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

@app.route('/')
def home():
    return "Server Running"

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({"message": "No file uploaded"}), 400

    file = request.files['file']
    text = file.read().decode('utf-8')

    transformed = vectorizer.transform([text])
    prediction = model.predict(transformed)

    return jsonify({"prediction": prediction[0]})

if __name__ == '__main__':
    app.run(debug=True)

