from agents import Agent

# Custom negativity words
NEGATIVITY_WORDS = ["stupid", "tupid", "idiot", "dumb", "hate", "ugly", "worthless"]

# Custom guardian function
async def check_negativity(agent: Agent, message: str) -> str | None:
    """
    Guardian that checks for negativity in the message.
    Returns a warning message if any negative word is found, otherwise None.
    """
    message_lower = message.lower()
    for word in NEGATIVITY_WORDS:
        if word in message_lower:
            return f"Detected negative language: '{word}'. Please rephrase your message politely."
    return None

negativity_guardian = check_negativity