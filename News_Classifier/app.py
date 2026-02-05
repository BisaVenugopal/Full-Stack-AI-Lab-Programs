from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

app = Flask(__name__)
CORS(app)

# Load trained model and vectorizer
model = pickle.load(open("news_model.pkl", "rb"))
vectorizer = pickle.load(open("news_vectorizer.pkl", "rb"))

@app.route('/')
def home():
    return "News Classifier API Running"

@app.route('/classify', methods=['POST'])
def classify_news():
    data = request.json
    news_text = data['news']

    vector = vectorizer.transform([news_text])
    prediction = model.predict(vector)

    return jsonify({
        "category": prediction[0]
    })

if __name__ == '__main__':
    app.run(debug=True)
