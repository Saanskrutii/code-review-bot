# 🤖 Code Review Bot

An AI-powered web app that instantly reviews your code and gives detailed feedback — just like a senior engineer would!

## ✨ Features

- Detects errors, warnings, security issues, and suggestions
- Gives your code a quality score out of 100
- Shows what your code does well
- Provides an improved version of your code
- Supports Python, JavaScript, C++, Java, SQL

## 🚀 How to Run

```bash
git clone https://github.com/Saanskrutii/code-review-bot.git
cd code-review-bot
pip install flask google-genai
export GEMINI_API_KEY=your_key_here
python3 app.py
```

Then open http://127.0.0.1:5000 in your browser!

## 🛠 Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **AI:** Google Gemini 2.0 Flash

## 📁 Project Structure

```
code-review-bot/
├── app.py              # Flask backend + Gemini AI integration
├── templates/
│   └── index.html      # Frontend UI
└── README.md
```

## 📄 License

MIT License

## 🐳 Run with Docker

### Build Docker Image

```bash
docker build -t code-review-bot .
```

### Run Docker Container

```bash
docker run -p 5001:5000 code-review-bot
```

Then open:

http://localhost:5001
