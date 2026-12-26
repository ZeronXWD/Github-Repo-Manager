import requests
def repo_display(TOKEN):
    display_repo = "https://api.github.com/user/repos"
    headers = {
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json"
            }
    page = 1
    try:
        while True:
            params = {
                "per_page": 100,
                "sort": "created",
                "direction": "desc",
                "page": page
            }
            r3 = requests.get(
                display_repo,
                headers=headers,
                params=params,
                timeout=20
            )
            r3.raise_for_status()
            repos = r3.json()
            if not repos:
                break
            for repo in repos:
                print("\n--------------------------")
                print(f"Name: {repo['name']}")
                print(f"URL: {repo['html_url']}")
                print(f"Private: {repo['private']}")
                print("--------------------------")                 
            page += 1
    except requests.exceptions.RequestException as r:
        print(f"\nrequests_error: {r}\n")
        return
