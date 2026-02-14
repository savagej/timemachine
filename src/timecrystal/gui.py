#!/usr/bin/env python3
"""
GUI module for Time Crystal Communicator

This module provides a graphical interface using tkinter that integrates
with all the existing timecrystal modules:
- ai.py: ClaudeCommunicator for AI responses
- responses.py: get_fallback_response for non-AI mode
- effects.py: Visual concepts adapted for GUI
"""

import tkinter as tk
from tkinter import scrolledtext
import random
import time
from threading import Thread

# Import sibling modules
from timecrystal.responses import get_fallback_response

# AI module is optional
try:
    from timecrystal.ai import ClaudeCommunicator

    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False


class TimeCrystalGUI:
    """
    GUI interface for the Time Crystal

    Reuses existing package components:
    - ClaudeCommunicator from ai.py for AI responses
    - get_fallback_response from responses.py for non-AI mode
    - Color scheme and messaging style from effects.py
    """

    def __init__(self, root):
        self.root = root
        self.root.title("🔮 Time Crystal Communicator")
        self.root.geometry("800x600")
        self.root.configure(bg='#1a1a2e')

        # Initialize AI using the existing ClaudeCommunicator class
        self.claude_comm = None
        self.ai_mode = False

        if AI_AVAILABLE:
            try:
                # Use the existing ClaudeCommunicator from ai.py
                self.claude_comm = ClaudeCommunicator()
                self.ai_mode = True
            except ValueError:
                # API key not set - that's ok, we'll use fallback
                print("API key not set")
                pass
            except Exception as e:
                print(f"⚠ Could not initialize AI: {e}")

        self.message_count = 0
        self.crystal_state = "ready"

        self.setup_ui()
        self.animate_crystal()

    def setup_ui(self):
        """Create the user interface"""
        # Title section
        title_frame = tk.Frame(self.root, bg='#1a1a2e')
        title_frame.pack(pady=20)

        title = tk.Label(
            title_frame,
            text="✦ TIME CRYSTAL COMMUNICATOR ✦",
            font=('Arial', 24, 'bold'),
            fg='#00d9ff',  # Matching Fore.CYAN from effects.py
            bg='#1a1a2e'
        )
        title.pack()

        subtitle = tk.Label(
            title_frame,
            text="⚡ AI-POWERED ⚡" if self.ai_mode else "Bridging Past and Future",
            font=('Arial', 12),
            fg='#ffd700',  # Matching Fore.YELLOW from effects.py
            bg='#1a1a2e'
        )
        subtitle.pack()

        # Crystal animation area
        self.crystal_canvas = tk.Canvas(
            self.root,
            width=200,
            height=150,
            bg='#1a1a2e',
            highlightthickness=0
        )
        self.crystal_canvas.pack(pady=10)

        # Create crystal shape (visual version of effects.crystal_pulse)
        self.crystal_parts = []
        self.create_crystal()

        # Status display
        self.status_label = tk.Label(
            self.root,
            text="Crystal Status: Ready",
            font=('Arial', 10),
            fg='#00ff00',  # Matching Fore.GREEN from effects.py
            bg='#1a1a2e'
        )
        self.status_label.pack()

        # Message display area
        display_frame = tk.Frame(self.root, bg='#1a1a2e')
        display_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        tk.Label(
            display_frame,
            text="📡 Crystal Messages:",
            font=('Arial', 12, 'bold'),
            fg='#00d9ff',
            bg='#1a1a2e'
        ).pack(anchor='w')

        self.message_display = scrolledtext.ScrolledText(
            display_frame,
            font=('Courier', 10),
            bg='#0f3460',
            fg='#00ff00',
            height=10,
            wrap=tk.WORD,
            state='disabled'
        )
        self.message_display.pack(fill=tk.BOTH, expand=True)

        # Input area
        input_frame = tk.Frame(self.root, bg='#1a1a2e')
        input_frame.pack(pady=10, padx=20, fill=tk.X)

        tk.Label(
            input_frame,
            text="Your Message:",
            font=('Arial', 11),
            fg='#00d9ff',
            bg='#1a1a2e'
        ).pack(side=tk.LEFT, padx=5)

        self.message_entry = tk.Entry(
            input_frame,
            font=('Arial', 12),
            bg='#0f3460',
            fg='#ffffff',
            insertbackground='white'
        )
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.message_entry.bind('<Return>', lambda e: self.send_message())

        # Buttons
        button_frame = tk.Frame(self.root, bg='#1a1a2e')
        button_frame.pack(pady=10)

        self.send_btn = tk.Button(
            button_frame,
            text="⚡ SEND MESSAGE ⚡",
            font=('Arial', 14, 'bold'),
            bg='#e94560',
            fg='white',
            activebackground='#ff6b6b',
            activeforeground='white',
            command=self.send_message,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        self.send_btn.pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="📊 Status",
            font=('Arial', 11),
            bg='#16213e',
            fg='#00d9ff',
            activebackground='#0f3460',
            command=self.show_status,
            padx=15,
            pady=8,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="🔍 Scan",
            font=('Arial', 11),
            bg='#16213e',
            fg='#ffd700',
            activebackground='#0f3460',
            command=self.scan_timeline,
            padx=15,
            pady=8,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)

        # Add initial welcome message
        self.add_message("🔮 Time Crystal initialized and ready...", "system")
        if self.ai_mode:
            self.add_message("✓ AI consciousness link established!", "success")
        else:
            self.add_message("⚠ Running in standard mode (set ANTHROPIC_API_KEY for AI)", "warning")

    def create_crystal(self):
        """
        Draw the crystal shape
        Visual representation of the crystal from effects.py
        """
        cx, cy = 100, 75  # center

        # Create diamond shape
        points = [
            cx, cy - 40,  # top
                cx + 30, cy,  # right
            cx, cy + 40,  # bottom
                cx - 30, cy,  # left
        ]

        self.crystal_shape = self.crystal_canvas.create_polygon(
            points,
            fill='#00d9ff',
            outline='#ffffff',
            width=2
        )

        # Create glow effect
        for i in range(3):
            size = 45 + i * 5
            glow = self.crystal_canvas.create_polygon(
                cx, cy - size,
                    cx + size * 0.75, cy,
                cx, cy + size,
                    cx - size * 0.75, cy,
                fill='',
                outline='#00d9ff',
                width=1
            )
            self.crystal_parts.append(glow)

        # Add sparkles (✦ from effects.py)
        for _ in range(5):
            x = cx + random.randint(-60, 60)
            y = cy + random.randint(-60, 60)
            sparkle = self.crystal_canvas.create_text(
                x, y,
                text='✦',
                fill='#ffffff',
                font=('Arial', random.randint(10, 16))
            )
            self.crystal_parts.append(sparkle)

    def animate_crystal(self):
        """
        Animate the crystal pulsing
        GUI version of effects.crystal_pulse()
        """
        if self.crystal_state == "ready":
            # Gentle pulse
            current_color = self.crystal_canvas.itemcget(self.crystal_shape, 'fill')
            if current_color == '#00d9ff':
                new_color = '#0099cc'
            else:
                new_color = '#00d9ff'
            self.crystal_canvas.itemconfig(self.crystal_shape, fill=new_color)

        elif self.crystal_state == "active":
            # Fast pulse when sending
            colors = ['#00d9ff', '#00ffff', '#0099cc', '#00ccff']
            color = random.choice(colors)
            self.crystal_canvas.itemconfig(self.crystal_shape, fill=color)

        # Continue animation
        self.root.after(500, self.animate_crystal)

    def add_message(self, text, msg_type="info"):
        """
        Add a message to the display
        Uses color scheme from effects.py (Fore.CYAN, Fore.GREEN, etc.)
        """
        self.message_display.configure(state='normal')

        # Add timestamp
        timestamp = time.strftime("%H:%M:%S")

        # Color coding matching the terminal colors from effects.py
        colors = {
            "system": "#00d9ff",  # Fore.CYAN
            "success": "#00ff00",  # Fore.GREEN
            "warning": "#ffd700",  # Fore.YELLOW
            "error": "#ff0000",  # Fore.RED
            "user": "#ffffff",  # White
            "crystal": "#ff00ff"  # Fore.MAGENTA
        }
        color = colors.get(msg_type, "#ffffff")

        self.message_display.insert(tk.END, f"[{timestamp}] ", "timestamp")
        self.message_display.insert(tk.END, f"{text}\n", msg_type)

        # Configure tags
        self.message_display.tag_config("timestamp", foreground="#888888")
        self.message_display.tag_config(msg_type, foreground=color)

        self.message_display.see(tk.END)
        self.message_display.configure(state='disabled')

    def send_message(self):
        """
        Send a message through the crystal
        Uses the same logic as cli.py and cli_ai.py
        """
        message = self.message_entry.get().strip()

        if not message:
            return

        # Clear input
        self.message_entry.delete(0, tk.END)

        # Disable send button
        self.send_btn.config(state='disabled')
        self.crystal_state = "active"

        # Update count
        self.message_count += 1

        # Show user message (matching CLI output)
        self.add_message(f"You: {message}", "user")
        self.add_message("⚡ Initiating temporal transmission...", "system")

        # Calculate time offset (matching cli.py logic)
        time_offset = random.uniform(-100, 100)
        direction = "future" if time_offset > 0 else "past"
        self.add_message(
            f"✓ Message sent to {abs(time_offset):.1f} days in the {direction}",
            "success"
        )

        # Get response in background thread
        Thread(target=self.get_response, args=(message,), daemon=True).start()

    def get_response(self, message):
        """
        Get response from AI or fallback (runs in thread)

        Uses:
        - ClaudeCommunicator.get_time_response() from ai.py if available
        - get_fallback_response() from responses.py otherwise
        """
        # Simulate processing time (matching CLI spinner duration)
        wait_time = random.uniform(1.5, 3.0)
        time.sleep(wait_time)

        if self.ai_mode and self.claude_comm:
            try:
                # Use the existing ClaudeCommunicator.get_time_response() method!
                crystal_response = self.claude_comm.get_time_response(message)
            except Exception as e:
                crystal_response = f"⚠ Temporal interference detected. [{str(e)}]"
        else:
            # Use the existing get_fallback_response() function!
            crystal_response = get_fallback_response(message)

        # Update UI in main thread
        self.root.after(0, self.display_response, crystal_response)

    def display_response(self, response):
        """Display the crystal's response"""
        self.add_message(f"🔮 Crystal: {response}", "crystal")

        # Re-enable send button
        self.send_btn.config(state='normal')
        self.crystal_state = "ready"

        # Focus back on input
        self.message_entry.focus()

    def show_status(self):
        """
        Show crystal status
        Matches the output from cli.py's status command
        """
        energy = random.randint(65, 99)
        stability = random.choice(["Stable", "Fluctuating", "Resonant"])

        self.add_message("━━━ CRYSTAL STATUS ━━━", "system")
        self.add_message(f"⚡ Energy Level: {energy}%", "success")
        self.add_message(f"⚛ Quantum State: {stability}", "system")
        self.add_message(f"📨 Messages Sent: {self.message_count}", "system")
        self.add_message(f"🌀 Temporal Variance: {random.uniform(0, 2):.3f} δt", "system")

        if self.ai_mode:
            self.add_message("🤖 AI Mode: ACTIVE", "success")
        else:
            self.add_message("🤖 AI Mode: OFFLINE", "warning")

    def scan_timeline(self):
        """
        Scan for temporal anomalies
        Matches the output from cli.py's scan command
        """
        self.add_message("🔍 Scanning for temporal anomalies...", "system")

        # Simulate scan (matching CLI spinner)
        self.root.after(1000, self.complete_scan)

    def complete_scan(self):
        """Complete the timeline scan"""
        anomalies = random.randint(0, 5)

        if anomalies == 0:
            self.add_message("✓ No anomalies detected. Timeline stable.", "success")
        else:
            self.add_message(f"⚠ Warning: {anomalies} temporal anomaly(ies) detected!", "warning")
            for _ in range(anomalies):
                year = random.randint(1900, 2100)
                self.add_message(f"  • Ripple detected near year {year}", "warning")


def main():
    """Launch the GUI (entry point for timecrystal-gui command)"""
    root = tk.Tk()
    app = TimeCrystalGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()