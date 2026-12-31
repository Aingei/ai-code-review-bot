import os

from diff_reader import get_diff
from formatter import format_comments
from github_client import post_comment
from reviewer import review_diff


def run(branch_name, pr_nums):

    diff = get_diff(branch_name)
    comments = review_diff(diff)
    body = format_comments(comments)
    post_comment(pr_nums,body)
    
if __name__ == "__main__":
    pr_nums = os.environ["PR_NUMBER"]
    run("origin/main", pr_nums)