import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types



def main():
    try:
        user_input = sys.argv[1]
    except:
        print("Error: no argument given")
        exit(1)

    if "--verbose" in sys.argv:
        v = True
    else:
        v = False

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_input)]),
    ]

    model = "gemini-2.0-flash-001"

    response = client.models.generate_content(
        model=model, 
        contents=messages
    )
    
    print(response.text)
    if v:
        print(f"User prompt: {user_input}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
