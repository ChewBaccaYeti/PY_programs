# PY_programs

Repository for small Python programs.

## Environment

Use Python 3.10 or newer. Create a virtual environment once from the repository root:

```bash
python3 -m venv .venv
```

Activate it in macOS/Linux:

```bash
source .venv/bin/activate
```

Activate it in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Check that the environment's Python is active:

```bash
python --version
```

Install the programs and development tools from the project metadata:

```bash
python -m pip install -e ".[dev]"
```

`pyproject.toml` is the source of truth for dependencies. `requirements.txt` keeps the same install command available to tools that expect a requirements file.
The `.venv` directory is local and ignored by Git.
