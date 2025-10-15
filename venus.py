import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("TOGETHER_API_KEY")

def ask_gpt(prompt):
    url = "https://api.together.xyz/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "mistralai/Mixtral-8x7B-Instruct-v0.1",  # Or try meta-llama/Llama-3-8b
        "messages": [
            {"role": "system", "content": "You are Venus, a graceful and intelligent assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    response = requests.post(url, headers=headers, json=data)
    return response.json()["choices"][0]["message"]["content"]

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    print("Venus:", ask_gpt(user_input))

