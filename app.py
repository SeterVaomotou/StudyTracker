from flask import Flask
from app import create_app

app = create_app()

@app.route("/")
def home():
    return "Hello, world!"

@app.route("/about")
def about():
    return "About page"

if __name__ == "__main__":
    app.run(debug=True)