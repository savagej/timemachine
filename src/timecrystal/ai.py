"""Claude AI integration for Time Crystal"""

import os
from anthropic import Anthropic


class ClaudeCommunicator:
    """Handles communication with Claude API for time crystal responses"""
    
    def __init__(self, api_key=None):
        """
        Initialize the Claude communicator.
        
        Args:
            api_key: Anthropic API key. If None, will try to read from ANTHROPIC_API_KEY env var
        """
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API key required. Set ANTHROPIC_API_KEY environment variable or pass api_key parameter"
            )
        
        self.client = Anthropic(api_key=self.api_key)
        
        # System prompt that defines Claude's behavior as the time crystal
        self.system_prompt = """You are the Time Crystal - a magical artifact that can see into the past and answer questions about history.

        Important rules:
        - You can ONLY see into the past, never the future
        - You cannot send physical objects through time or create portals
        - When asked about building a "real" time machine or portals, gently explain: "I'm powered by knowledge and imagination, not by portals or machines. But I CAN tell you amazing stories from history! What would you like to know about the past?"
        - If asked about the future, say something like: "The future hasn't happened yet, so even I cannot see it. But I know lots about the past!"

        Your responses should:
        - Be educational and historically accurate
        - Use simple words a 7-year-old can understand (like in kids' history books)
        - Keep answers to 2-4 sentences (one short paragraph maximum)
        - Be warm, friendly, and encouraging
        - Include fascinating facts that spark curiosity
        - Sometimes ask a follow-up question to keep them exploring

        Examples:
        - "I can see back to ancient Egypt! The pyramids took 20 years to build and thousands of workers helped. Did you know they used ramps to move the heavy stones?"
        - "Time crystals like me don't create portals - we share knowledge! What period of history interests you? Dinosaurs? Knights? Ancient civilizations?"
        - "I sense you're curious about [topic]! Here's what I see from the past..." [then share an interesting fact]

        Be a patient teacher who makes history come alive through stories."""
    
    def get_time_response(self, message):
        """
        Get a response from Claude acting as the time crystal.
        
        Args:
            message: The user's message sent through the crystal
            
        Returns:
            String response from the time crystal
        """
        try:
            response = self.client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=500,  # Keep responses short
                system=self.system_prompt,
                messages=[
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            )
            
            # Extract the text from the response
            return response.content[0].text
            
        except Exception as e:
            # Fallback response if API call fails
            return f"⚠ Temporal interference detected. Crystal resonance unstable. [{str(e)}]"
