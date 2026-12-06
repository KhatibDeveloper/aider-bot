import re
import shlex
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class ParsedCommand:
    prompt: str
    files: List[str] = field(default_factory=list)
    mode: str = "code"
    override_model: Optional[str] = None
    no_auto_commits: bool = False

class CommandParser:
    TRIGGER_REGEX = re.compile(r'(?:^|\s)/aider(?:\s+(.*))?\$', re.DOTALL)

    @classmethod
    def extract(cls, body: str) -> Optional[ParsedCommand]:
        if not body or "/aider" not in body:
            return None

        match = cls.TRIGGER_REGEX.search(body)
        if not match or not match.group(1):
            return ParsedCommand(prompt="")

        raw_content = match.group(1).strip()
        lines = raw_content.splitlines()
        first_line = lines[0]
        remaining_lines = "\n".join(lines[1:]).strip()

        try:
            tokens = shlex.split(first_line)
        except ValueError:
            tokens = first_line.split()

        files: List[str] = []
        mode = "code"
        override_model: Optional[str] = None
        no_auto_commits = False
        prompt_parts: List[str] = []

        idx = 0
        while idx < len(tokens):
            token = tokens[idx]
            if token in ("--files", "-f") and idx + 1 < len(tokens):
                files.extend([item.strip() for item in tokens[idx + 1].split(",") if item.strip()])
                idx += 2
            elif token in ("--architect", "-a"):
                mode = "architect"
                idx += 1
            elif token == "--ask":
                mode = "ask"
                idx += 1
            elif token in ("--model", "-m") and idx + 1 < len(tokens):
                override_model = tokens[idx + 1].strip()
                idx += 2
            elif token == "--no-commit":
                no_auto_commits = True
                idx += 1
            else:
                prompt_parts.append(token)
                idx += 1

        prompt = " ".join(prompt_parts).strip()
        if remaining_lines:
            prompt = f"{prompt}\n\n{remaining_lines}".strip()

        return ParsedCommand(
            prompt=prompt,
            files=files,
            mode=mode,
            override_model=override_model,
            no_auto_commits=no_auto_commits,
        )
