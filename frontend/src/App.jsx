import { useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [githubUrl, setGithubUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [review, setReview] = useState(null);

  const [history, setHistory] = useState(null);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [historyError, setHistoryError] = useState("");

  // Analyze the GitHub Pull Request
  const handleReview = async (e) => {
    e.preventDefault();

    setLoading(true);
    setError("");
    setReview(null);

    try {
      const response = await fetch(`${API_URL}/api/reviews`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ github_url: githubUrl }),
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        if (response.status === 503) {
          throw new Error(
            "AI service is temporarily unavailable. Please try again in a few minutes."
          );
        }

        throw new Error(
          data.detail || `Review failed with status ${response.status}.`
        );
      }

      setReview(data.reviews);
    } catch (error) {
      if (error.message === "Failed to fetch") {
        setError(
          "Unable to connect to the backend. Make sure FastAPI is running."
        );
      } else {
        setError(error.message);
      }
    } finally {
      setLoading(false);
    }
  };

  // Load previously saved reviews for the repository
  const handleLoadHistory = async () => {
    setHistoryLoading(true);
    setHistoryError("");
    setHistory(null);

    try {
      const url = new URL(githubUrl.trim());

      if (url.hostname !== "github.com") {
        throw new Error("Please enter a valid GitHub URL.");
      }

      const parts = url.pathname.split("/").filter(Boolean);

      if (parts.length < 2) {
        throw new Error("Enter a valid GitHub repository or PR URL.");
      }

      const owner = parts[0];
      const repo = parts[1].replace(/\.git$/, "");

      const response = await fetch(
        `${API_URL}/api/repositories/${encodeURIComponent(owner)}/${encodeURIComponent(repo)}/reviews`
      );

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        throw new Error(data.detail || "Unable to load review history.");
      }

      setHistory(data);
    } catch (error) {
      setHistoryError(
        error.message === "Failed to fetch"
          ? "Unable to connect to the backend."
          : error.message
      );
    } finally {
      setHistoryLoading(false);
    }
  };

  return (
    <div className="app">
      <nav className="navbar">
        <div className="logo">
          <span className="logo-icon">{"</>"}</span>
          <span>
            CodeReviewer<span className="highlight">AI</span>
          </span>
        </div>

        <div className="nav-label">AI CODE REVIEW PLATFORM</div>
      </nav>

      <main className="main-content">
        {/* Hero Section */}
        <section className="hero">
          <div className="badge">AI-POWERED CODE ANALYSIS</div>

          <h1>
            Review code smarter.
            <br />
            <span>Ship with confidence.</span>
          </h1>

          <p>
            Analyze your GitHub Pull Requests with AI. Identify bugs, security
            vulnerabilities, performance issues, and code quality improvements.
          </p>
        </section>

        {/* GitHub PR Input */}
        <section className="review-card">
          <h2>Start a Code Review</h2>
          <p>Paste your GitHub Pull Request URL below.</p>

          <form onSubmit={handleReview}>
            <label htmlFor="githubUrl">GitHub Pull Request URL</label>

            <input
              id="githubUrl"
              type="url"
              placeholder="https://github.com/owner/repository/pull/123"
              value={githubUrl}
              onChange={(e) => setGithubUrl(e.target.value)}
              required
            />

            <button type="submit" disabled={loading}>
              {loading ? "Analyzing..." : "Analyze Pull Request →"}
            </button>
          </form>
        </section>

        {/* Error Message */}
        {error && (
          <div className="error-message">
            <strong>Review failed:</strong> {error}
          </div>
        )}

        {/* Loading Message */}
        {loading && (
          <div className="loading-message">
            Fetching Pull Request and analyzing code with Gemini...
          </div>
        )}

        {/* Review Results */}
        {review ? (
          <section className="results-section">
            <div className="section-heading">
              <h2>Review Results</h2>
              <span>Analysis Complete</span>
            </div>

            <div className="result-card">
              <h3>Review Summary</h3>
              <p>{review.summary}</p>

              {review.pull_request && (
                <p className="pr-details">
                  <a
                    href={review.pull_request.url}
                    target="_blank"
                    rel="noreferrer"
                  >
                    {review.pull_request.title}
                  </a>{" "}
                  by {review.pull_request.author}
                </p>
              )}

              {/* Review Statistics */}
              <div className="review-stats">
                <div>
                  <strong>{review.total_files}</strong>
                  <span>Total Files</span>
                </div>

                <div>
                  <strong>{review.analyzed_files}</strong>
                  <span>Analyzed</span>
                </div>

                <div>
                  <strong>{review.skipped_files?.length || 0}</strong>
                  <span>Skipped</span>
                </div>

                <div>
                  <strong>{review.findings.length}</strong>
                  <span>Issues Found</span>
                </div>
              </div>
            </div>

            <h3 className="findings-heading">Code Review Findings</h3>

            {/* Findings */}
            {review.findings.length === 0 ? (
              <div className="empty-state">
                <h3>No Issues Found!</h3>
                <p>
                  Gemini did not identify any issues in the analyzed changes.
                </p>
              </div>
            ) : (
              review.findings.map((finding, index) => (
                <div className="finding-card" key={index}>
                  <div className="finding-header">
                    <span
                      className={`severity ${finding.severity.toLowerCase()}`}
                    >
                      {finding.severity}
                    </span>

                    <span className="category">{finding.category}</span>
                  </div>

                  <h4>{finding.issue}</h4>

                  <p className="finding-file">
                    {finding.file}
                    {finding.line ? ` : Line ${finding.line}` : ""}
                  </p>

                  <p>{finding.explanation}</p>

                  <div className="suggested-fix">
                    <strong>Suggested Fix:</strong>
                    <p>{finding.suggested_fix}</p>
                  </div>
                </div>
              ))
            )}

            {/* Skipped Files */}
            {review.skipped_files?.length > 0 && (
              <div className="skipped-section">
                <h3>Skipped Files</h3>

                {review.skipped_files.map((file, index) => (
                  <p key={index}>
                    <strong>{file.filename}</strong> — {file.reason}
                  </p>
                ))}
              </div>
            )}
          </section>
        ) : (
          !loading &&
          !error && (
            <section className="results-section">
              <div className="section-heading">
                <h2>Review Results</h2>
                <span>AI Analysis</span>
              </div>

              <div className="empty-state">
                <div className="empty-icon">{"</>"}</div>
                <h3>Ready to review your code?</h3>
                <p>
                  Submit a GitHub Pull Request URL to see your AI-powered code
                  review results here.
                </p>
              </div>
            </section>
          )
        )}

        {/* Review History */}
        <section className="history-section">
          <div className="history-heading">
            <h2>Review History</h2>

            <button
              onClick={handleLoadHistory}
              disabled={historyLoading || !githubUrl.trim()}
            >
              {historyLoading ? "Loading..." : "Load History"}
            </button>
          </div>

          {historyError && (
            <p className="error-message">{historyError}</p>
          )}

          {history && (
            <>
              <p className="history-count">
                {history.repository} · {history.total_reviews} reviews
              </p>

              {history.reviews.length === 0 ? (
                <p>No previous reviews found.</p>
              ) : (
                history.reviews.map((item) => (
                  <div className="history-card" key={item.review_id}>
                    <div className="history-card-header">
                      <h3>Pull Request #{item.pull_number}</h3>

                      <span>
                        {new Date(item.created_at).toLocaleString()}
                      </span>
                    </div>

                    <p>{item.summary}</p>

                    <div className="history-findings">
                      Findings: {item.findings.length}
                    </div>
                  </div>
                ))
              )}
            </>
          )}
        </section>

        {/* Footer */}
        <footer>
          Built with React, FastAPI, PostgreSQL and Gemini AI
        </footer>
      </main>
    </div>
  );
}

export default App;