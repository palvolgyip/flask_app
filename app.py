from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from the cloud!"

@app.route("/about")
def about():
    return "This is my first Flask cloud app!"

if __name__ == "__main__":
    app.run(debug=True)