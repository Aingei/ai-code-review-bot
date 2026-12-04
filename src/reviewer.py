import requests

from diff_reader import get_diff

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5-coder:3b"


def review_diff(diff: str) -> str:
    """Send a diff to the LLM and return its review as text."""

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a code reviewer. Review the following git diff. Point out any bugs, security issues, or unclear names. Keep your answer short."},
            {"role": "user", "content": diff}
        ],
        "stream": False
    }
    
    response = requests.post(OLLAMA_URL, json=payload)
    return response.json()["message"]["content"]


if __name__ == "__main__":
    print(review_diff(get_diff()))