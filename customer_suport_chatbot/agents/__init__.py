# agents/__init__.py

import inspect

class Agent:
    def __init__(self, name, handoff_description, tools, handoffs, input_guardrails, instructions, model, model_settings=None):
        self.name = name
        self.handoff_description = handoff_description
        self.tools = tools
        self.handoffs = handoffs
        self.input_guardrails = input_guardrails
        self.instructions = instructions
        self.model = model
        self.model_settings = model_settings if model_settings is not None else {}

    async def get_all_tools(self, query: str):
        enabled_tools = []
        for tool in self.tools:
            if tool.is_enabled is None or tool.is_enabled(query):
                enabled_tools.append(tool)
        return enabled_tools

    async def handoff(self, message: str):
        if self.handoffs:
            # Assuming the first handoff is the human agent
            human_agent = self.handoffs[0]
            return await human_agent.response(message)
        return "Handoff failed: No human agent available."

    async def response(self, message: str):
        # This is the core logic for the agent to generate a response
        # For now, it will just check for tool usage and return a placeholder
        for tool in await self.get_all_tools(message):
            import re
            # Simple regex to find order ID for demonstration
            match = re.search(r'order\s*(\w+)', message, re.IGNORECASE)
            if match:
                order_id = match.group(1)
                return await tool(order_id)
        return f"Agent {self.name} says: {message}"


class AgentGroup:
    def __init__(self, agents: list[Agent], initial_agent: Agent, model_settings: dict | None = None):
        self.agents = {agent.name: agent for agent in agents}
        self.current_agent = initial_agent
        self.model_settings = model_settings if model_settings is not None else {}

    async def run(self, query: str):
        # Apply input guardrails first
        for guardrail in self.current_agent.input_guardrails:
            warning = await guardrail(self.current_agent, query)
            if warning:
                return warning

        response = await self.current_agent.response(query)
        return response


class Runner:
    @staticmethod
    async def create_run_context(agent, context_wrapper):
        # Placeholder for creating run context
        return {"agent": agent, "context_wrapper": context_wrapper}

    @staticmethod
    async def run(agent, query, run_context):
        # Placeholder for running the agent's query
        return await agent.response(query)


class tool_code:
    @staticmethod
    def is_enabled(tool, query: str):
        if tool.is_enabled:
            return tool.is_enabled(query)
        return True

def function_tool(is_enabled=None, error_function=None):
    def decorator(func):
        return FunctionTool(func, is_enabled=is_enabled, error_function=error_function, is_async=inspect.iscoroutinefunction(func))
    return decorator


class FunctionTool:
    def __init__(self, func, name=None, description=None, is_enabled=None, error_function=None, is_async=False):
        self.func = func
        self.name = name if name else func.__name__
        self.description = description if description else func.__doc__
        self.is_enabled = is_enabled
        self.error_function = error_function
        self.is_async = is_async

    async def __call__(self, *args, **kwargs):
        if self.is_async:
            try:
                return await self.func(*args, **kwargs)
            except Exception as e:
                if self.error_function:
                    return await self.error_function(*args, **kwargs)
                raise e
        else:
            try:
                return self.func(*args, **kwargs)
            except Exception as e:
                if self.error_function:
                    return self.error_function(*args, **kwargs)
                raise e
