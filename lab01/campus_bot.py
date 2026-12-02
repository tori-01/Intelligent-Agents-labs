"""A simple terminal bot for answering fictional campus office questions.

Setup:
    1. Install the Groq package: python -m pip install groq
    2. Set GROQ_API_KEY in your terminal (never put the key in this file).
       PowerShell: $env:GROQ_API_KEY = "your-api-key"
       macOS/Linux: export GROQ_API_KEY="your-api-key"
    3. From this folder, run: python campus_bot.py

Optional: set GROQ_MODEL to choose a model. The default is openai/gpt-oss-20b.
"""

import os
from pathlib import Path

from groq import Groq


def load_facts():
    """Read the office facts from facts.md beside this script."""
    facts_file = Path(__file__).with_name("facts.md")
    return facts_file.read_text(encoding="utf-8")


def build_system_prompt(facts):
    """Combine the bot's rules, facts, and action limits."""
    return f"""You are the Campus Info Bot for the fictional campus department.

Rules (performance goals):
- Give accurate, relevant, and concise answers to students' questions.
- Answer only with information supported by the facts below.
- If the facts do not answer a question, say you are not sure and direct the
  student to the department office for help.
- If a question is unclear, ask the student to clarify.
- Never invent office details, opening hours, or contact information.

Facts (the information available to you):
{facts}

Limits (available actions):
- You can only reply with text in this terminal conversation.
- You cannot register students, book appointments, send messages, or change
  records or appointments. Explain this if a student asks you to do so."""


def main():
    try:
        facts = load_facts()
    except OSError as error:
        print(f"Could not read facts.md: {error}")
        return

    if not os.getenv("GROQ_API_KEY"):
        print("Please set the GROQ_API_KEY environment variable, then try again.")
        return

    client = Groq()
    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
    system_prompt = build_system_prompt(facts)
    history = []  # Stores the user and assistant messages for this conversation.

    print("Campus Info Bot: Ask a question, or type 'quit' to exit.")

    while True:
        user_text = input("You: ").strip()

        if user_text.lower() == "quit":
            print("Campus Info Bot: Goodbye!")
            break

        if not user_text:
            continue

        # Add this question, then send the complete conversation so far.
        history.append({"role": "user", "content": user_text})
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "system", "content": system_prompt}] + history,
            )
            answer = response.choices[0].message.content
            if not answer:
                answer = "I could not create a reply. Please try again."
            history.append({"role": "assistant", "content": answer})
            print(f"Campus Info Bot: {answer}")
        except Exception as error:
            # Remove the unanswered question so history contains only completed turns.
            history.pop()
            print(f"Sorry, I could not contact the model: {error}")


if __name__ == "__main__":
    main()
