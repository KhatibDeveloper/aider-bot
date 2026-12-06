<p align="center">
  <img src="assets/logo.jpg" alt="aider-bot logo" width="420">
</p>

<h3 align="center">Autonomous AI Coding Assistant for GitHub Issues & Pull Requests</h3>

<p align="center">
  <a href="https://github.com">
    <img src="https://github.com" alt="CI Build">
  </a>
  <a href="https://github.com">
    <img src="https://shields.io" alt="Release">
  </a>
  <a href="https://github.com">
    <img src="https://shields.io" alt="License">
  </a>
  <a href="https://github.com">
    <img src="https://shields.io" alt="Wiki">
  </a>
</p>

<p align="center">
  <a href="#getting-started">Getting Started</a> •
  <a href="#features">Features</a> •
  <a href="#command-reference">Commands</a> •
  <a href="#security-architecture">Security</a> •
  <a href="https://github.com">Documentation Wiki</a>
</p>

---

**aider-bot** integrates [Aider](https://aider.chat) directly into your GitHub workflow. Mention `/aider` in any Issue or Pull Request comment to autonomously edit code, run tests, commit changes, and open Pull Requests—backed by strict security isolation.

<p align="center">
  <img src="assets/demo.gif" alt="aider-bot terminal installation demo" width="720">
</p>

---

## Features

- **[Issue-to-PR Automation](https://github.com):** Comment `/aider <task>` on an Issue to create a branch, apply edits, and open a Pull Request automatically.
- **[Interactive PR Reviews](https://github.com):** Comment `/aider <feedback>` inside an open PR to push follow-up commits directly to the branch.
- **[Multi-Mode Reasoning](https://github.com):** Supports `--architect` dual-model planning, `--ask` read-only codebase Q&A, and `--files` context scoping.
- **[Zero-Dependency CLI Installer](https://github.com):** Install locally via a single curl or PowerShell command and initialize any repository with `aider-bot install`.
- **[Hardened Security Guard](https://github.com):** Built-in RBAC, fork isolation, path traversal protection, and secret redaction.

---

## Getting Started

### 1. Install the Local CLI Companion

**Windows (PowerShell):**
```powershell
irm https://githubusercontent.com | iex
```

**Linux / macOS / Git Bash:**
```bash
curl -fsSL https://githubusercontent.com | bash
```

### 2. Initialize Your Repository

Navigate to your local Git repository and run:
```bash
aider-bot install --provider gemini
```

Verify your setup:
```bash
aider-bot doctor
```

### 3. Configure GitHub Secrets & Permissions

1. Add your AI provider key (e.g., `GEMINI_API_KEY`) under **Settings > Secrets and variables > Actions**.
2. Under **Settings > Actions > General > Workflow permissions**, enable **Read and write permissions** and **Allow GitHub Actions to create and approve pull requests**.
3. Commit and push `.github/workflows/aider.yml` and `.aider-bot.yml`.

Full step-by-step instructions are available in the **[Installation Wiki](https://github.com)**.

---

## Command Reference

| Command | Description | Wiki Link |
| :--- | :--- | :--- |
| `/aider <instructions>` | Modify code, commit changes, and open a PR | [Standard Mode](https://github.com) |
| `/aider --files a.py,b.py <task>` | Restrict AI context strictly to specified files | [File Scoping](https://github.com) |
| `/aider --architect <task>` | Enable architect/editor reasoning for complex refactors | [Architect Mode](https://github.com) |
| `/aider --ask <question>` | Ask questions about the repo without modifying files | [Ask Mode](https://github.com) |
| `/aider --model <name> <task>` | Override the default AI model for a single run | [Model Override](https://github.com) |

---

## Security Architecture

- **Zero Shell Interpolation:** Executes all subprocesses using strict Python argument lists.
- **Fork PR Isolation:** Blocks execution on cross-repository forked Pull Requests to prevent secret exfiltration.
- **Path Traversal Guard:** Sanitizes file paths and blocks access to `.env`, SSH keys, and `.github/workflows`.
- **Automatic Secret Redaction:** Masks API keys and GitHub tokens from logs and comments before posting.

Read the complete security audit in the **[Security Model Wiki](https://github.com)**.

---

## License

Licensed under the [Apache License 2.0](LICENSE).
