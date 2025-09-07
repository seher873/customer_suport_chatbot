
# Customer Support Bot Project Plan

This document outlines the steps to create a customer support bot using OpenAI's Agent SDK, fulfilling the specified requirements.

## Requirements Checklist

- [ ] Answer basic product FAQs
- [ ] Fetch order status using a simulated API (function tool)
- [ ] Escalate to a human agent if the query is complex or sentiment is negative (handoff)
- [ ] Enforce a simple guardrail: block or rephrase negative/offensive user input
- [ ] Showcase usage of model_settings (tool_choice, metadata, etc.)
- [ ] Showcase advanced use of @function_tool decorator, including is_enabled and error_function
- [ ] Create two agents:
    - [ ] BotAgent: Handles FAQs, order lookup (function tools).
    - [ ] HumanAgent: For escalation (handoff).
- [ ] Implement Function Tools:
    - [ ] `@function_tool: get_order_status(order_id)`: Simulates fetching order status.
    - [ ] Use `is_enabled` to toggle the tool.
    - [ ] Use `error_function` to return a friendly error.
- [ ] Guardrails:
    - [ ] Use `@guardrail` to check for offensive or negative language.
- [ ] Agent Handoff:
    - [ ] Handoff to `HumanAgent` if query is complex or sentiment is negative.
- [ ] ModelSettings Usage:
    - [ ] Set `tool_choice="auto"` or `"required"`.
    - [ ] Pass custom metadata (e.g., store customer ID).
- [ ] Bonus: Logging:
    - [ ] Log all tool invocations and handoffs.

## Implementation Steps

### 1. Guardrails (`guardrails/negativity.py`)
- [ ] Implement `negativity_guardrail` function.
- [ ] Integrate a simple sentiment analysis or keyword detection to identify negative/offensive language.

### 2. Function Tools (`tools/orders.py`)
- [ ] Define `get_order_status` function.
- [ ] Apply `@function_tool` decorator with `is_enabled` and `error_function`.
- [ ] Simulate order data and lookup logic.

### 3. Human Agent (`agent/human.py`)
- [ ] Create `HumanAgent` class.
- [ ] Define its response mechanism for handoff.

### 4. Bot Agent (`agent/bot_agent.py`)
- [ ] Create `BotAgent` class.
- [ ] Integrate `negativity_guardrail`.
- [ ] Integrate `get_order_status` tool.
- [ ] Implement FAQ handling logic.
- [ ] Implement handoff logic to `HumanAgent` based on complexity or negative sentiment.
- [ ] Showcase `model_settings`.

### 5. Main Orchestration (`main.py`)
- [ ] Set up the `Agent` and `AgentGroup`.
- [ ] Initialize `BotAgent` and `HumanAgent`.
- [ ] Implement the main interaction loop.
- [ ] Demonstrate `model_settings` usage (tool_choice, metadata).

### 6. Dependencies (`requirements.txt`)
- [ ] Add `openai-sdk` and any other required libraries.

### 7. Bonus: Logging
- [ ] Implement a simple logging mechanism for tool calls and handoffs.

---
