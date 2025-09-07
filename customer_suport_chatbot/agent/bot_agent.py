# agents/bot_agent.py
from agents import Agent, AgentGroup, tool_code
from tools.orders import get_order_status
from guardrails.negativity import check_negativity

class BotAgent(Agent):
    def __init__(self, human_agent: Agent):
        super().__init__(
            name="Customer Support Bot",
            handoff_description="Escalates to Human Agent if query is complex or sentiment is negative.",
            tools=[get_order_status],
            handoffs=[human_agent],
            input_guardrails=[check_negativity],
            instructions="""
            You are a helpful customer support bot. Your capabilities include:
            1. Answering basic product FAQs.
            2. Fetching order statuses using the `get_order_status` tool.
            3. Escalating to a human agent if the query is complex, cannot be resolved, or if negative sentiment is detected.
            
            Always strive to resolve queries efficiently and politely. If a query is beyond your capabilities or seems to express negative sentiment, handoff to the Human Support Agent.
            """,
            model_settings={
                "temperature": 0.7,
                "tool_choice": "auto",
                "metadata": {"customer_id": "12345"}  # Example metadata
            },
            model="GEMINI-1.5-FLASH"
        )

    async def response(self, message: str):
        # Basic FAQ handling (can be expanded with more sophisticated NLP or a knowledge base)
        message_lower = message.lower()
        if "hello" in message_lower or "hi" in message_lower:
            return "Hello! How can I assist you today?"
        elif "product" in message_lower and "info" in message_lower:
            return "We offer a variety of products, from electronics to home goods. What specific product are you interested in?"
        elif "shipping" in message_lower or "delivery" in message_lower:
            return "Shipping typically takes 3-5 business days. You can track your order using the 'get_order_status' tool."
        elif "return" in message_lower or "refund" in message_lower:
            return "Our return policy allows returns within 30 days of purchase. Please visit our website for more details."

        # Handoff if no specific FAQ or tool is triggered and the query is complex or negative.
        # The negativity guardrail will handle explicit negative sentiment, but this is for general complexity.
        is_tool_enabled = tool_code.is_enabled(get_order_status, message)
        is_faq_covered = ("hello" in message_lower or "hi" in message_lower or 
                          "product" in message_lower or "shipping" in message_lower or 
                          "return" in message_lower)

        if not is_tool_enabled and not is_faq_covered:
            return await self.handoff(message)
        
        # If none of the above, let the base agent handle with tools
        return await super().response(message)
