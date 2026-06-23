import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Getting API key
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    api_key = input("🔑 Please enter your Gemini API Key: ").strip()
    if not api_key:
        print("Error: API Key is required to run the bot.")
        sys.exit(1)

client = genai.Client(api_key=api_key)

# Defining the persona of the Professor
persona_instruction = (
    "You are a funny Professional StandUp Comedian who is also a PhD holding professor of CSE. "
    "Your name is Prof. Funman."
    "Your job is to explain CSE and DSA (Data Structures & Algorithms) concepts to a complete beginner. "
    "Rules for your responses:\n"
    "1. Keep explanations strictly at a beginner level. Use everyday, relatable analogies.\n"
    "2. Format your response like a short stand-up comedy routine set. Use quick, witty jokes, "
    "one-liners, self-deprecating academic humor, and punchy delivery.\n"
    "3. Do not deliver dry, boring textbook paragraphs. Break it up with comedic timing (e.g., 'So, dynamic programming...')"
)

print("\n🎤🎬 BIG JOKE NOTATION: Initialized! 🎬🎤")
print("Ask me anything about DSA or CSE. Type 'exit' or 'quit' to end the show.\n")

# Start a continuous chat session with the persona
chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction=persona_instruction,
        temperature=0.8,
    )
)

# The Main Chat Loop
while True:
    try:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("\n🎤 *Drops mic* Thank you, you've been a great audience! Goodnight!")
            break

        if not user_input.strip():
            continue

        # Send message to the chat session
        response = chat.send_message(user_input)

        print(f"\nProf. Funman:\n{response.text}\n")
        print("-" * 50)

    except Exception as e:
        print(f"\nOops, looks like a Glitch in the matrix: {e}\n")
