import requests
from typing import Optional, List

class GitHubClient:
    def __init__(self, repo: str, token: str):
        self.repo = repo
        self.base_url = f"https://github.com{repo}"
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }

    def post_comment(self, issue_number: int, body: str) -> None:
        url = f"{self.base_url}/issues/{issue_number}/comments"
        requests.post(url, headers=self.headers, json={"body": body}, timeout=15)

    def add_reaction(self, comment_id: Optional[int], reaction: str) -> None:
        if not comment_id:
            return
        url = f"{self.base_url}/issues/comments/{comment_id}/reactions"
        requests.post(url, headers=self.headers, json={"content": reaction}, timeout=10)

    def add_labels(self, issue_number: int, labels: List[str]) -> None:
        url = f"{self.base_url}/issues/{issue_number}/labels"
        requests.post(url, headers=self.headers, json={"labels": labels}, timeout=10)

    def create_pull_request(self, title: str, body: str, head: str, base: str) -> str:
        url = f"{self.base_url}/pulls"
        payload = {
            "title": title,
            "body": body,
            "head": head,
            "base": base,
        }
        resp = requests.post(url, headers=self.headers, json=payload, timeout=20)
        resp.raise_for_status()
        return resp.json().get("html_url", "")
