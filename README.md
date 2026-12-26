# GitHub Repo Manager

A simple Python command-line tool to create, delete and list your GitHub repositories using the GitHub REST API.

## Features

- **create**: create a new public or private repository
- **delete**: delete a repository, with a confirmation step
- **display**: list your repositories, newest first

## Requirements

- Python 3
- [requests](https://pypi.org/project/requests/)
- A GitHub Personal Access Token

## Installation

```bash
git clone https://github.com/ZeronXWD/Github-Repo-Manager.git
cd Github-Repo-Manager
pip install requests
```

## Configuration

1. Create a token on GitHub:
   - Classic token: `repo` and `delete_repo` scopes.
   - Fine-grained token: access to all repositories, with **Administration: Read and write**.
2. Save it in a file named `GITHUB_TOKEN.json`, outside the project folder:

```json
{
  "TOKEN": "your_token_here"
}
```

3. In `config.py`, set `MySecrets_Dir` to the folder that contains this file.

> Never commit your token.

## Usage

```bash
python main.py
```

Then type `create`, `delete` or `display`.

## Project Structure

```
.
├── main.py          # Menu and entry point
├── config.py        # Loads the token
└── Operations/
    ├── create.py
    ├── delete.py
    └── display.py
```

## Note

The `delete` command currently targets repositories owned by `ZeronXWD`. To use it with another account, change the username in `Operations/delete.py`.
