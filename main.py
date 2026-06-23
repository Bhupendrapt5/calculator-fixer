import os
from dotenv import load_dotenv
from google import genai




def main():
    print("Hello from llm-calculator-fixer!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    resp = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
    )

    print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}\nResponse tokens: {resp.usage_metadata.candidates_token_count}")
    print(resp.text)

  


if __name__ == "__main__":
    main()
