from agents import Agent,Runner

agent=Agent(
    NAME="Customer Support Chatbot",
    DESCRIPTION="A chatbot that can assist customers with their inquiries and provide support.",
    TOOLS=["search_knowledge_base", "process_return", "track_order"],
    MODEL="GIMENI-2.O-FLASH"

)
res=Runner.run(agent,"How can I track my order?")
print(res)