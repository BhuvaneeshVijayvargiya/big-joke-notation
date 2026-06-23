import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from elevenlabs.client import ElevenLabs
from elevenlabs import play

load_dotenv()

# Getting API keys
gemini_key = os.environ.get("GEMINI_API_KEY")
if not gemini_key:
    print("Error: GEMINI_API_KEY missing from .env")
    sys.exit(1)
client = genai.Client(api_key=gemini_key)

eleven_key = os.environ.get("ELEVEN_API_KEY")
voice_id = os.environ.get("ELEVEN_VOICE_ID")
if not eleven_key or not voice_id:
    print("Error: ELEVEN_API_KEY or ELEVEN_VOICE_ID missing from .env")
    sys.exit(1)
voice_client = ElevenLabs(api_key=eleven_key)

# Defining the persona of the Professor
persona_instruction = (
    "You are a funny Professional StandUp Comedian who is also a PhD holding professor of CSE. "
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

        # Get response from Gemini
        response = chat.send_message(user_input)
        bot_response = response.text

        print(f"\nProf. Comic:\n{bot_response}\n")
        print("-" * 50)

        # Generate audio using elevenlabs
        audio = voice_client.generate(
            text=bot_response,
            voice=voice_id,
            model="eleven_multilingual_v2"
        )

        play(audio)

    except Exception as e:
        print(f"\nOops, looks like a Glitch in the matrix: {e}\n")
