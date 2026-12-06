import os
import re
from typing import List, Dict

class SecurityError(Exception):
    pass

class SecurityGuard:
    BLOCKED_FILES = {
        ".env", ".env.local", ".env.production",
        "id_rsa", "id_ed25519", ".git/config"
    }

    @staticmethod
    def verify_author(association: str, allowed_list: List[str]) -> bool:
        if not association:
            return False
        return association.strip().upper() in [role.upper() for role in allowed_list]

    @staticmethod
    def verify_not_fork(pr_data: Dict) -> None:
        if pr_data.get("isCrossRepository", False):
            raise SecurityError(
                "Execution blocked: Aider cannot run on Pull Requests originating from external forks to protect repository secrets."
            )

    @classmethod
    def sanitize_file_paths(cls, raw_paths: List[str], workspace: str) -> List[str]:
        safe_paths = []
        abs_workspace = os.path.abspath(workspace)

        for raw in raw_paths:
            cleaned = raw.strip()
            if not cleaned:
                continue

            if os.path.isabs(cleaned):
                raise SecurityError(f"Absolute paths are prohibited: {cleaned}")

            normalized = os.path.normpath(cleaned)
            if normalized.startswith("..") or normalized == ".":
                raise SecurityError(f"Path traversal attempt detected: {cleaned}")

            target_abs = os.path.abspath(os.path.join(abs_workspace, normalized))
            if not target_abs.startswith(abs_workspace + os.sep):
                raise SecurityError(f"Path escapes repository boundary: {cleaned}")

            basename = os.path.basename(normalized).lower()
            if basename in cls.BLOCKED_FILES or normalized.startswith(".github/workflows"):
                raise SecurityError(f"Access to protected sensitive file denied: {cleaned}")

            safe_paths.append(normalized)

        return safe_paths

    @staticmethod
    def build_safe_env(base_env: Dict[str, str], provider: str, api_key: str, github_token: str) -> Dict[str, str]:
        if not api_key:
            raise SecurityError("Missing API key for AI provider.")

        env = base_env.copy()
        env["GITHUB_TOKEN"] = github_token

        provider_map = {
            "gemini": "GEMINI_API_KEY",
            "anthropic": "ANTHROPIC_API_KEY",
            "openai": "OPENAI_API_KEY",
            "deepseek": "DEEPSEEK_API_KEY",
            "openrouter": "OPENROUTER_API_KEY",
            "groq": "GROQ_API_KEY",
            "mistral": "MISTRAL_API_KEY",
            "cohere": "COHERE_API_KEY",
        }
        env_var_name = provider_map.get(provider.lower(), f"{provider.upper()}_API_KEY")
        env[env_var_name] = api_key
        return env

    @staticmethod
    def redact_secrets(text: str, secrets: List[str]) -> str:
        sanitized = text
        for secret in secrets:
            if secret and len(secret) > 4:
                sanitized = sanitized.replace(secret, "[REDACTED]")
        sanitized = re.sub(r'(sk-[a-zA-Z0-9]{10,}|AIza[a-zA-Z0-9_\-]{20,}|ghp_[a-zA-Z0-9]{20,})', '[REDACTED]', sanitized)
        return sanitized
