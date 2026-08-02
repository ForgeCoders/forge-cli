# Installation Guide

This guide walks through installing and running Forge CLI locally.

## Requirements

- Python 3.10 or later
- Git
- A terminal with network access to clone from GitHub

Check your Python version:

```bash
python3 --version
```

## Install from source

1. Clone the repository:

```bash
git clone https://github.com/ForgeCoders/forge-cli.git
cd forge-cli
```

2. (Optional) Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

3. Run the CLI entrypoint:

```bash
python3 src/main.py
```

You should see:

```text
Welcome to Forge CLI!
Build. Learn. Share.
```

## Usage examples

Show the welcome banner:

```bash
python3 src/main.py
```

From another directory (after cloning):

```bash
python3 /path/to/forge-cli/src/main.py
```

## Verify the install

```bash
python3 -c "import pathlib; p=pathlib.Path('src/main.py'); assert p.exists(); print('ok:', p.resolve())"
```

## Troubleshooting

| Problem | What to try |
| --- | --- |
| `python: command not found` | Use `python3` instead of `python`. |
| Wrong Python version | Install Python 3.10+ and confirm with `python3 --version`. |
| Clone fails | Check GitHub access and that the repo URL is correct. |
| Script prints nothing unexpected | Confirm you are in the repo root or pass an absolute path to `src/main.py`. |

## Next steps

- Read [CONTRIBUTING.md](../CONTRIBUTING.md) to add commands or improve docs.
- See the project roadmap in [README.md](../README.md).
