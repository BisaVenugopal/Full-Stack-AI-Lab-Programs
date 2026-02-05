from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

app = Flask(__name__)
CORS(app)

# Load trained model
model = pickle.load(open("fake_news_model.pkl", "rb"))
vectorizer = pickle.load(open("fake_news_vectorizer.pkl", "rb"))

@app.route('/')
def home():
    return "Fake News Detection API Running"

@app.route('/detect', methods=['POST'])
def detect_fake_news():
    data = request.json
    news_text = data['news']

    vector = vectorizer.transform([news_text])
    prediction = model.predict(vector)

    return jsonify({
        "result": prediction[0]
    })

if __name__ == '__main__':
    app.run(debug=True)
