# 🎯 Time Crystal - Quick Reference

## One-Line Installation

```bash
# Install uv, then install timecrystal
curl -LsSf https://astral.sh/uv/install.sh | sh && cd timecrystal_package && uv pip install -e . && timecrystal
```

## Command Cheat Sheet

| What You Type | What Happens |
|---------------|--------------|
| `timecrystal` | Start basic version |
| `timecrystal-ai` | Start AI version |
| (inside) `send hello` | Send a message |
| (inside) `status` | Check crystal status |
| (inside) `scan` | Find anomalies |
| (inside) `exit` | Quit |

## Installation Options

```bash
# Basic version only
uv pip install -e .

# With AI support
uv pip install -e .[ai]
export ANTHROPIC_API_KEY='sk-ant-...'

# Or use the script
./install.sh
```

## For Your Son

The simplest usage:
```bash
timecrystal
> send I hope this works!
> status
> exit
```

Clean and simple! No need to type `python3` or navigate directories.

## Common Tasks

### Set API Key (Permanent)
```bash
echo 'export ANTHROPIC_API_KEY="sk-ant-your-key"' >> ~/.bashrc
source ~/.bashrc
```

### Update After Code Changes
```bash
# Nothing needed! Editable install (-e) updates automatically
```

### Uninstall
```bash
uv pip uninstall timecrystal
```

### Reinstall
```bash
cd timecrystal_package
uv pip install -e .
```

## File Locations to Edit

| What to Change | File |
|----------------|------|
| AI personality | `src/timecrystal/ai.py` |
| Colors/effects | `src/timecrystal/effects.py` |
| Add commands | `src/timecrystal/cli.py` or `cli_ai.py` |
| Random responses | `src/timecrystal/responses.py` |

## Advantages Over Old Setup

**Before:**
```bash
cd ~/time_crystal_project
python3 time_crystal.py
# or
python3 time_crystal_ai.py
```

**Now:**
```bash
timecrystal
# or
timecrystal-ai
```

**Benefits:**
- ✅ Works from any directory
- ✅ Shorter command
- ✅ Cleaner for kids to type
- ✅ Proper Python package
- ✅ Isolated dependencies
- ✅ Faster installation
- ✅ Easy to customize (editable install)

## Why `uv` is Better

| Feature | pip | uv |
|---------|-----|-----|
| Speed | Slow (seconds) | Fast (milliseconds) |
| System Python | Can break it | Never touches it |
| Lock files | Manual | Automatic |
| Cross-platform | Sometimes issues | Always works |
| Installation | `pip install` | `uv pip install` |

## Troubleshooting One-Liners

```bash
# Command not found?
which timecrystal

# Check installation
uv pip list | grep timecrystal

# Reinstall
uv pip install -e . --force-reinstall

# Check API key
echo $ANTHROPIC_API_KEY
```

## Package Structure

```
timecrystal_package/
├── pyproject.toml          # Package config (dependencies, entry points)
├── src/timecrystal/        # Source code
│   ├── cli.py             # `timecrystal` command
│   ├── cli_ai.py          # `timecrystal-ai` command
│   ├── effects.py         # Visual effects
│   ├── responses.py       # Random responses
│   └── ai.py              # Claude integration
└── install.sh             # Quick setup script
```

## Entry Points Magic

This in `pyproject.toml`:
```toml
[project.scripts]
timecrystal = "timecrystal.cli:main"
timecrystal-ai = "timecrystal.cli_ai:main"
```

Creates commands that run:
- `timecrystal` → runs `main()` in `src/timecrystal/cli.py`
- `timecrystal-ai` → runs `main()` in `src/timecrystal/cli_ai.py`

## Development Workflow

```bash
# 1. Edit code in src/timecrystal/
nano src/timecrystal/effects.py

# 2. Test immediately (no reinstall!)
timecrystal

# 3. Share with friends
cd .. && tar -czf timecrystal.tar.gz timecrystal_package/
```

That's it! The `-e` (editable) install means changes are live instantly.

---

**Keep this handy for quick lookups! 📌**
