import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import sys

def main():
    
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
        # Now we can access `args.user_prompt`

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    config = types.GenerateContentConfig(
        tools=[available_functions], 
        system_instruction = types.Content(
            role="system",
            parts=[types.Part(text=system_prompt)],
        )
            #any other settings I may need
    )

    for _ in range(20):

        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash', 
                contents=messages,
                config=config
            )
            
        except Exception as e:
            print(f"Error from model: {e}")
            raise SystemExit(1)
        
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)
        print("Response:")
        
        if response.function_calls:
            function_responses = []

            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)

                if not function_call_result.parts:
                    raise RuntimeError("Function call has no parts")
                
                first_part = function_call_result.parts[0]

                if first_part.function_response is None:
                    raise RuntimeError("Function resposne is missing")
                
                response_data = first_part.function_response.response

                if response_data is None:
                    raise RuntimeError("Function response data is missing")

                if args.verbose:
                    print(f"-> {response_data['result']}")

                function_responses.append(first_part)
            
            messages.append(
                types.Content(
                    role="user",
                    parts=function_responses
                )       
            )
        else:
            print(response.text)
            break
        
    else:
        print("The maiximum iterations reached without a final response")
        sys.exit(1)

        
        

    
if __name__ == "__main__":
    main()