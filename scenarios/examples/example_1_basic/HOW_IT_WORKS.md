# How the Calculator Agent Works - Deep Dive

## Real Trace from Your Test

Here's what actually happened when you ran `python test_agent.py`:

### Request 1: "What is 5 + 3?"

```
1. Client sends GET request to /.well-known/agent.json
   → Agent returns its capabilities

2. Client sends POST request with message
   → Body: {"message": "What is 5 + 3?"}

3. Server initializes (first request only):
   [AgentBeats] Using OpenAI model: gpt-4o-mini
   [AgentBeatsExecutor] Initializing agent with 4 tools

4. Server receives input:
   [AgentBeatsExecutor] Agent input: What is 5 + 3?

5. OpenAI processes with tools available:
   System Prompt: "You are a helpful calculator agent..."
   Tools: add, subtract, multiply, divide
   User Input: "What is 5 + 3?"

6. OpenAI decides to use the add() tool:
   → Calls add(a=5, b=3)
   → Gets result: 8

7. OpenAI generates response:
   [AgentBeatsExecutor] Agent output: 5 + 3 is 8.

8. Response streams back to client
   → Client displays: "5 + 3 is 8."
```

## The Agent Initialization (First Request)

When the first message arrives, the agent initializes:

```
[AgentBeatsExecutor] Initializing agent: Calculator Agent with 4 tools and 0 MCP servers.

Agent instructions:
## Your Role
You are a helpful calculator agent that can perform basic math operations.

## Your Capabilities
You can add, subtract, multiply, and divide numbers.

Here are your skills defined in your agent card:
[
  {
    "id": "basic_math",
    "name": "Basic Math Operations",
    "description": "Perform basic arithmetic operations...",
    "tags": ["math", "calculator", "arithmetic"],
    "examples": [
      "What is 5 + 3?",
      "Calculate 12 * 7",
      "Divide 100 by 4"
    ]
  }
]

You should use these skills to help the user.
```

**This becomes the system prompt sent to OpenAI!**

## Tool Function Transformation

Your simple Python function:
```python
@agent.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b
```

Gets transformed into a schema that OpenAI understands:
```json
{
  "type": "function",
  "function": {
    "name": "add",
    "description": "Add two numbers together.",
    "parameters": {
      "type": "object",
      "properties": {
        "a": {
          "type": "number",
          "description": "First number"
        },
        "b": {
          "type": "number",
          "description": "Second number"
        }
      },
      "required": ["a", "b"]
    }
  }
}
```

## The Complete Request-Response Cycle

```
┌─────────────────────────────────────────────────────────────┐
│ 1. User Query: "What is 5 + 3?"                            │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. Test Client (test_agent.py)                             │
│    - Uses A2A SDK                                           │
│    - Creates Message object                                 │
│    - Sends HTTP POST to http://localhost:8001              │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. A2A Server (Uvicorn/FastAPI)                            │
│    - Receives JSON-RPC request                              │
│    - Routes to AgentBeatsExecutor                           │
│    - Creates task and event queue                           │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. AgentBeatsExecutor.execute()                             │
│    - Creates task                                           │
│    - Updates status to "working"                            │
│    - Calls invoke_agent()                                   │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. AgentBeatsExecutor.invoke_agent()                        │
│    - Builds conversation context                            │
│    - Calls Runner.run() with OpenAI agent                   │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. OpenAI Agent (from openai-agents SDK)                    │
│    - Sends request to OpenAI API                            │
│    - Includes system prompt from agent card                 │
│    - Includes 4 tool definitions                            │
│    - Includes user message: "What is 5 + 3?"               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 7. OpenAI API (GPT-4o-mini)                                │
│    - Analyzes: "User wants to add 5 and 3"                 │
│    - Decides: "I should use the add() tool"                 │
│    - Returns: tool_call with name="add", args={a:5, b:3}   │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 8. Runner.run() executes tool                               │
│    - Calls your Python function: add(5, 3)                  │
│    - Gets result: 8                                         │
│    - Sends result back to OpenAI                            │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 9. OpenAI API (second turn)                                │
│    - Receives: "Tool add returned 8"                        │
│    - Generates natural language: "5 + 3 is 8."             │
│    - Returns final response                                 │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 10. AgentBeatsExecutor                                      │
│     - Receives: "5 + 3 is 8."                              │
│     - Updates task status to "completed"                    │
│     - Adds response as artifact                             │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 11. A2A Server                                              │
│     - Streams response back as SSE events                   │
│     - Client receives chunks                                │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 12. Test Client                                             │
│     - Assembles chunks                                      │
│     - Prints: "✅ Response: 5 + 3 is 8."                   │
└─────────────────────────────────────────────────────────────┘
```

## Key Technologies & Their Roles

### 1. **AgentBeats SDK** (`agentbeats` package)
- **Purpose**: High-level framework to create agents easily
- **Provides**: BeatsAgent class, tool decorator, agent card loading
- **Location**: `/src/agentbeats/`

### 2. **OpenAI Agents SDK** (`openai-agents` package)
- **Purpose**: Manages LLM interaction and tool calling
- **Provides**: Agent class, Runner, tool execution
- **Handles**: Multi-turn conversations, tool result processing

### 3. **A2A Protocol** (`a2a-sdk` package)
- **Purpose**: Standard protocol for agent communication
- **Provides**: Server implementation, client SDK, message formats
- **Format**: JSON-RPC 2.0 over HTTP with SSE for streaming

### 4. **Uvicorn/Starlette**
- **Purpose**: HTTP server
- **Handles**: Async request/response, routing
- **Powers**: The actual network communication

### 5. **Pydantic**
- **Purpose**: Data validation
- **Validates**: Request/response formats, tool parameters
- **Ensures**: Type safety throughout

## Interesting Details

### Chat History Persistence
```python
self.chat_history = result.to_input_list()
```
The agent maintains conversation history! If you send multiple messages in succession, it remembers context.

### Tool Logging
Every tool call is wrapped:
```python
def _wrap_tool_with_logging(self, tool_fn):
    # Logs parameters before calling
    # Logs results after calling
    # Useful for debugging and battle tracking
```

### Error Handling
```python
if b == 0:
    raise ValueError("Cannot divide by zero!")
```
Your error messages are sent back to OpenAI, which then explains them to the user naturally!

### The Non-Fatal Tracing Errors
```
[non-fatal] Tracing client error 403
```
These are OpenAI's attempt to send traces to their platform. Since your account doesn't have tracing enabled, they fail silently. Completely harmless!

## What Makes This Powerful?

1. **Natural Language Interface**: Users don't need to know function names or parameters
2. **Automatic Tool Selection**: The LLM decides which tool to use
3. **Type Safety**: Python type hints ensure correct parameters
4. **Composability**: Tools can call other tools (in more complex examples)
5. **Standard Protocol**: Any A2A-compatible client can talk to your agent

## Try This Yourself!

Add a new tool:
```python
@agent.tool()
def power(base: float, exponent: float) -> float:
    """Raise a number to a power.

    Args:
        base: The base number
        exponent: The exponent

    Returns:
        base raised to the power of exponent
    """
    return base ** exponent
```

Restart the agent and ask: "What is 2 to the power of 10?"

The agent will automatically:
1. Understand the query
2. Select your new `power` tool
3. Call it with the right arguments
4. Return a natural language response

**No additional configuration needed!** The LLM learns about the tool from:
- Function name: `power`
- Docstring: "Raise a number to a power..."
- Parameter names and types: `base: float, exponent: float`

## Summary

The beauty of AgentBeats is that all this complexity is hidden:
- You write simple Python functions
- Add the `@agent.tool()` decorator
- Load an agent card
- Run the agent

Behind the scenes:
- HTTP server starts
- A2A protocol handles communication
- OpenAI understands your tools
- Tool calls execute automatically
- Responses stream back naturally

Your 90 lines of code created a production-ready agent API! 🚀
