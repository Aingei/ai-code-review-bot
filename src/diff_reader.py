import subprocess


def get_diff(base) -> str:
    """Return the output of `git diff` as a string."""
    command = ["git", "diff" , f"{base}...HEAD"]
    result = subprocess.run(command, check=False, capture_output=True, text=True , encoding="utf-8")
    if result.returncode != 0:
        raise RuntimeError(f"git diff failed: {result.stderr}")
    return result.stdout

    
if __name__ == "__main__":
    print(get_diff("main"))