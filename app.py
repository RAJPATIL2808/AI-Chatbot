from flask import Flask, render_template, request
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

app = Flask(__name__)

# Read API Key from .env
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""

    if request.method == "POST":

        question = request.form["question"]

        try:
            response = model.generate_content(question)
            answer = response.text

        except Exception as e:
            answer = f"Error: {e}"

    return render_template("index.html", answer=answer)


if __name__ == "__main__":
    app.run(debug=True)