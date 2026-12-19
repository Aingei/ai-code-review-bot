import subprocess


def get_diff() -> str:
    """Return the output of `git diff` as a string."""
    command = ["git", "diff"]
    result = subprocess.run(command, check=False, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"git diff failed: {result.stderr}")
    return result.stdout

    
if __name__ == "__main__":
    print(get_diff())