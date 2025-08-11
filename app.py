from flask import Flask

app = Flask(__name__)

@app.route("/", method=['GET'])
def home():
    return "Hello World"

if __name__ == "main":