from app.services.github_service import (
    fetch_pull_request_files,
    fetch_pull_request_details
)
from app.ai.analyzer import analyze_code


def review_pull_request(owner: str, repo: str, pull_number: int):

    pr_details = fetch_pull_request_details(owner, repo, pull_number)

    files = fetch_pull_request_files(owner, repo, pull_number)

    file_changes = []
    skipped_files = []

    for file in files:
        filename = file.get("filename")
        patch = file.get("patch")
        status = file.get("status")
        if status == "removed":
            skipped_files.append({
                "filename": filename,
                "status": status,
                "reason": "File was deleted in this pull request"
            })
            continue
        if not patch:
            skipped_files.append({
                "filename": filename,
                "status": status,
                "reason": "No diff patch available"
            })
            continue

        file_changes.append({
            "filename": filename,
            "previous_filename": file.get("previous_filename"),
            "status": status,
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
            "skipped_files": skipped_files,
            "pull_request": pr_details
        }

    review = analyze_code(file_changes, pr_details)

    result = review.model_dump()

    result["pull_request"] = pr_details
    result["total_files"] = total_files
    result["analyzed_files"] = analyzed_files
    result["skipped_files"] = skipped_files

    return result