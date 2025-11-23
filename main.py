from operator import call
import os, sys
from tabnanny import verbose
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function


def main():
    try:
        user_input = sys.argv[1]
    except:
        print("Error: no argument given")
        exit(1)

    if "--verbose" in sys.argv:
        verbose = True
    else:
        verbose = False

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_input)]),
    ]

    model_name = "gemini-2.0-flash-001"

    for i in range(20):
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                ),
            )

            for candidate in response.candidates:
                messages.append(
                    types.Content(role=candidate.content.role, parts=candidate.content.parts),
                )


            function_responses = []
            if response.function_calls:
                for function_call_part in response.function_calls:
                    # print(f"Calling function: {function_call_part.name}({function_call_part.args})")
                    result = call_function(function_call_part, verbose=verbose)
                    if not result.parts[0].function_response.response:
                        raise "expected response, recieved none"
                    function_responses.append(result.parts[0])
                    if verbose:
                        print(f"-> {result.parts[0].function_response.response}")
                messages.append(
                    types.Content(role="user", parts=function_responses),
                )
            elif response.text:
                print("Final response:")
                print(response.text)
                break
            

        except Exception as e:
            print(e)
            print(e.with_traceback)
            return
        
        if i == 19:
            print("timed out")

        
            
    
    # print(response.text)
    # if v:
    #     print(f"User prompt: {user_input}")
    #     print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    #     print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
