from flask import Flask
from getname import random_name
from dotenv import load_dotenv
import os

load_dotenv()
app = Flask(__name__)

APP_KEY = os.getenv("FLASK_KEY")

print("APP_KEY", APP_KEY)

app.config['SECRET_KEY'] = os.getenv("APP_KEY")


@app.route("/")
def hello_world():
    return f"<h1>Behold, I am {random_name('superhero')}!</h1>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
