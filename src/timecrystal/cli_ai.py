#!/usr/bin/env python3
"""
Time Crystal Communicator - AI Version CLI
Entry point for the 'timecrystal-ai' command
"""

import random
import time
from colorama import Fore, Style

from timecrystal.effects import display_banner, show_help, spinner, crystal_pulse, slow_print
from timecrystal.responses import get_fallback_response

# Try to import AI module
try:
    from .ai import ClaudeCommunicator
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print(f"{Fore.YELLOW}⚠ AI module not available. Install with: uv pip install -e .[ai]{Style.RESET_ALL}")


def main():
    """Main program loop for AI version"""
    # Try to initialize Claude communicator
    claude_comm = None
    claude_mode = False
    
    if AI_AVAILABLE:
        try:
            claude_comm = ClaudeCommunicator()
            claude_mode = True
            print(f"{Fore.GREEN}✓ AI consciousness link established{Style.RESET_ALL}")
        except ValueError as e:
            print(f"{Fore.YELLOW}⚠ AI mode unavailable: {e}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  Set ANTHROPIC_API_KEY environment variable{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  Using standard temporal responses{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.YELLOW}⚠ Could not connect to AI: {e}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}  Using standard temporal responses{Style.RESET_ALL}")
    
    display_banner(claude_mode)
    
    message_count = 0
    
    while True:
        try:
            # Get user input
            user_input = input(f"\n{Fore.MAGENTA}timemachine>{Style.RESET_ALL} ").strip()
            
            if not user_input:
                continue
            
            # Parse command
            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()
            
            if command == "exit" or command == "quit":
                slow_print("\n⚡ Powering down temporal matrix...", Fore.RED, 0.02)
                spinner(1, "Disconnecting")
                print(f"\n{Fore.CYAN}✦ Crystal dormant. Until next time... ✦{Style.RESET_ALL}\n")
                break
            
            elif command == "help":
                show_help()
            
            elif command == "send":
                if len(parts) < 2:
                    print(f"{Fore.RED}⚠ Error: No message provided. Usage: send <message>{Style.RESET_ALL}")
                    continue
                
                message = parts[1]
                message_count += 1
                
                print(f"\n{Fore.YELLOW}⚡ Initiating temporal transmission...{Style.RESET_ALL}")
                spinner(1.5, "Encoding quantum signature")
                
                # Calculate random time offset
                time_offset = random.uniform(-100, 100)
                direction = "future" if time_offset > 0 else "past"
                
                print(f"{Fore.GREEN}✓ Message sent to {abs(time_offset):.1f} days in the {direction}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}📡 Message #{message_count}: \"{message}\"{Style.RESET_ALL}")
                
                # Wait for response
                wait_time = random.randint(2, 4)
                if claude_mode:
                    spinner(wait_time, "Consulting AI consciousness")
                else:
                    spinner(wait_time, "Awaiting temporal response")
                
                # Get response from Claude or fallback
                if claude_mode and claude_comm:
                    response = claude_comm.get_time_response(message)
                else:
                    response = get_fallback_response(message)
                
                print(f"\n{Fore.MAGENTA}🔮 {response}{Style.RESET_ALL}")
                crystal_pulse()
            
            elif command == "status":
                print(f"\n{Fore.CYAN}━━━ CRYSTAL STATUS ━━━{Style.RESET_ALL}")
                spinner(1, "Analyzing temporal field")
                
                energy = random.randint(65, 99)
                stability = random.choice(["Stable", "Fluctuating", "Resonant"])
                
                print(f"{Fore.GREEN}⚡ Energy Level: {energy}%{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}⚛ Quantum State: {stability}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}📨 Messages Sent: {message_count}{Style.RESET_ALL}")
                print(f"{Fore.MAGENTA}🌀 Temporal Variance: {random.uniform(0, 2):.3f} δt{Style.RESET_ALL}")
                
                if claude_mode:
                    print(f"{Fore.GREEN}🤖 AI Mode: ACTIVE{Style.RESET_ALL}")
                else:
                    print(f"{Fore.YELLOW}🤖 AI Mode: OFFLINE{Style.RESET_ALL}")
            
            elif command == "scan":
                print(f"\n{Fore.YELLOW}🔍 Scanning for temporal anomalies...{Style.RESET_ALL}")
                spinner(2, "Scanning timeline")
                
                anomalies = random.randint(0, 5)
                if anomalies == 0:
                    print(f"{Fore.GREEN}✓ No anomalies detected. Timeline stable.{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}⚠ Warning: {anomalies} temporal anomaly(ies) detected!{Style.RESET_ALL}")
                    for i in range(anomalies):
                        year = random.randint(1900, 2100)
                        print(f"{Fore.YELLOW}  • Ripple detected near year {year}{Style.RESET_ALL}")
            
            else:
                print(f"{Fore.RED}⚠ Unknown command: '{command}'. Type 'help' for available commands.{Style.RESET_ALL}")
        
        except KeyboardInterrupt:
            print(f"\n\n{Fore.RED}⚡ Emergency shutdown initiated!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}✦ Crystal dormant. ✦{Style.RESET_ALL}\n")
            break
        except Exception as e:
            print(f"{Fore.RED}⚠ Temporal error: {e}{Style.RESET_ALL}")


if __name__ == "__main__":
    main()
