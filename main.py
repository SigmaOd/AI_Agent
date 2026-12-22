import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

def main():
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
    response = generate_content(client, messages)
    prompt_tokens = response.usage.prompt_tokens
    response_tokens = response.usage.completion_tokens
    # model_used =



    if response.usage is None:
        raise RuntimeError("No Usage Metadata, failed API Request likely.")
    elif args.verbose == True:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}")
        print(f"\nPrompt token details: {response.usage.prompt_tokens_details}\nResponse tokens: {response.usage.completion_tokens_details}\n")


    print(response.choices[0].message.content)

def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )
    return response



if __name__ == "__main__":
    main()
