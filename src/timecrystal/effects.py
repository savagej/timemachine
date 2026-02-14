"""Visual effects for the Time Crystal interface"""

import time
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)


def slow_print(text, color=Fore.CYAN, delay=0.03):
    """Print text character by character for dramatic effect"""
    for char in text:
        print(color + char, end='', flush=True)
        time.sleep(delay)
    print(Style.RESET_ALL)


def spinner(duration=2, message="Processing"):
    """Show a spinning animation"""
    chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        print(f'\r{Fore.MAGENTA}{chars[i % len(chars)]} {message}...', end='', flush=True)
        time.sleep(0.1)
        i += 1
    print(f'\r{" " * 50}\r', end='', flush=True)  # Clear the line


def crystal_pulse():
    """Animate the crystal pulsing"""
    frames = [
        "    ✦    ",
        "   ✦✦✦   ",
        "  ✦✦✦✦✦  ",
        " ✦✦✦✦✦✦✦ ",
        "✦✦✦✦✦✦✦✦✦",
        " ✦✦✦✦✦✦✦ ",
        "  ✦✦✦✦✦  ",
        "   ✦✦✦   ",
    ]
    for _ in range(2):
        for frame in frames:
            print(f'\r{Fore.CYAN}{frame}', end='', flush=True)
            time.sleep(0.1)
    print(f'\r{" " * 20}\r', end='', flush=True)


def display_banner(claude_mode=False):
    """Show the startup banner"""
    mode_text = "⚡ AI-POWERED ⚡" if claude_mode else "Bridging Past and Future"
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════╗
║                                          ║
║     ✦  TIME CRYSTAL COMMUNICATOR  ✦      ║
║                                          ║
║        {mode_text:^30}        ║
║                                          ║
╚══════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)
    crystal_pulse()
    
    if claude_mode:
        slow_print("\n[The crystal pulses with AI consciousness...]\n", Fore.GREEN, 0.02)
    else:
        slow_print("\n[The crystal hums with temporal energy...]\n", Fore.GREEN, 0.02)


def show_help():
    """Display available commands"""
    help_text = f"""
{Fore.YELLOW}Available Commands:{Style.RESET_ALL}
  {Fore.GREEN}send <message>{Style.RESET_ALL}  - Send a message through time
  {Fore.GREEN}status{Style.RESET_ALL}          - Check crystal status
  {Fore.GREEN}scan{Style.RESET_ALL}            - Scan for temporal anomalies
  {Fore.GREEN}help{Style.RESET_ALL}            - Show this help
  {Fore.GREEN}exit{Style.RESET_ALL}            - Power down the crystal
"""
    print(help_text)
