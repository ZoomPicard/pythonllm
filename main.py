import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
import prompts
from functions.call_function import available_functions
from functions.call_function import call_function

load_dotenv()

try:    
    api_key = os.environ.get("GEMINI_API_KEY")
except Exception as X:
    print("Failed to get API key I assume: " + X)

print("API key loaded: " + api_key)

#Parser
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
userPrompt = args.user_prompt
verbose = args.verbose

print("Verbose value: " + str(verbose))

#Google API
client = genai.Client(api_key=api_key)
messages = [types.Content(role="user", parts=[types.Part(text=userPrompt)])]


for _ in range(20):

    #Each call should be in its function

    # Call the model
    response = client.models.generate_content(model="gemini-2.5-flash",
                                            contents=messages,
                                            config=types.GenerateContentConfig(tools=[available_functions],
                                                                                system_instruction=prompts.system_prompt))    
    # Update your conversation history
    if not response.candidates == None:
        for candidate in response.candidates:
            messages.append(candidate.content)    

    funcParts = []

    # Handle the model's response (function calls or final text)
    try:
        if verbose:
            print("User prompt: " + userPrompt)
            print("Prompt tokens: " + str(response.usage_metadata.prompt_token_count))
            print("Response tokens: " + str(response.usage_metadata.candidates_token_count))

        # Check if the loop should break (e.g., if the model gave a final answer)
        if response.function_calls == None:
            print("Response:\n" + response.text)
            exit(0)
        else:
            for func in response.function_calls:
                function_call_result = call_function(func, verbose)
                if function_call_result.parts == None:
                    raise Exception("Parts of function call can not be None")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Function Response Object of function can not be None")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Function Response Objects Response of function can not be None")
                funcParts.append(function_call_result.parts[0])
                if verbose == True:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        
        messages.append(types.Content(role="user", parts=funcParts))        

    except RuntimeError as X:
        print("Failed to get API response: " + X)
    except Exception as E:
        print("Error: " + E)

# ... handle max iterations reached ...
print("Maximum number of iterations reached")
exit(1)