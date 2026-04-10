import os
from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv




app = Flask(__name__)

# Configure Gemini client
load_dotenv()
api_key = os.getenv("API_KEY")
print("loaded api =", api_key)
client = genai.Client(api_key=api_key)

@app.route("/", methods=["GET", "POST"])
def home():
    summary = ""

    if request.method == "POST":
        text = request.form["text"]
        prompt = f"Summarize this text clearly:\n{text}"

        try:
            response = client.models.generate_content(
                model = "gemini-3-flash-preview",
                contents=[
                    {
                        "role": "user",
                        "parts": [{"text": prompt}]
                    }
                ]
            )
            
            
            
            summary = response.text
        except Exception as e:
            summary = f"Error: {str(e)}"

    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)





