from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # 👈 IMPORTANT

@app.route('/')
def home():
    return "Flask Server is Running"

@app.route('/message', methods=['POST'])
def get_message():
    data = request.json
    user_message = data['message']
    return jsonify({"reply": "Hello, " + user_message})

if __name__ == '__main__':
    app.run(debug=True)

