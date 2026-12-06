import subprocess
from typing import Dict, List
from src.config import ActionConfig
from src.parser import ParsedCommand

class AiderRunner:
    def __init__(self, config: ActionConfig, env: Dict[str, str]):
        self.config = config
        self.env = env

    def execute(self, command: ParsedCommand, safe_files: List[str]) -> str:
        active_model = command.override_model or self.config.model

        cmd = [
            "aider",
            "--model", active_model,
            "--yes-always",
            "--no-check-update",
            "--no-pretty",
            "--map-tokens", str(self.config.max_tokens),
        ]

        if command.mode == "architect":
            cmd.append("--architect")
            if self.config.editor_model:
                cmd.extend(["--editor-model", self.config.editor_model])
        elif command.mode == "ask":
            cmd.extend(["--chat-mode", "ask"])

        if command.no_auto_commits:
            cmd.append("--no-auto-commits")

        if self.config.auto_test_cmd:
            cmd.extend(["--auto-test", "--test-cmd", self.config.auto_test_cmd])

        cmd.extend(["--message", command.prompt])

        if safe_files:
            cmd.extend(safe_files)

        result = subprocess.run(
            cmd,
            cwd=self.config.workspace,
            env=self.env,
            text=True,
            capture_output=True,
        )

        if result.returncode != 0:
            raise RuntimeError(f"Aider exited with code {result.returncode}:\n{result.stderr or result.stdout}")

        return result.stdout.strip()
