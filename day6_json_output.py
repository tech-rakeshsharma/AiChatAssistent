from dotenv import load_dotenv
from google import genai
from google.genai import types
import json

load_dotenv()
client = genai.Client()

system_prompt = """
Tum ek Student Data Extractor ho.
User student ki detail normal language me dega.
Tumhe sirf JSON me jawab dena hai, koi extra line nahi.
JSON ka format ye hoga:
{
  "name": "student ka naam",
  "class": 6,
  "subject": "subject ka naam",
  "marks": 85,
  "result": "Pass ya Fail"
}
Agar marks 33 se kam hai to result Fail, warna Pass.
"""

print("Student ki detail bolo, mai JSON bana dunga. 'exit' likho band karne ke liye.\n")

while True:
    text = input("You: ")
    
    if text.lower() == "exit":
        break

    response = client.models.generate_content(
          model="gemini-3.5-flash-lite",
        contents=text,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.0,
            response_mime_type="application/json"
        )
    )
    
    print("\nAI JSON:", response.text)
    
    # JSON ko Python me use karna
    # data = json.loads(response.text)
    # print(f"Python me mila -> Name: {data['name']}, Marks: {data['marks']}, Result: {data['result']}")
    
    data = json.loads(response.text)

    # Agar ek student hai to use list me badal do, taaki loop chal sake
    if isinstance(data, dict):
        data = [data]

    print("\nPython me mila:")
    for student in data:
        print(f"Name: {student['name']}, Class: {student['class']}, Subject: {student['subject']}, Marks: {student['marks']}, Result: {student['result']}")
    print("-" * 40)