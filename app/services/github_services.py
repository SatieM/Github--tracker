import requests
from app.config import Config

BASE_URL = "https://api.github.com"

def get_repo_details(owner, repo):
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "Authorization": f"Bearer {Config.GITHUB_TOKEN}"
    }
    url = f"{BASE_URL}/repos/{owner}/{repo}"
    response = requests.get(url, headers=headers)
    print(response.status_code)
    print(response.text)

    return response.json() if response.status_code == 200 else None

#getting contributors endpoint

def get_contributors(owner, repo):
    url = f"{BASE_URL}/repos/{owner}/{repo}/contributors"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {Config.GITHUB_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()

    print("Error:", response.status_code, response.text)
    return None


def get_languages(owner, repo):
    url = f"{BASE_URL}/repos/{owner}/{repo}/languages"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {Config.GITHUB_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()

    print("Error:", response.status_code, response.text)
    return None


#get comits function
def get_commits(owner, repo):
    url = f"{BASE_URL}/repos/{owner}/{repo}/commits"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {Config.GITHUB_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()

    print("Error:", response.status_code, response.text)
    return None

#get events functio
def get_repo_activity(owner, repo):
    url = f"{BASE_URL}/repos/{owner}/{repo}/events"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {Config.GITHUB_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()

    print("Error:", response.status_code, response.text)
    return None