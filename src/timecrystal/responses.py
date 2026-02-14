"""Response generators for the Time Crystal"""

import random


def get_fallback_response(message):
    """Generate a mysterious response from the future/past"""
    responses = [
        f"Future echo detected: '{message[::-1]}'",
        f"Timeline confirmed. Message received in alternate reality.",
        f"Temporal signature: {random.randint(1000, 9999)}. Message archived.",
        f"Crystal resonance: The answer is closer than you think.",
        f"Future-you says: 'Remember this moment.'",
        f"Past-you whispers: '{message.upper()}'",
        f"Time loop detected. This message has been sent before... or will be.",
        f"Quantum entanglement successful. Response pending in T-minus {random.randint(1, 10)} hours.",
    ]
    return random.choice(responses)
