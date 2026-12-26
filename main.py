import time
from Operations.create import repo_create
from Operations.display import repo_display
from Operations.delete import repo_delete
from config import TOKEN
user_choise = """
        create: To create new repo
        delete: To delete specific repo
        display: To show all your repos
        """
try:
    while True:
        user_selection = input(user_choise + ": ")
        if user_selection == "create":
            repo_create(TOKEN)
        elif user_selection == "delete":
            repo_delete(TOKEN)
        elif user_selection == "display":
            repo_display(TOKEN)
        else:
            print("please: choose only from the list below")
            time.sleep(1.5)
except KeyboardInterrupt:
    print("\nOperation Cancelled by the user\n")

