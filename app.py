from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Render Deployment Works!"

if __name__ == "__main__":
    app.run(debug=True)
