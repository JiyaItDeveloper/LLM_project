import os
from litellm import completion
from  dotenv import load_dotenv

load_dotenv()

def main():
    # Get the API key from the environment variable
    api_key = os.getenv("GEMINI_API_KEY")

    response= completion(
        model="gemini/gemini-2.0-flash",
        messages=[
            {"role": "user", 
            "content": "What is the capital of France?"}
        ],
        
    )
    print(response['choices'][0]['message']['content'])

    
if __name__ == "__main__":
        main()
