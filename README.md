# Autonomous Planning & Execution Engine

AI system that plans and executes complex multi-step goals

## Overview

This is a starter repository for the **Autonomous Planning & Execution Engine** project in the Agentic AI course.

## Getting Started

### Prerequisites
- Python 3.9+
- Claude API key from [console.anthropic.com](https://console.anthropic.com)

### Setup

1. Clone this repository:
```bash
git clone https://github.com/yourusername/agentic-planning-executor.git
cd agentic-planning-executor
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

5. Run the agent:
```bash
python main.py
```

## Project Structure

- **main.py**: Entry point for the agent
- **agent.py**: Agent class and core logic
- **tools.py**: Tool definitions and executions
- **prompts.py**: System prompts and prompt templates
- **requirements.txt**: Python dependencies

## Implementation Guide

### Step 1: Define Your Tools
Edit `tools.py` to define what your agent can do:
```python
def get_tools():
    return [
        {
            "name": "tool_name",
            "description": "What this tool does",
            "input_schema": {
                "type": "object",
                "properties": {...}
            }
        }
    ]
```

### Step 2: Implement Tool Execution
Complete the `execute_tool()` function:
```python
def execute_tool(tool_name, tool_input):
    if tool_name == "tool_name":
        # Implement the tool
        return result
```

### Step 3: Customize the Agent
Edit the system prompt in `main.py` to define agent behavior.

### Step 4: Test Your Agent
Run the agent and test its functionality:
```bash
python main.py
```

## Key Concepts to Implement

- **Tool Use**: Define and execute tools
- **Prompt Engineering**: Write effective system prompts
- **Error Handling**: Gracefully handle failures
- **Conversation Management**: Maintain context across turns
- **Testing**: Verify agent behavior

## Debugging

Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment instructions.

## Resources

- [Agentic AI Course](https://square1ai.com/courses/agentic-ai)
- [Claude API Docs](https://docs.anthropic.com)
- [Agent Patterns](https://docs.anthropic.com/agents)

## License

MIT