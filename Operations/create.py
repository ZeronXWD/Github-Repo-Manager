import time
import requests
def repo_create(TOKEN):
    headers = {
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json"
            }
    create_repo = "https://api.github.com/user/repos"
    try:
        while True:
            repo_name = input(" Enter Unique Repository name: ")
            if not repo_name:
                continue
            break
        while True:
            print("Do you want to create private or public Repository? ")
            q1 = input(": ").strip().lower()
            if q1 not in ("private", "public"):
                print("Type Only private or public")
                time.sleep(1.5)
                continue
            break
        params = {
                    "name": repo_name,
                    "private": q1 == "private"
                }
        request1 = requests.post(
                    create_repo,
                    json=params,
                    headers=headers,
                    timeout=20
                )
        request1.raise_for_status()
        print(f"{repo_name} created successfully")
        return

    except requests.exceptions.RequestException as r:
        print(f"\nrequests_error: {r}\n")
        return
