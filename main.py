import argparse
import os
import json
import sys

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat.chat_completion_message import ChatCompletionMessage

from call_function import available_functions, call_function
from prompts import system_prompt


def main():
    try:

        # print("Hello from your ai-agent! Now setting up everything you need to unplug your brain!")
        parser = argparse.ArgumentParser(description="Chatbot")
        # arguments = [
        #     ("user_prompt", type=str, help="User prompt. just type out your prompt as if you were chatting to a bot. don't forget the quotation marks."),
        #     ("--verbose", action="store_true", help="Enable verbose output")

        #     ]
        # for arg in arguments:
        #     parser.add_argument(arg)
        parser.add_argument("user_prompt", type=str, help="User prompt. just type out your prompt as if you were chatting to a bot. don't forget the quotation marks.")
        parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
        args = parser.parse_args()

    # Now we can access 'args.user_prompt'


        load_dotenv()
        api_key = os.environ.get("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError("API key variable not set")

        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
            )
        user_prompt = args.user_prompt

        messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": args.user_prompt},
                ]
        # print("Almost done. Just need to waste one of your precious and limited requests uselessly: Determining the requests content "
        # "and certainly not having hardcoded it at all to:\nWhy is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")


        for i in range(20):

            response = generate_content(client, messages)


            if response.usage is None:
                raise RuntimeError("No Usage Metadata, failed API Request likely.")


            prompt_tokens = response.usage.prompt_tokens
            response_tokens = response.usage.completion_tokens
            message: ChatCompletionMessage = response.choices[0].message


            if args.verbose:
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}")
                print(f"\nPrompt token details: {response.usage.prompt_tokens_details}\nResponse tokens: {response.usage.completion_tokens_details}\n")


            message = response.choices[0].message
            messages.append(message)
            if message.tool_calls:
                for tool_call in message.tool_calls:
                    # function_args = json.loads(tool_call.function.arguments or "{}")
                    result_message: dict = call_function(tool_call, args.verbose)
                    # print(f"Calling function: {tool_call.function.name}({function_args})")
                    if len(result_message["content"]) == 0:
                        raise Exception(f"Error: No usable return string")
                    if args.verbose:
                        print(f"-> {result_message['content']}")
                    messages.append(result_message)
            elif not message.tool_calls:
                print(response.choices[0].message.content)
                break
            if i == 20 and message.tool_calls:
                print("Error: Couldn't fix the issue. If you want to know more, do the thing.")
                sys.exit(1)




    except Exception as e:
        print(f"Error: {e}")

def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    return response



if __name__ == "__main__":
    main()
