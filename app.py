from flask import Flask, jsonify
import jwt
import time
import os

app = Flask(__name__)

@app.route('/token', methods=['GET'])
def generate_token():
    access_key = os.getenv("KLING_ACCESS_KEY")
    secret_key = os.getenv("KLING_SECRET_KEY")

    headers = {
        "alg": "HS256",
        "typ": "JWT"
    }

    payload = {
        "iss": access_key,
        "exp": int(time.time()) + 1800,
        "nbf": int(time.time()) - 5
    }

    token = jwt.encode(
        payload,
        secret_key,
        algorithm="HS256",
        headers=headers
    )

    return jsonify({
        "token": token
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)