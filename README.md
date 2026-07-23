# superv-python

## Codespace / Devcontainer setup

This repository includes a minimal devcontainer and helper files to get a Python development environment quickly.

- Devcontainer: [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json)
- VS Code settings: [.vscode/settings.json](.vscode/settings.json)
- Python venv: created at `.venv` inside the workspace
- Requirements file: [requirements.txt](requirements.txt)
- Helper Makefile: [Makefile](Makefile)

Quick start (in Codespaces or after reopening in container):

```bash
# create the venv and install deps
make install

# run tests
make test
```

If you're opening locally instead of Codespaces, run:

```bash
python -m venv .venv
. .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

