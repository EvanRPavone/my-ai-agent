import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys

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
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    for _ in range(20):
        done = generate_content(messages, args)
        if done:
            break
    else:
        print("Exiting code...")
        sys.exit(1)

def generate_content(messages, args):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    message = response.choices[0].message
    messages.append(message)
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
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if not result_message["content"]:
                raise Exception("Response has no body")
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)
            return False
    else:
        print(f"Response:\n{response.choices[0].message.content}")
        return True


if __name__ == "__main__":
    main()
