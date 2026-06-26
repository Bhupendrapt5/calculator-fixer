import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types



def main():
    print("Hello from llm-calculator-fixer!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt", nargs="?")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    if args.user_prompt == "" or args.user_prompt==None:
        return
    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]

    resp = client.models.generate_content_stream(
        model="gemini-3.1-flash-lite",
        contents=messages,
    )
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print("Prompt tokens: {resp.usage_metadata.prompt_token_count}\nResponse tokens: {resp.usage_metadata.candidates_token_count}")
    print(resp.text)

  


if __name__ == "__main__":
    main()
