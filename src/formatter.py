def format_comments(comments):
    if comments == []:
        return "No issues found"
    result = []
    for item in comments:
        result.append(f"- [{item['severity']}]: {item['file']} {item['comment']}") 
    return "\n".join(result)

if __name__ == "__main__":
    sample = [
        {"severity": "high", "file": "app.py", "comment": "Token is hard-coded"},
        {"severity": "low", "file": "main.py", "comment": "Unclear name"},
    ]
    print(format_comments(sample))
    print(format_comments([]))