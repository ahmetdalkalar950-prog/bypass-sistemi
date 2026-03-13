from flask import Flask, request, jsonify
import random
import string

app = Flask(__name__)

database = {}

@app.route('/')
def home():
    return "<h1>Bypass Sistemi Calisiyor!</h1>"

@app.route('/generate')
def generate():
    new_key = "DELTA-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    database[new_key] = True
    return f"<h1>Senin Keyin: {new_key}</h1>"

@app.route('/verify')
def verify():
    user_key = request.args.get('key')
    if user_key in database:
        return jsonify({"status": "success", "valid": True})
    return jsonify({"status": "error", "valid": False})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
