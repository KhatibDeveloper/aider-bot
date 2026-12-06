import json
import subprocess
import time
from typing import Dict, Tuple

class GitOperations:
    def __init__(self, workspace: str, env: Dict[str, str]):
        self.workspace = workspace
        self.env = env

    def _run(self, args: list, check: bool = True) -> str:
        res = subprocess.run(
            ["git"] + args,
            cwd=self.workspace,
            env=self.env,
            text=True,
            capture_output=True,
        )
        if check and res.returncode != 0:
            raise RuntimeError(f"Git error ({' '.join(args)}): {res.stderr.strip()}")
        return res.stdout.strip()

    def configure_identity(self) -> None:
        self._run(["config", "--global", "--add", "safe.directory", self.workspace])
        self._run(["config", "--global", "user.name", "Aider Bot"])
        self._run(["config", "--global", "user.email", "aider-bot@https://github.com"])

    def get_pr_metadata(self, pr_number: int) -> Dict:
        res = subprocess.run(
            ["gh", "pr", "view", str(pr_number), "--json", "headRefName,isCrossRepository,url"],
            cwd=self.workspace,
            env=self.env,
            text=True,
            capture_output=True,
        )
        if res.returncode != 0:
            raise RuntimeError(f"Failed to fetch PR metadata: {res.stderr.strip()}")
        return json.loads(res.stdout)

    def checkout_target_branch(self, is_pr: bool, issue_number: int, prefix: str, pr_branch: str = "") -> str:
        if is_pr and pr_branch:
            self._run(["fetch", "origin", pr_branch])
            self._run(["checkout", pr_branch])
            return pr_branch

        branch_name = f"{prefix}-{issue_number}-{int(time.time())}"
        self._run(["checkout", "-b", branch_name])
        return branch_name

    def has_changes(self, base_branch: str) -> bool:
        status = self._run(["status", "--porcelain"], check=False)
        commits = self._run(["rev-list", "--count", f"HEAD ^origin/{base_branch}"], check=False)
        commit_count = int(commits) if commits.isdigit() else 0
        return bool(status) or commit_count > 0

    def get_diff_stats(self, base_branch: str) -> Tuple[str, int]:
        stat_text = self._run(["diff", "--stat", f"origin/{base_branch}...HEAD"], check=False)
        files_out = self._run(["diff", "--name-only", f"origin/{base_branch}...HEAD"], check=False)
        files_count = len([line for line in files_out.splitlines() if line.strip()])
        return stat_text or "Changes committed.", files_count

    def commit_and_push(self, branch_name: str, commit_msg: str = "") -> None:
        status = self._run(["status", "--porcelain"], check=False)
        if status and commit_msg:
            self._run(["add", "-A"])
            self._run(["commit", "-m", commit_msg])
        self._run(["push", "-u", "origin", branch_name])
