import os
import json
from dataclasses import dataclass, field
from typing import List, Dict, Any
import yaml

@dataclass
class ActionConfig:
    model: str
    editor_model: str
    api_key: str
    provider: str
    github_token: str
    allowed_associations: List[str]
    max_tokens: int
    auto_test_cmd: str
    branch_prefix: str
    repo: str
    event_path: str
    run_id: str
    workspace: str
    event_data: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def load(cls) -> "ActionConfig":
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        event_path = os.environ.get("GITHUB_EVENT_PATH", "")
        run_id = os.environ.get("GITHUB_RUN_ID", "")
        workspace = os.environ.get("GITHUB_WORKSPACE", "/github/workspace")

        if not event_path or not os.path.exists(event_path):
            raise RuntimeError("GITHUB_EVENT_PATH is missing or invalid.")

        with open(event_path, "r", encoding="utf-8") as f:
            event_data = json.load(f)

        repo_overrides = cls._load_repo_config(workspace)

        raw_assoc = os.environ.get("INPUT_ALLOWED_ASSOCIATIONS", "OWNER,MEMBER,COLLABORATOR")
        allowed_associations = [
            a.strip().upper() for a in raw_assoc.split(",") if a.strip()
        ]

        return cls(
            model=repo_overrides.get("model") or os.environ.get("INPUT_MODEL", "gemini/gemini-2.5-flash"),
            editor_model=repo_overrides.get("editor_model") or os.environ.get("INPUT_EDITOR_MODEL", ""),
            api_key=os.environ.get("INPUT_API_KEY", ""),
            provider=repo_overrides.get("provider") or os.environ.get("INPUT_PROVIDER", "gemini"),
            github_token=os.environ.get("INPUT_GITHUB_TOKEN", ""),
            allowed_associations=repo_overrides.get("allowed_associations") or allowed_associations,
            max_tokens=int(repo_overrides.get("max_tokens") or os.environ.get("INPUT_MAX_TOKENS", "2048")),
            auto_test_cmd=repo_overrides.get("auto_test_cmd") or os.environ.get("INPUT_AUTO_TEST_CMD", ""),
            branch_prefix=repo_overrides.get("branch_prefix") or os.environ.get("INPUT_BRANCH_PREFIX", "aider/issue"),
            repo=repo,
            event_path=event_path,
            run_id=run_id,
            workspace=workspace,
            event_data=event_data,
        )

    @staticmethod
    def _load_repo_config(workspace: str) -> Dict[str, Any]:
        config_file = os.path.join(workspace, ".aider-bot.yml")
        if os.path.isfile(config_file):
            try:
                with open(config_file, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f)
                    return data if isinstance(data, dict) else {}
            except Exception:
                return {}
        return {}
