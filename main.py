import os
from dotenv import load_dotenv
from openai import OpenAI

def main():
    
    print("Hello from your ai-agent! Now setting up everything you need to unplug your brain!")
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("API key not found, check spelling or if expired/deleted")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        )
    print("Almost done. Just need to waste one of your precious and limited requests uselessly: Determining the requests content "
    "and certainly not having hardcoded it at all to:\nWhy is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role":"user",
                "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
            }
        ]
    )
    print(response.choices[0].message.content)
    


if __name__ == "__main__":
    main()

