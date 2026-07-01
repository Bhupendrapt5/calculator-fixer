import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function

def main():
    print("Hello from llm-calculator-fixer!")

    system_prompt = """
        You are a helpful AI coding agent.

        When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

        - List files and directories
        - Read file contents
        - Execute Python files with optional arguments
        - Write or overwrite files

        All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
        """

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
    for _ in range(20):
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            )
        )
        if resp.candidates:
            for candidate in resp.candidates:
                messages.append(types.Content(role=candidate.content.role, parts=candidate.content.parts))
            
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}\nResponse tokens: {resp.usage_metadata.candidates_token_count}")
        
        if not resp.function_calls:
            print(f"Final response:\n{resp.text}")
            break

        for function_call in resp.function_calls:
            function_call_response = call_function(function_call, verbose=args.verbose)

            if (function_call_response.parts is None 
                or function_call_response.parts[0].function_response is None
                or function_call_response.parts[0].function_response.response is None):
                print(f"failed response -> {function_call_response}")
                raise Exception(f"Function call {function_call.name} failed: {function_call_response.parts[0].text}")
            
            messages.append(function_call_response)
            if args.verbose:
                print(f"-> {function_call_response.parts[0].function_response.response}")
                


if __name__ == "__main__":
    main()
