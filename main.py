import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Groq API client - API key loaded from environment variable
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat_with_gpt(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"[Error] {e}"


if __name__ == "__main__":
    try:
        while True:
            user_input = input("You: ")

            if user_input.lower() in ["quit", "exit", "bye"]:
                print("Chatbot: Goodbye!")
                break

            response = chat_with_gpt(user_input)
            print("Chatbot:", response)
    except KeyboardInterrupt:
        print("\nChatbot: Goodbye!")
