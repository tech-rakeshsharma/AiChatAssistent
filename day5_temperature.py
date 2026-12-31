from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

question = "Registration table se Class 6 ke students nikalne ki SQL query likho. Sirf query do, explanation mat do."

for temp in [0.0, 0.7, 1.5]:
    print(f"\n--- Temperature: {temp} ---")
    
    for i in range(3):
        response = client.models.generate_content(
             model="gemini-3.5-flash-lite",
            contents=question,
            config=types.GenerateContentConfig(
                temperature=temp
            )
        )
        print(f"{i+1}. {response.text.strip()}")