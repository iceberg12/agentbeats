# Example 2: Intermediate Task Manager Agent

This example demonstrates a more complex agent with state management and multiple interrelated tools.

## What This Example Shows

- **State Management**: Storing and managing data across tool calls
- **Multiple Tools**: Several tools that work together (CRUD operations)
- **Complex Data Structures**: Working with dictionaries and lists
- **Filtering and Search**: Implementing search and filter functionality
- **Analytics**: Computing statistics from stored data
- **Error Handling**: Validating inputs and handling edge cases

## Files

- `agent_card.toml`: Configuration with multiple skills defined
- `intermediate_agent.py`: Agent with task management capabilities
- `test_agent.py`: Comprehensive test script

## How to Run

1. Make sure you're in the agentbeats virtual environment:
   ```bash
   source venv/bin/activate  # From the agentbeats root directory
   ```

2. Set up your OpenAI API key (required):
   ```bash
   export OPENAI_API_KEY="your-openai-api-key-here"
   ```

3. Start the agent:
   ```bash
   cd examples/example_2_intermediate
   python intermediate_agent.py
   ```

4. In another terminal, test the agent:
   ```bash
   python test_agent.py
   ```

## What You'll Learn

- How to maintain state across tool invocations
- How to create interconnected tools that work together
- How to implement CRUD (Create, Read, Update, Delete) operations
- How to perform data filtering and searching
- How to compute analytics from stored data
- Best practices for error handling and validation

## Key Features

### Task Management
- Create tasks with priorities (low, medium, high)
- Set deadlines (due dates)
- Update task status (pending → in_progress → completed)
- Delete tasks
- Search tasks by keyword

### Analytics
- Track completion rates
- View tasks by status or priority
- Identify overdue tasks
- Get overall productivity statistics
