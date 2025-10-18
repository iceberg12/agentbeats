# AgentBeats Examples

Welcome! This directory contains three progressively complex examples to help you learn AgentBeats from the ground up.

## Quick Start

All examples require:
1. Python 3.11+
2. AgentBeats installed
3. Virtual environment activated

```bash
# From the agentbeats root directory
source venv/bin/activate
```

## The Examples

### 📊 Example 1: Basic Calculator Agent
**Level**: Beginner
**Concepts**: Agent basics, tools, agent cards
**Time**: 10 minutes

A simple calculator agent that performs basic arithmetic operations.

[Go to Example 1 →](./example_1_basic/)

**What you'll learn**:
- Creating your first agent
- Defining tools with decorators
- Loading agent cards
- Running and testing agents

---

### 📝 Example 2: Task Manager Agent
**Level**: Intermediate
**Concepts**: State management, CRUD operations, complex data
**Time**: 20 minutes

A task management agent with persistent state and multiple interconnected tools.

[Go to Example 2 →](./example_2_intermediate/)

**What you'll learn**:
- Managing state across requests
- Implementing CRUD operations
- Data filtering and search
- Computing analytics
- Error handling

---

### 🎭 Example 3: Multi-Agent System
**Level**: Advanced
**Concepts**: A2A communication, orchestration, distributed systems
**Time**: 30 minutes

A three-agent system where agents communicate and coordinate to complete complex tasks.

[Go to Example 3 →](./example_3_advanced/)

**What you'll learn**:
- Multi-agent architecture
- Agent-to-Agent (A2A) communication
- Service orchestration
- Distributed system design
- Real-world agent workflows

---

## Learning Path

We recommend following the examples in order:

```
Example 1 (Basic)
    ↓
Example 2 (Intermediate)
    ↓
Example 3 (Advanced)
```

Each example builds on concepts from the previous one.

## Running the Examples

Each example directory contains:
- `README.md`: Detailed explanation and instructions
- `agent_card.toml`: Agent configuration
- `*_agent.py`: Agent implementation
- `test_agent.py`: Testing script

### General Pattern

```bash
# Terminal 1: Start the agent
cd examples/example_X
python <agent_name>.py

# Terminal 2: Test the agent
python test_agent.py
```

## Need Help?

- Check the README in each example directory
- Review the [main AgentBeats documentation](../README.md)
- Look at the agent card configurations
- Examine the test scripts for usage examples

## Next Steps

After completing these examples, you can:
1. Modify the examples to add new features
2. Create your own agents for different use cases
3. Explore the `scenarios/` directory for production examples
4. Build multi-agent systems for your specific needs

## Example Comparison

| Feature | Example 1 | Example 2 | Example 3 |
|---------|-----------|-----------|-----------|
| Number of Agents | 1 | 1 | 3 |
| Tools | 4 | 6 | 6 (across agents) |
| State Management | ❌ | ✅ | ✅ |
| A2A Communication | ❌ | ❌ | ✅ |
| Complexity | Low | Medium | High |
| Real-world Pattern | Simple tool | CRUD service | Microservices |

Happy coding! 🚀
