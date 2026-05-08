from flask import Flask, render_template, jsonify, request
import google.generativeai as genai
import os

app = Flask(__name__)

def review_code(code: str, language: str) -> dict:
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise ValueError("GEMINI_API_KEY not set")
    
    client = genai.Client(api_key=key)
    
    prompt = f"""You are an expert code reviewer. Review the following {language} code and provide detailed feedback.

Code to review:
```{language}
{code}
```

Provide your review in this EXACT JSON format, no extra text:
{{
  "summary": "One line overall summary of the code",
  "score": <number from 0-100>,
  "issues": [
    {{
      "type": "error|warning|suggestion|security",
      "line": <line number or null>,
      "message": "Description of the issue"
    }}
  ],
  "positives": [
    "What the code does well"
  ],
  "improved_code": "The improved version of the code with fixes applied"
}}"""

    response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
    raw = response.text.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    import json
    return json.loads(raw)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():
    data = request.json
    code = data.get("code", "")
    language = data.get("language", "python")
    if not code.strip():
        return jsonify({"error": "No code provided"}), 400
    try:
        result = review_code(code, language)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
