
#instalation command openai sdk ...with decouple..
uv add openai openai-agents python-decouple
#Tarminal se folder/flie autumaticly bnna .....

Terminal se (ek hi baar me banana ho to)

Agar tum ek hi command me yeh sab chahogi, to PowerShell me run hota hai:

mkdir config, agents, tools, guardrails
ni config/settings.py -ItemType File
ni agents/bot_agent.py -ItemType File
ni agents/human_agent.py -ItemType File
ni tools/orders.py -ItemType File
ni guardrails/negativity.py -ItemType File
ni main.py -ItemType File


⚡ Iska matlab:

mkdir → nayi directories banata hai.

ni (new-item) → nayi empty files banata hai.

Ek hi baar me pura structure ready ho jata hai.
