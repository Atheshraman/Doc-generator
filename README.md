CLICK THE LINK TO USE IT: https://doc-generator-flax.vercel.app/



# 📄 AI Documentation Generator

An AI-powered documentation generator that automatically converts Python source code or OpenAPI/Swagger JSON files into clean, developer-friendly Markdown documentation.

The application analyzes uploaded files, extracts structural information, and uses Google's Gemini model to generate professional README-style documentation in seconds.

---

## 🚀 Features

- 📂 Upload Python (`.py`) files
- 📄 Upload OpenAPI / Swagger JSON files
- 🤖 AI-powered documentation generation using Gemini 2.5 Flash
- 🔍 Automatic extraction of:
  - Functions
  - Classes
  - API Endpoints
  - Parameters
  - Request & Response examples
- 📝 Live Markdown preview
- 📋 Copy generated documentation
- 💾 Download documentation as `README.md`
- ⚠️ Input validation and error handling

---

## 🛠 Tech Stack

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- Flask
- Flask-CORS
- Python

### AI

- Google Gemini 2.5 Flash
- LangChain Google GenAI

### Deployment

- Frontend: Vercel
- Backend: Render

---

## 📁 Project Structure

```
DocGenerator/
│
├── backend/
│   ├── app.py
│   ├── agent.py
│   ├── ast_parser.py
│   ├── json_parser.py
│   ├── build_prompt.py
│   ├── llm.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/doc-generator.git
cd doc-generator
```

### Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file inside the backend folder.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## ▶️ Run the Application

```bash
python app.py
```

The backend will start at

```
http://127.0.0.1:5000
```

---

## 📤 Supported Input Files

### Python

- Flask Applications
- FastAPI Applications
- General Python Scripts
- Utility Modules

### JSON

- OpenAPI Specification
- Swagger API Definitions

---

## 📥 Output

The generated documentation includes:

- Project Overview
- API Endpoints (if applicable)
- Functions
- Classes
- Parameters
- Request & Response Examples
- cURL Examples
- Usage Instructions

---

## 🌐 Deployment

### Backend

Hosted on **Render**

### Frontend

Hosted on **Vercel**

---

## 🔄 Workflow

```text
Upload File
      │
      ▼
Detect File Type
      │
      ▼
Parse Source Code / JSON
      │
      ▼
Extract Metadata
      │
      ▼
Build AI Prompt
      │
      ▼
Gemini Generates Documentation
      │
      ▼
Render Markdown Preview
      │
      ▼
Copy or Download README
```

---

## 📸 Screenshots

### Upload Interface

(Add Screenshot)

### Generated Documentation

(Add Screenshot)

---

## 🎯 Future Improvements

- Support Java
- Support Spring Boot
- Support Node.js / Express
- Support Django
- Support ZIP project uploads
- Generate sequence diagrams
- Generate architecture diagrams
- Export PDF and DOCX
- Multi-language documentation generation

---

## 👨‍💻 Author

Athesh Raman

AI & Machine Learning Student

---

## 📄 License

This project is intended for educational and portfolio purposes.
