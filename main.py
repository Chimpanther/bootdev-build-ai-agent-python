import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function
import json

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("Set OPENROUTER_API_KEY in a local .env file before running the agent.")

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]
response = client.chat.completions.create(model="openrouter/free", messages=messages, tools=available_functions, temperature=0)

if response.usage is None:
    raise RuntimeError("The API response did not include token usage metadata.")
if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
for _ in range(20):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        temperature=0,
    )
    message = response.choices[0].message
    messages.append(message)
    if not message.tool_calls:
        print(f"Final response: {message.content}")
        break
    for tool_call in message.tool_calls:
        result_message = call_function(tool_call, args.verbose)
        if not result_message["content"]:
            raise RuntimeError("Function call returned empty content")
        if args.verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)
else:
    print("Error: Agent reached the maximum number of iterations without a final response.")
