import os
import sys

import requests

from reviewer import review_diff


def format_review_markdown(comments: list[dict]) -> str:
    """Convert review comment dicts into a readable Markdown comment for GitHub PR."""
    if not comments:
        return "##  AI Code Review\n\n✅ No issues found! Looks good to me."

    lines = ["##  AI Code Review\n"]
    for item in comments:
        severity = item.get("severity", "info")
        file_name = item.get("file", "unknown")
        comment = item.get("comment", "")
        lines.append(f"- **[{severity.upper()}]** `{file_name}`: {comment}")

    return "\n".join(lines)


def post_pr_comment(repo: str, pr_number: str, token: str, body: str) -> None:
    """Post a comment to a GitHub Pull Request using the GitHub REST API."""
    # จุดที่ 1: เติม URL ของ GitHub API สำหรับโพสต์คอมเมนต์ลง PR
    url = f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments"

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }
    payload = {"body": body}

    response = requests.post(url, headers=headers, json=payload, timeout=15)
    # จุดที่ 2: เช็กว่าถ้า status_code ไม่ใช่ 201 (Created) ให้ raise RuntimeError
    if response.status_code != 201:
        raise RuntimeError(f"Failed to post PR comment: {response.status_code} {response.text}")


def main() -> None:
    diff = os.environ.get("PR_DIFF", "").strip()
    if not diff:
        print("No diff found to review. Skipping.")
        return

    repo = os.environ["GITHUB_REPOSITORY"]
    pr_number = os.environ["PR_NUMBER"]
    token = os.environ["GITHUB_TOKEN"]

    try:
        # จุดที่ 3: เรียกฟังก์ชัน review_diff จาก reviewer.py
        comments = review_diff(diff)
    except RuntimeError as e:
        # ตามแผน CLAUDE.md: ถ้า LLM ล้มเหลว อย่าให้ CI พัง ให้โพสต์แจ้งเตือนแทน
        print(f"Review failed: {e}", file=sys.stderr)
        post_pr_comment(repo, pr_number, token, f"##  AI Code Review\n\n Review skipped: {e}")
        return

    markdown_body = format_review_markdown(comments)
    post_pr_comment(repo, pr_number, token, markdown_body)
    print("Successfully posted AI review comment to PR.")


if __name__ == "__main__":
    main()