import argparse
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function
import sys


def main():
    load_dotenv()
    client = OpenAI()

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument(
        "--verbose", 
        action="store_true",
        help="Enable verbose output"
    )
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for _ in range(10):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(
                    tool_call,
                    verbose=args.verbose,
                )
                
                messages.append(result_message)

                if not result_message["content"]:
                    raise Exception("Tool call returned empty content")

                if args.verbose:
                    print(f"-> {result_message['content']}")
        elif message.content:
            print(message.content)
            return 0
        
    print("your agent hits the limit without giving a final answer")
    sys.exit(1)

if __name__ == "__main__":
    main()