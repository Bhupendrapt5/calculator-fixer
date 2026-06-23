import argparse
import os
from dotenv import load_dotenv
from google import genai




def main():
    print("Hello from llm-calculator-fixer!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    resp = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=args.user_prompt,
    )

    print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}\nResponse tokens: {resp.usage_metadata.candidates_token_count}")
    print(resp.text)

  


if __name__ == "__main__":
    main()
