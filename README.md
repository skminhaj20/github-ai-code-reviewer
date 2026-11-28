# GitHub AI Code Reviewer

An AI-powered code review application that integrates with GitHub and Google's Gemini API to analyze source code and identify potential bugs, security vulnerabilities, performance issues, and code quality improvements.

## 🚀 Project Overview

GitHub AI Code Reviewer aims to automate the initial code review process using Generative AI.

The application fetches repository and pull request information from GitHub and uses Gemini to analyze code and provide review suggestions.

## 🛠️ Tech Stack

- **Language:** Python
- **Backend:** FastAPI
- **AI Model:** Google Gemini API
- **GitHub Integration:** GitHub REST API
- **HTTP Client:** HTTPX
- **Data Validation:** Pydantic
- **Environment Management:** Python dotenv
- **Database:** PostgreSQL (planned)

## ✨ Implemented Features

- FastAPI backend with modular routing.
- Fetch GitHub repository details.
- Retrieve pull requests from public repositories.
- Fetch changed files and code patches from pull requests.
- Gemini API integration for AI-generated responses.
- Initial AI code analysis engine.
- Basic code review for potential bugs, security issues, performance, and code quality.

## 📂 Project Structure

```text
github-ai-code-reviewer/
│
├── app/
│   ├── ai/
│   │   ├── __init__.py
│   │   └── analyzer.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── review.py
│   │   └── repository.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── github_service.py
│   │   └── gemini_service.py
│   │
│   └── main.py
│
├── .env
├── .gitignore
├── requirements.txt
├── test_gemini.py
├── test_analyzer.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/skminhaj20/github-ai-code-reviewer.git
cd github-ai-code-reviewer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Never commit your `.env` file or expose your API key.

## ▶️ Running the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000
```

To explore and test the API endpoints, open:

```text
http://127.0.0.1:8000/docs
```

## 🗺️ Project Roadmap

- [x] FastAPI backend setup
- [x] GitHub repository integration
- [x] Pull request retrieval
- [x] Changed file retrieval
- [x] Gemini API integration
- [x] Initial AI code analysis engine
- [ ] Complete AI-powered pull request review workflow
- [ ] Structured code review findings
- [ ] PostgreSQL database integration
- [ ] Review history and management
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Gemini function calling / tool integration
- [ ] LangGraph-based review workflow
- [ ] Automated testing
- [ ] Docker integration
- [ ] Frontend development
- [ ] Deployment

## 🎯 Project Goal

Build a practical AI-powered code review system that helps developers identify potential problems in their code, understand suggested improvements, and improve overall software quality.

## 👨‍💻 Author

**Shaik Minhaj**

GitHub: [@skminhaj20](https://github.com/skminhaj20)