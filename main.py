import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function
import argparse

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
if api_key is None:
    raise RuntimeError("GEMINI_API_KEY not found in environment variables")

parser = argparse.ArgumentParser(description = "Chatbot")
parser.add_argument("user_prompt", type = str, help = "User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for i in range(20):
    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents = messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, temperature = 0, tools = [available_functions])
        )

    
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
            
        
    if response.usage_metadata is None:
        raise RuntimeError("Usage metadata is missing in the response")

    if args.verbose:
        print("User prompt:", args.user_prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count,
            "\nResponse tokens:", response.usage_metadata.thoughts_token_count)

    if response.function_calls is not None:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call, verbose=args.verbose)
            if not function_call_result.parts:
                raise Exception("Function call response parts are missing")
            if function_call_result.parts[0].function_response is None:
                raise Exception("Function response is missing in the function call response parts")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Response is missing in the function response")
        
            list_function_result = []
            list_function_result.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response['result']}")
            else:
                print(f"-> {function_call_result.parts[0].function_response.response['result']}")

            messages.append(types.Content(role="user", parts=list_function_result))
        
    else:
        print("Response:\n", response.text)
        break

else:
    print("Max iterations reached without a final response.")

