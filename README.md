# GitHub AI Code Reviewer

An AI-powered application that reviews GitHub Pull Requests and identifies potential bugs, security vulnerabilities, performance issues, and code-quality problems using Google's Gemini API.

The application combines a **React frontend** with a **FastAPI backend**. It retrieves pull request changes through the GitHub REST API, analyzes code diffs with Gemini, validates structured findings, and stores review results in PostgreSQL so they can be viewed later.

## Features

- **GitHub integration:** Retrieve repository details, pull requests, and changed files through the GitHub REST API.
- **Pull request analysis:** Submit a GitHub Pull Request URL to generate an AI-powered code review.
- **Changed-file handling:** Process added, modified, and renamed files; skip deleted files and files without analyzable patches.
- **AI-powered review:** Use Google's Gemini API to inspect code changes for bugs, security vulnerabilities, performance issues, and code quality.
- **Structured findings:** Return each issue with its severity, category, file name, line number, explanation, and suggested fix.
- **Diff line validation:** Extract added line numbers from unified diffs and validate reported finding locations against the changed lines.
- **Prompt-injection protection:** Treat repository and pull-request content as untrusted input and instruct the model not to follow instructions embedded in code or diffs.
- **Input validation:** Validate pull-request URLs before making GitHub API requests.
- **Review history:** Save reviews and retrieve previous reviews for a repository.
- **Persistent storage:** Store repository information, review summaries, pull-request details, and individual findings in PostgreSQL.
- **Error handling:** Handle invalid URLs, unavailable GitHub resources, GitHub API failures, and Gemini service errors with appropriate responses.
- **Frontend dashboard:** Submit pull-request URLs, view review summaries and findings, and load saved review history.
- **Automated tests:** Use Pytest and mocked responses to test API routes, validation, analysis logic, and error handling.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | Backend REST API |
| React | Frontend user interface |
| Vite | Frontend development server and build tool |
| PostgreSQL | Persistent database |
| SQLAlchemy | ORM and database operations |
| Pydantic | Request and response validation |
| Google Gemini API | AI-powered code analysis |
| GitHub REST API | Repository and pull-request integration |
| HTTPX | HTTP requests |
| Pytest | Automated backend testing |
| Git & GitHub | Version control |

## Project Structure

```text
github-ai-code-reviewer/
│
├── app/
│   ├── ai/
│   │   └── analyzer.py
│   ├── database/
│   │   ├── connection.py
│   │   ├── dependencies.py
│   │   └── models.py
│   ├── routes/
│   │   ├── review.py
│   │   └── repository.py
│   ├── schemas/
│   │   └── review_schema.py
│   ├── services/
│   │   ├── github_service.py
│   │   ├── gemini_service.py
│   │   └── review_service.py
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── ...
│   ├── package.json
│   └── ...
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_api.py
│   ├── test_error_handling.py
│   ├── test_github_errors.py
│   ├── test_github_service.py
│   ├── test_review_service.py
│   ├── test_schema.py
│   └── test_url_validation.py
│
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

> The `.env` file is created locally and should not be committed to the repository.

## Getting Started

### Prerequisites

Install the following before running the project:

- Python 3.10 or later
- Node.js and npm
- PostgreSQL
- A Google Gemini API key
- A GitHub Personal Access Token (recommended for authenticated requests and higher API rate limits)

### 1. Clone the Repository

```bash
git clone https://github.com/skminhaj20/github-ai-code-reviewer.git
cd github-ai-code-reviewer
```

### 2. Set Up the Backend

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Make sure PostgreSQL is installed and running. Create the application database:

```sql
CREATE DATABASE github_ai_reviewer;
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and add the following values:

```env
GEMINI_API_KEY=your_gemini_api_key
GITHUB_TOKEN=your_github_personal_access_token

DB_HOST=localhost
DB_PORT=5432
DB_NAME=github_ai_reviewer
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
```

Get your Gemini API key from Google AI Studio and create a GitHub Personal Access Token in GitHub Developer Settings. Grant the token only the repository permissions required for the repositories you intend to review.

**Security:** Never commit `.env` or expose API keys, access tokens, or database passwords. The `.env` file should remain ignored by Git.

### 5. Run the Backend

From the project root, start FastAPI:

```bash
uvicorn app.main:app --reload
```

The backend runs at:

- API: `http://127.0.0.1:8000`
- Interactive API documentation: `http://127.0.0.1:8000/docs`

### 6. Run the Frontend

Open a **second terminal** and move into the frontend directory:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL printed by Vite, usually:

`http://localhost:5173/`

Keep both the backend and frontend terminals running while using the application.

## Application Workflow

1. The user enters a GitHub Pull Request URL in the React dashboard.
2. The frontend sends the URL to the FastAPI review endpoint.
3. FastAPI validates that the URL is a supported GitHub pull-request URL.
4. The GitHub service retrieves the pull-request details and changed files.
5. The application extracts available code diffs and handles file statuses. Deleted files and files without analyzable patches are skipped.
6. The AI analyzer sends the relevant code changes to Gemini for review.
7. The response is parsed and validated against the expected review schema.
8. Reported finding locations are checked against added lines in the unified diff.
9. SQLAlchemy stores the repository, review, and findings in PostgreSQL.
10. The backend returns the review result to the frontend, which displays the summary, findings, and any skipped files.
11. The user can load previously saved reviews from the repository's review history.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Check application status |
| `GET` | `/api/repositories/{owner}/{repo}` | Retrieve repository details |
| `GET` | `/api/repositories/{owner}/{repo}/pulls` | Retrieve pull requests |
| `GET` | `/api/repositories/{owner}/{repo}/pulls/{pull_number}/files` | Retrieve changed files |
| `POST` | `/api/reviews` | Generate and save an AI-powered code review |
| `GET` | `/api/repositories/{owner}/{repo}/reviews` | Retrieve previous reviews for a repository |

## Example: Generate a Code Review

**Request**

```http
POST /api/reviews
Content-Type: application/json
```

**Request body**

```json
{
  "github_url": "https://github.com/fastapi/fastapi/pull/16407"
}
```

**Example response shape**

```json
{
  "message": "Pull request review completed and saved",
  "repository": "fastapi/fastapi",
  "pull_number": 16407,
  "reviews": {
    "summary": "Summary of the pull-request changes and review results.",
    "findings": [],
    "pull_request": {
      "number": 16407,
      "title": "Example pull request",
      "description": "Pull request description",
      "state": "open",
      "author": "contributor",
      "base_branch": "master",
      "head_branch": "feature-branch",
      "url": "https://github.com/fastapi/fastapi/pull/16407"
    },
    "total_files": 32,
    "analyzed_files": 32,
    "skipped_files": []
  }
}
```

The values above illustrate the response structure; actual pull-request details and review results depend on the submitted PR.

Each item in `findings` can contain:

- **Severity:** `CRITICAL`, `HIGH`, `MEDIUM`, or `LOW`.
- **Category:** `BUG`, `SECURITY`, `PERFORMANCE`, or `CODE_QUALITY`.
- **File and line:** The affected file name and changed-line number.
- **Explanation:** Why the code may cause a problem.
- **Suggested fix:** A proposed way to address the issue.

Files that cannot be analyzed are listed in `skipped_files`.

## Database Design

The application uses three main PostgreSQL tables:

| Table | Purpose |
|---|---|
| `repositories` | Stores GitHub repository information |
| `reviews` | Stores review summaries and pull-request details |
| `findings` | Stores individual AI-generated findings |

**Relationships**

```text
Repositories
    |
    | One-to-Many
    |
  Reviews
    |
    | One-to-Many
    |
 Findings
```

SQLAlchemy manages the relationships between these tables. A repository can have multiple reviews, and a review can contain multiple findings.

## System Architecture

```mermaid
flowchart TD
    U[User] --> FE[React Frontend]
    FE --> API[FastAPI Application]

    API --> RR[Review Routes]
    API --> RE[Repository Routes]

    RR --> RS[Review Service]
    RE --> GS[GitHub Service]
    RS --> GS
    GS --> GH[GitHub REST API]

    RS --> AI[AI Analyzer]
    AI --> GEM[Gemini API]

    RS --> ORM[SQLAlchemy ORM]
    RE --> ORM
    ORM --> DB[(PostgreSQL)]

    API --> FE
    FE --> U
```

## Running Tests

The backend uses Pytest for automated testing.

From the project root, run:

```bash
python -m pytest -v
```

The latest recorded test run during development had **29 passing tests**.

The test suite covers:

- Pydantic schema validation.
- AI analyzer response processing using mocked Gemini responses.
- Diff line-number extraction, including multiple hunks and malformed patches.
- Validation of AI-generated finding line numbers.
- Gemini API error handling.
- GitHub Pull Request URL validation.
- FastAPI endpoint testing.
- GitHub service functions using mocked HTTP responses.
- Review service logic, including renamed and deleted files.
- GitHub HTTP error handling and rate-limit detection.

Mocked responses are used where appropriate to avoid unnecessary external API calls during automated tests.

## Manual End-to-End Checks

The application was also manually tested during development:

- A valid public pull request was fetched and analyzed.
- An intentionally introduced discount-calculation bug was detected, with a finding pointing to the affected file and line and a suggested correction.
- Invalid pull-request URLs were rejected.
- Nonexistent or inaccessible GitHub pull requests/repositories returned a not-found response.
- Review history could be loaded from the dashboard.
- Saved review history remained available after restarting the backend and frontend, confirming database persistence.

AI-generated findings should still be reviewed by a developer before making code changes.

## Current Limitations

- Review quality depends on the Gemini model and the context available in the pull-request diff.
- Files without available diff patches are skipped.
- Deleted files are excluded from AI analysis.
- Large pull requests may require additional processing and context management.
- Access to private repositories depends on the permissions granted to the configured GitHub token.
- AI-generated findings are schema- and diff-line-validated, but they are not guaranteed to be correct and require human verification.
- The application currently analyzes pull requests on demand; it does not automatically review every new pull request.

## Future Enhancements

- Retrieval-Augmented Generation (RAG) for repository-level context.
- Gemini function calling and tool integration.
- LangGraph-based multi-step review workflows.
- Automated GitHub Pull Request review comments.
- Advanced review filtering and search.
- User authentication and repository management.
- Dockerization and deployment.

## Author

**Shaik Minhaj**

GitHub: https://github.com/skminhaj20