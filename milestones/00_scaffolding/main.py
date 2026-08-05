"""Milestone 0: confirm the environment is wired up correctly.

No LangGraph yet - just prove that .env loading and the OpenAI key work
before any agent code depends on them.
"""

import os

from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    has_key = bool(os.environ.get("OPENAI_API_KEY"))
    print(f"OPENAI_API_KEY loaded: {has_key}")
