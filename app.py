from flask import Flask, render_template, request, jsonify
import subprocess

app = Flask(__name__)

def ask_llama(prompt):
    result = subprocess.run(
        ["ollama", "run", "llama3", prompt],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )
    return result.stdout.strip()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_text = request.json.get("text")
    reply = ask_llama(user_text)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)