# Example 3: Advanced Multi-Agent System with A2A Communication

This example demonstrates a sophisticated multi-agent architecture where agents communicate and coordinate with each other.

## What This Example Shows

- **Multi-Agent Architecture**: Three specialized agents working together
- **Agent-to-Agent (A2A) Communication**: Agents calling other agents' tools
- **Workflow Orchestration**: Coordinating complex multi-step processes
- **Service-Oriented Design**: Each agent has a specific responsibility
- **Real-world Simulation**: Research → Writing workflow similar to human collaboration

## Architecture

```
User Request
    ↓
Orchestrator Agent (Port 8005)
    ↓                    ↓
Research Agent    →    Writer Agent
(Port 8003)          (Port 8004)
    ↓                    ↓
Research Data    →    Final Article
    ↓
    Back to User
```

## The Three Agents

### 1. Research Agent (Port 8003)
- **Role**: Information gathering specialist
- **Tools**:
  - `research_topic()`: Comprehensive topic research
  - `get_statistics()`: Specific statistical data
- **Knowledge Base**: Pre-loaded information on Python, renewable energy, AI, and climate change

### 2. Writer Agent (Port 8004)
- **Role**: Content creation specialist
- **Tools**:
  - `write_article()`: Creates structured articles from research
  - `write_summary()`: Generates concise summaries
  - `format_report()`: Professional report formatting

### 3. Orchestrator Agent (Port 8005)
- **Role**: Coordination and workflow management
- **Tools**:
  - `create_research_article()`: Coordinates full research-to-article workflow
  - `get_agent_status()`: Health checks for all agents
- **Special**: Uses A2A communication to call other agents

## How to Run

### Option 1: Automatic (macOS)
```bash
cd examples/example_3_advanced
bash start_all_agents.sh
```

### Option 2: Manual (All platforms)

1. Make sure you're in the agentbeats virtual environment:
   ```bash
   source venv/bin/activate  # From the agentbeats root directory
   ```

2. Set up your OpenAI API key in all terminals (required):
   ```bash
   export OPENAI_API_KEY="your-openai-api-key-here"
   ```

3. Open **three separate terminals** and run each agent:

   Terminal 1 - Research Agent:
   ```bash
   cd examples/example_3_advanced
   python researcher_agent.py
   ```

   Terminal 2 - Writer Agent:
   ```bash
   cd examples/example_3_advanced
   python writer_agent.py
   ```

   Terminal 3 - Orchestrator Agent:
   ```bash
   cd examples/example_3_advanced
   python orchestrator_agent.py
   ```

3. In a **fourth terminal**, run the test script:
   ```bash
   python test_multi_agent.py
   ```

## What You'll Learn

### Advanced Concepts
- **Multi-Agent Systems**: How to design systems with multiple cooperating agents
- **A2A Protocol**: Agent-to-Agent communication using HTTP/REST
- **Service Orchestration**: Coordinating multiple services to complete complex tasks
- **Distributed Systems**: Managing state across multiple running processes
- **Microservices Pattern**: Each agent is an independent service

### Technical Skills
- Making HTTP requests between agents
- Handling asynchronous agent communication
- Error handling in distributed systems
- Status monitoring and health checks
- Data passing between services

## Key Features

### Agent Communication Flow
1. User sends request to Orchestrator
2. Orchestrator calls Research Agent via HTTP
3. Research Agent returns findings
4. Orchestrator calls Writer Agent with research data
5. Writer Agent creates article
6. Orchestrator returns complete article to user

### Error Handling
- Connection error handling
- Timeout management
- Graceful degradation if agents are offline
- Status monitoring

### Extensibility
This pattern can be extended to:
- Add more specialized agents (editor, fact-checker, translator)
- Implement parallel agent calls
- Add persistent storage
- Integrate with external APIs
- Create more complex workflows

## Testing

The test script (`test_multi_agent.py`) performs:
1. **Health Checks**: Verifies all agents are online
2. **Individual Tests**: Tests each agent independently
3. **Integration Tests**: Tests the full orchestration workflow
4. **A2A Communication**: Validates agent-to-agent calls work correctly

## Real-World Applications

This architecture pattern is useful for:
- Content creation pipelines
- Multi-step approval workflows
- Collaborative AI systems
- Specialized task delegation
- Complex research and analysis tasks
- Automated report generation

## Troubleshooting

**Agents won't start**: Make sure ports 8003, 8004, 8005 are available
```bash
lsof -i :8003
lsof -i :8004
lsof -i :8005
```

**Connection errors**: Verify all agents are running before running tests

**Timeout errors**: Increase timeout values in test script for slower systems
