import json
import os

import requests

from diff_reader import get_diff

MAX_DIFF_CHARS = 8000
# OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL = "qwen2.5-coder:3b"
SYSTEM_PROMPT = (
    "You are a code reviewer. Review the following git diff. "
    "Point out any bugs, security issues, or unclear names. "
    "Answer only in JSON using this format: "
    '{"comments": [{"severity": "low", "file": "<file path from the diff>", "comment": "<your review>"}]}. '
    'Severity must be one of "low", "medium", or "high". '
    'The "file" field must be a real file path that appears in the diff.'
)
REVIEW_SCHEMA = {
    "type": "object",
    "properties": {
        "comments": {
            "type": "array",
            "maxItems": 5,
            "items": {
                "type": "object",
                "properties": {
                    "severity": {"type": "string"},
                    "file": {"type": "string"},
                    "comment": {"type": "string"},
                },
                "required": ["severity", "file", "comment"],
            },
        }
    },
    "required": ["comments"],
}


def review_diff(diff: str) -> list[dict]:
    """Send a diff to the LLM and return its review comments as a list of dicts."""

    if len(diff) > MAX_DIFF_CHARS:
        raise RuntimeError(f"Diff is too large ({len(diff)} chars, limit is {MAX_DIFF_CHARS}). Split your changes into smaller commits.")
        
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": diff}
        ],
        "stream": False,
        "format": REVIEW_SCHEMA,
        "options": {"temperature": 0, "num_predict": 600}
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=300)
    except requests.exceptions.ConnectionError:
        raise RuntimeError("Cannot connect to Ollama. Is it running?")
    except requests.exceptions.Timeout:
        raise RuntimeError("Ollama did not respond in time.")
    content = response.json()["message"]["content"]
    try:
        result = json.loads(content)
        return result["comments"]
    except (json.JSONDecodeError, KeyError):
        raise RuntimeError(f"LLM returned an unexpected format: {content}")
    

if __name__ == "__main__":
    print(review_diff(get_diff("main")))
