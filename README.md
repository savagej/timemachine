# 🔮 Time Crystal Communicator

A mysterious CLI that lets you send messages through time!

## ⚡ Quick Start with `uv`

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone or extract this project
cd timecrystal_package

# Install and run (basic version)
uv pip install -e .
timecrystal

# Or install with AI support
uv pip install -e .[ai]
export ANTHROPIC_API_KEY='sk-ant-your-key-here'
timecrystal-ai
```

That's it! ✨

## 🎮 Available Commands

Once installed, you have two commands:

### `timecrystal` - Basic Version
```bash
timecrystal
```
Uses random mystical responses. No API key needed.

### `timecrystal-ai` - AI-Powered Version
```bash
export ANTHROPIC_API_KEY='sk-ant-...'
timecrystal-ai
```
Uses Claude AI for intelligent, mystical responses.

## 📝 Interactive Commands

Inside the crystal interface:
- `send <message>` - Send a message through time
- `status` - Check crystal status
- `scan` - Scan for temporal anomalies
- `help` - Show available commands
- `exit` - Power down the crystal

## 🚀 Installation Details

### Using `uv` (Recommended)

**Basic version only:**
```bash
uv pip install -e .
```

**With AI support:**
```bash
uv pip install -e .[ai]
```

**Set API key permanently:**
```bash
echo 'export ANTHROPIC_API_KEY="sk-ant-your-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### Traditional Installation (if needed)

```bash
pip install -e .                 # Basic version
pip install -e .[ai]             # With AI support
```

## 🎯 Why `uv`?

- ⚡ **10-100x faster** than pip
- 🔒 **Isolated environments** - doesn't touch system Python
- 🎯 **Simple** - one command does everything
- 🌐 **Cross-platform** - works on Pi, Mac, Linux, Windows
- 📦 **Modern** - uses pyproject.toml standards

## 🛠️ Development

### Project Structure
```
timecrystal_package/
├── pyproject.toml              # Package configuration
├── src/timecrystal/
│   ├── __init__.py            # Package initialization
│   ├── cli.py                 # Basic version entry point
│   ├── cli_ai.py              # AI version entry point
│   ├── effects.py             # Visual effects (banner, spinner, etc.)
│   ├── responses.py           # Random response generator
│   └── ai.py                  # Claude AI integration
└── README.md                   # This file
```

### Modifying the Crystal

**Change AI personality:**
Edit `src/timecrystal/ai.py` - modify `system_prompt`

**Add new commands:**
Edit `src/timecrystal/cli.py` or `cli_ai.py` - add to the main loop

**Change visual effects:**
Edit `src/timecrystal/effects.py` - modify colors, animations, etc.

After changes:
```bash
# No reinstall needed - editable install updates automatically!
timecrystal
```

## 🎨 Customization Examples

### Change Colors
```python
# In effects.py
display_banner()  # Currently cyan
# Change Fore.CYAN to Fore.GREEN, Fore.MAGENTA, etc.
```

### Adjust Speed
```python
# In effects.py
slow_print(text, delay=0.03)  # Make smaller for faster
spinner(duration=1.5)         # Make smaller for faster
```

### Change AI Personality
```python
# In ai.py, modify system_prompt:
self.system_prompt = """You are a friendly wizard who teaches kids about time..."""
```

## 🔧 Troubleshooting

### `timecrystal: command not found`
```bash
# Make sure the package is installed
uv pip install -e .

# Check if it's in your PATH
which timecrystal

# Try running with full path
python -m timecrystal.cli
```

### `AI mode unavailable`
```bash
# Install AI dependencies
uv pip install -e .[ai]

# Set API key
export ANTHROPIC_API_KEY='sk-ant-...'

# Verify it's set
echo $ANTHROPIC_API_KEY
```

### Colors not showing
```bash
# Your terminal might not support ANSI colors
# Try a different terminal or SSH client
```

## 💰 Cost

**Basic version:** Free! No API needed.

**AI version:** ~$0.001 per message (less than a penny!)
- First $5 often free for new Anthropic accounts
- Perfect for family use

## 📚 Learn More

- `timecrystal` - Start the basic version
- `timecrystal-ai` - Start the AI version
- Type `help` inside for available commands

---

**Built with ❤️ for exploring time with kids**

Enjoy your temporal adventures! 🚀✨
