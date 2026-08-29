# app.py
from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Lampad test app is running! this is version 2"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
