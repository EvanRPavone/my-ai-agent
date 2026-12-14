import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [
        {"role": "user", "content": args.user_prompt},
    ]
    generate_content(messages, args)

def generate_content(messages, args):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        if response.usage.prompt_tokens == None:
            raise RuntimeError("Prompt Tokens is None")
        else:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
        if response.usage.completion_tokens == None:
            raise RuntimeError("Response Tokens is none")
        else:
            print(f"Response tokens: {response.usage.completion_tokens}")
    print(f"Response:\n{response.choices[0].message.content}")


if __name__ == "__main__":
    main()
