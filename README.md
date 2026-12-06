# GitHub AI Code Reviewer

An AI-powered code review application that analyzes GitHub Pull Requests and identifies potential bugs, security vulnerabilities, performance issues, and code quality problems using Google's Gemini API.

Built with FastAPI, PostgreSQL, SQLAlchemy, and the GitHub REST API, the application retrieves pull request changes, generates structured AI reviews, and stores review results for future reference.

## Features

- **GitHub Repository Integration:** Retrieve repository details using the GitHub REST API.
- **GitHub API Authentication:** Use GitHub Personal Access Tokens for authenticated API requests and increased rate limits.
- **Pull Request Retrieval:** Fetch pull requests and their details from GitHub repositories.
- **Changed File Extraction:** Retrieve changed files and code diffs from pull requests.
- **File Status Handling:** Identify added, modified, renamed, and deleted files.
- **AI-Powered Code Review:** Analyze code changes using Google's Gemini API.
- **Structured Review Findings:** Generate findings with severity, category, filename, line number, explanation, and suggested fix.
- **Diff Line Number Validation:** Extract added line numbers from unified diffs and validate AI-generated finding locations.
- **Prompt Injection Protection:** Treat GitHub-sourced content as untrusted input and instruct the AI to ignore embedded instructions.
- **Input Validation:** Validate GitHub Pull Request URLs before processing.
- **PostgreSQL Integration:** Store repository information, AI reviews, and individual findings.
- **Review History:** Retrieve previously generated reviews for a repository.
- **Error Handling:** Handle GitHub API, Gemini API, and database-related failures with appropriate HTTP responses.
- **Automated Testing:** Use Pytest and mocked responses to test application logic, API endpoints, validation, and error handling.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| PostgreSQL | Database |
| SQLAlchemy | ORM and database operations |
| Gemini API | AI-powered code analysis |
| GitHub REST API | Repository and Pull Request integration |
| Pydantic | Data validation and structured responses |
| HTTPX | HTTP requests |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## Project Structure

```text
github-ai-code-reviewer/
│
├── app/
│   ├── ai/
│   │   └── analyzer.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   ├── dependencies.py
│   │   └── models.py
│   │
│   ├── routes/
│   │   ├── review.py
│   │   └── repository.py
│   │
│   ├── schemas/
│   │   └── review_schema.py
│   │
│   ├── services/
│   │   ├── github_service.py
│   │   ├── gemini_service.py
│   │   └── review_service.py
│   │
│   └── main.py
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
├── .env
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/skminhaj20/github-ai-code-reviewer.git

cd github-ai-code-reviewer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Make sure PostgreSQL is installed and running.

Create the application database:

```sql
CREATE DATABASE github_ai_reviewer;
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key

GITHUB_TOKEN=your_github_personal_access_token

DB_HOST=localhost
DB_PORT=5432
DB_NAME=github_ai_reviewer
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
```

Obtain the required credentials:

- **Gemini API Key:** Google AI Studio.
- **GitHub Personal Access Token:** GitHub Developer Settings.

The GitHub token should have the required read-only repository permissions.

**Security:** Never commit your `.env` file or expose your API keys, tokens, or database password.

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

The application will be available at:

http://127.0.0.1:8000

Access interactive API documentation at:

http://127.0.0.1:8000/docs

## Application Workflow

1. The user submits a GitHub Pull Request URL.
2. FastAPI validates the URL and checks that it belongs to GitHub.
3. The GitHub REST API retrieves pull request details and changed files.
4. The application identifies file statuses and extracts available code diffs.
5. Files without analyzable patches and deleted files are skipped and tracked.
6. Gemini analyzes the available code changes for bugs, security vulnerabilities, performance issues, and code quality problems.
7. Pydantic validates the AI-generated response against the expected review schema.
8. The application validates reported line numbers against added lines in the unified diff.
9. SQLAlchemy stores the repository, review, and findings in PostgreSQL.
10. The API returns the review results to the user.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check application status |
| GET | `/api/repositories/{owner}/{repo}` | Retrieve repository details |
| GET | `/api/repositories/{owner}/{repo}/pulls` | Retrieve pull requests |
| GET | `/api/repositories/{owner}/{repo}/pulls/{pull_number}/files` | Retrieve changed files |
| POST | `/api/reviews` | Generate and save an AI-powered code review |
| GET | `/api/repositories/{owner}/{repo}/reviews` | Retrieve previous reviews for a repository |

## Example: Generate a Code Review

**Request:**

```http
POST /api/reviews
```

**Request Body:**

```json
{
    "github_url": "https://github.com/fastapi/fastapi/pull/16407"
}
```

**Example Response:**

```json
{
    "message": "Pull request review completed and saved",
    "repository": "fastapi/fastapi",
    "pull_number": 16407,
    "reviews": {
        "summary": "The PR successfully addresses several documentation issues. No bugs, security vulnerabilities, or performance issues were found.",
        "findings": [],
        "pull_request": {
            "number": 16407,
            "title": "Fix docs issues",
            "description": "Pull request description",
            "state": "open",
            "author": "YuriiMotov",
            "base_branch": "master",
            "head_branch": "fix-docs-issues",
            "url": "https://github.com/fastapi/fastapi/pull/16407"
        },
        "total_files": 32,
        "analyzed_files": 32,
        "skipped_files": []
    }
}
```

The `findings` list contains structured information about identified code issues, including:

- **Severity:** CRITICAL, HIGH, MEDIUM, or LOW.
- **Category:** BUG, SECURITY, PERFORMANCE, or CODE_QUALITY.
- Affected filename and line number.
- Issue description and explanation.
- Suggested fix.

Files that cannot be analyzed are reported in `skipped_files`.

Review results are stored in PostgreSQL and can be retrieved through the review history endpoint.

## Database Design

The application uses three main database tables:

| Table | Purpose |
|---|---|
| repositories | Stores GitHub repository information |
| reviews | Stores generated review summaries and pull request details |
| findings | Stores individual AI-generated code review findings |

**Database Relationships:**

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

SQLAlchemy manages the relationships between these tables.

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[FastAPI Application]

    B --> C[Review API]
    B --> D[Repository API]

    C --> E[Review Service]
    E --> F[GitHub Service]
    F --> G[GitHub REST API]

    E --> H[AI Analyzer]
    H --> I[Gemini API]

    E --> J[SQLAlchemy ORM]
    J --> K[(PostgreSQL Database)]

    D --> F
    D --> J

    C --> L[Review Results]
    L --> A
```

## Running Tests

The project uses Pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

**Current Test Results: 29 Passing Tests**

Tests cover:

- Pydantic schema validation.
- AI analyzer response processing using mocked Gemini responses.
- Diff line-number extraction, including multiple hunks and malformed patches.
- AI-generated finding line-number validation.
- Gemini API error handling.
- GitHub Pull Request URL validation.
- FastAPI endpoint testing.
- GitHub service functions using mocked HTTP responses.
- Review service logic, including renamed and deleted files.
- GitHub HTTP error handling and rate-limit detection.

Mocked responses are used where appropriate to avoid unnecessary external API calls during testing.

## Current Limitations

- AI review quality depends on the Gemini model and should be verified by a developer.
- Files without available diff patches are skipped.
- Deleted files are excluded from AI analysis.
- Large pull requests may require additional processing and context management.
- GitHub access to private repositories depends on the permissions granted to the configured token.
- The application currently exposes REST APIs; a frontend dashboard has not yet been implemented.
- AI-generated findings are validated against the review schema, but they still require human verification.

## Future Enhancements

- Retrieval-Augmented Generation (RAG) for repository-level context.
- Gemini function calling and tool integration.
- LangGraph-based multi-step review workflows.
- Automated GitHub Pull Request review comments.
- Advanced review filtering and search.
- User authentication and repository management.
- Frontend dashboard development.
- Dockerization and deployment.

## Author

**Shaik Minhaj**

GitHub: https://github.com/skminhaj20