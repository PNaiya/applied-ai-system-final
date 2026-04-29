import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

api_key = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Make sure your .env file exists in the project root.")

client = OpenAI(api_key=api_key)


def read_buggy_code():
    path = Path("buggy_game/game.py")
    return path.read_text(encoding="utf-8")


def build_prompt(code):
    return f"""
You are a careful Python debugging assistant.

Task:
1. Analyze the Python code.
2. Fix logic bugs only.
3. Return only the full corrected code.
4. Do not include markdown fences.
5. Do not rename functions unless necessary.

Buggy code:
{code}
""".strip()


def get_fixed_code(code):
    prompt = build_prompt(code)
    response = client.responses.create(
        model=MODEL_NAME,
        input=prompt
    )
    return response.output_text.strip()


def write_fixed_code(fixed_code):
    path = Path("buggy_game/game.py")
    path.write_text(fixed_code, encoding="utf-8")