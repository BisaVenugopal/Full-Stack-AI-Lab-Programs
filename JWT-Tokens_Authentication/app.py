from flask import Flask, request, jsonify
from flask_cors import CORS
import jwt
import datetime
import pickle

app = Flask(__name__)
CORS(app)

SECRET_KEY = "mysecretkey"

model = pickle.load(open("logistic_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

# ---------------- LOGIN API ----------------
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data['username']
    password = data['password']

    # Simple hardcoded authentication
    if username == "admin" and password == "admin123":
        token = jwt.encode({
            'user': username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }, SECRET_KEY, algorithm="HS256")

        return jsonify({"token": token})
    else:
        return jsonify({"message": "Invalid credentials"}), 401


# ---------------- PROTECTED PREDICTION API ----------------
@app.route('/predict', methods=['POST'])
def predict():
    token = request.headers.get('Authorization')

    if not token:
        return jsonify({"message": "Token missing"}), 403

    try:
        jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    except:
        return jsonify({"message": "Invalid or expired token"}), 403

    data = request.json
    text = data['text']
    vectorized = vectorizer.transform([text])
    prediction = model.predict(vectorized)

    return jsonify({"prediction": prediction[0]})


if __name__ == '__main__':
    app.run(debug=True)
