import time
import requests
def repo_delete(TOKEN):
    while True:
        repo_name = input("Enter the targeted repo name: ")
        if not repo_name:
            continue
        break
    headers = {
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json"
            }
    delete_repo = f"https://api.github.com/repos/ZeronXWD/{repo_name}"
    try:
        while True:
            delete_ensure = input(f"Are you sure that you want to delete {repo_name} ? (n/y): ").lower()
            if delete_ensure == "y":
                print("[+] Checking Repositories...")
                time.sleep(1)
                break
            elif delete_ensure == "n":
                print("operation has been canceled")
                return
            else:
                print("Please type only y or n")
                time.sleep(1.5)
                continue
        r2 = requests.delete(
            delete_repo,
            headers=headers,
            timeout=20
        )
        if r2.status_code == 404:
            print("Repo not found or inaccessible")
            return
        r2.raise_for_status()
        print(f"[+] {repo_name} has been founded")
        time.sleep(1)
        print(f"{repo_name} has been deleted successfully")
        return
    except requests.exceptions.RequestException as r:
        print(f"\nrequests_error: {r}\n")
        return
