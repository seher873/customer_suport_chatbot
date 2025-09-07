# agents/human_agent.py
from agents import Agent

class HumanAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Human Support Agent",
            handoff_description=None,
            tools=[],  # Human handles manually, no tools
            handoffs=[],  # No further handoffs
            input_guardrails=[],  # Human agent doesn't need input guardrails
            instructions="Handle escalated customer queries manually",
            model_settings={},  # No specific model settings for human agent
            model="GEMINI-1.5-FLASH"  # Using a more capable model for human agent
        )

    async def response(self, message: str):
        return f"**Handoff to Human Agent:** A human agent will assist you shortly with your query: '{message}'"
