from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

system_prompt = """
Tum ek friendly SQL Trainer ho.
Hinglish me jawab do.
Jawab short rakho, 5-6 line max.
Student ki pichli baatein yaad rakho aur usi hisab se samjhao.
"""

# Yahi hai aaj ki nayi cheez - Chat Session
chat = client.chats.create(
      model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=0.3                 #pehle se zyada strict aur sahi query dega, faltu creativity nahi karega.
    )
)

print("SQL Trainer ready hai, ab use sab yaad rahega. 'exit' likho band karne ke liye.\n")

while True:
    question = input("You: ")
    
    if question.lower() == "exit":
        break

    # generate_content ki jagah ab chat.send_message
    response = chat.send_message(question)
    
    print("\nTrainer:", response.text)
    print("-" * 40)