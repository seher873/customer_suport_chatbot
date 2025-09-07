import asyncio
from agents import Runner, AgentGroup, tool_code
from agent.bot_agent import BotAgent
from agent.human import HumanAgent
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

async def main_async():
    # Initialize agents
    human_agent = HumanAgent()
    bot_agent = BotAgent(human_agent)

    # Set up AgentGroup
    # The BotAgent will be the initial agent, and it can handoff to the HumanAgent
    agent_group = AgentGroup(
        agents=[bot_agent, human_agent],
        initial_agent=bot_agent,
        # Optionally define global model settings for the group
        model_settings={
            "temperature": 0.7
        }
    )

    logging.info("🤖 Customer Support Bot started!")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ").strip()
        if query.lower() == "exit":
            logging.info("Bot stopped. Goodbye!")
            break

        try:
            # Run the query through the AgentGroup
            # The AgentGroup will manage handoffs automatically based on agent definitions
            response = await agent_group.run(query)
            logging.info(f"Bot: {response}")

            print(f"Bot: {response}")

        except Exception as e:
            logging.error(f"Error: {e}")
            print(f"Error: {e}")

def main():
    asyncio.run(main_async())

if __name__ == "__main__":
    main()
