"""
Autonomous Planning & Execution Engine

AI system that plans and executes complex multi-step goals
"""

import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()
MODEL_ID = os.getenv("MODEL_ID", "claude-3-5-sonnet-20241022")


def run_agent():
    """Run the Autonomous Planning & Execution Engine agent."""
    print(f"🤖 Autonomous Planning & Execution Engine")
    print("=" * 50)

    conversation_history = []

    system_prompt = """You are an AI agent for: Autonomous Planning & Execution Engine

AI system that plans and executes complex multi-step goals

Be helpful, accurate, and follow the task requirements."""

    print("Type your request or 'quit' to exit\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "quit":
            print("Agent: Goodbye!")
            break

        if not user_input:
            continue

        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        # Call Claude
        response = client.messages.create(
            model=MODEL_ID,
            max_tokens=1024,
            system=system_prompt,
            messages=conversation_history
        )

        # Extract response
        assistant_message = response.content[0].text

        # Add to history
        conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })

        print(f"Agent: {assistant_message}\n")


if __name__ == "__main__":
    run_agent()