import subprocess


def get_diff() -> str:
    """Return the output of `git diff` as a string."""
    # TODO
    command = ["git", "diff"]
    # capture_output=True
    # text=True
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout
    
    
if __name__ == "__main__":
    print(get_diff())