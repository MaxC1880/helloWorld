# app.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    # This is the text your screenshot should show in the browser
    return "Hello World from Maxwell Chin!"

if __name__ == "__main__":
    # Run locally at http://127.0.0.1:5000/
    app.run(host="127.0.0.1", port=5000, debug=True)