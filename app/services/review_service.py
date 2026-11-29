from app.services.github_service import fetch_pull_request_files
from app.ai.analyzer import analyze_code


def review_pull_request(owner: str, repo: str, pull_number: int):

    files = fetch_pull_request_files(owner, repo, pull_number)

    file_changes = []
    skipped_files = []

    for file in files:
        filename = file.get("filename")
        patch = file.get("patch")

        if not patch:
            skipped_files.append(filename)
            continue

        file_changes.append({
            "filename": filename,
            "patch": patch
        })

    total_files = len(files)
    analyzed_files = len(file_changes)

    if not file_changes:
        return {
            "summary": "No analyzable code changes found.",
            "findings": [],
            "total_files": total_files,
            "analyzed_files": 0,
            "skipped_files": skipped_files
        }

    review = analyze_code(file_changes)

    result = review.model_dump()

    result["total_files"] = total_files
    result["analyzed_files"] = analyzed_files
    result["skipped_files"] = skipped_files

    return result