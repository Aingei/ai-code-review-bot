import json
from unittest.mock import patch

import pytest
import requests

from reviewer import MAX_DIFF_CHARS, review_diff


@patch("reviewer.requests.post")
def test_review_diff_success(mock_post):
    fake_comments = [
        {"severity": "low", "file": "app.py", "comment": "test"}
    ]

    mock_post.return_value.json.return_value = {
        "message": {
            "content": json.dumps({"comments": fake_comments})
        }
    }

    result = review_diff("some diff")

    assert result == fake_comments

    mock_post.assert_called_once()
    
@patch("reviewer.requests.post")
def test_review_diff_connection_error(mock_post):

    mock_post.side_effect = requests.exceptions.ConnectionError

    with pytest.raises(RuntimeError):
        review_diff("some diff")
        
@patch("reviewer.requests.post")
def test_review_diff_timeout(mock_post):

    mock_post.side_effect = requests.exceptions.Timeout

    with pytest.raises(RuntimeError):
        review_diff("some diff")

@patch("reviewer.requests.post")
def test_review_diff_invalid_json(mock_post):
    mock_post.return_value.json.return_value = {
        "message": {
            "content": "not valid json"
        }
    }
    
    with pytest.raises(RuntimeError):
        review_diff("some diff")

@patch("reviewer.requests.post")
def test_review_diff_diff_too_large(mock_post):

    long_diff = "a"*(MAX_DIFF_CHARS + 1)

    with pytest.raises(RuntimeError):
        review_diff(long_diff)

    mock_post.assert_not_called()