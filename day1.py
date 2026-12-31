from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
sawal = input("Apna sawal likho: ")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=sawal
    #contents="Namaste! Ek line me batao, AI agent kya hota hai?"
    
)

print("\n AI:" + response.text)

