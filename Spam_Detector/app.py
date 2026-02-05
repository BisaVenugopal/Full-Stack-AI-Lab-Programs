from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

app = Flask(__name__)
CORS(app)

# Load trained spam detection model
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("spam_vectorizer.pkl", "rb"))

@app.route('/')
def home():
    return "Spam Detection API Running"

@app.route('/check', methods=['POST'])
def check_spam():
    data = request.json
    message = data['message']

    vector = vectorizer.transform([message])
    prediction = model.predict(vector)[0]

    return jsonify({"result": prediction})

if __name__ == '__main__':
    app.run(debug=True)
