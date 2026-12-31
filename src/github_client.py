import os

import requests


def post_comment(pr_nums,body):
    
    # หยิบความลับจาก environment ไม่เขียนในโค้ด
    token = os.environ["GITHUB_TOKEN"]

    # f-string: เอาตัวแปรแทรกในข้อความ
    url = f"https://api.github.com/repos/Aingei/ai-code-review-bot/issues/{pr_nums}/comments" 

    # แนบบัตรไปกับ requests
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"body": body}
    
    response = requests.post(url, headers=headers,json=payload, timeout=10)
    
    # ดูรหัสตอบกลับ
    if response.status_code != 201:
        raise RuntimeError(f"Error: {response.status_code}")
    
    
if __name__ == "__main__":
    post_comment(14,"hello")
    