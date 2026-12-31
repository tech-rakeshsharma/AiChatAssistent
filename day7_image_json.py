from dotenv import load_dotenv
from google import genai
from google.genai import types
import json
import pandas as pd

load_dotenv()
client = genai.Client()

# Image ko padhna

#with open(r"C:\Users\YourName\Pictures\marks.jpg", "rb") as f:

with open("marks.jpg", "rb") as f:
    image_bytes = f.read()

prompt = """
Is image me students ke marks diye hain.
Saare students ka data nikaal kar sirf JSON list me do.
Format ye hoga:
[
  {"name": "amit kumar", "class": 10, "subject": "maths", "marks": 85, "result": "Pass"}
]
Agar marks 33 se kam hai to result Fail, warna Pass.
Koi extra line mat likho, sirf JSON do.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[
        types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
        prompt
    ],
    config=types.GenerateContentConfig(
        temperature=0.0,
        response_mime_type="application/json"
    )
)

print("AI JSON:", response.text)

data = json.loads(response.text)
if isinstance(data, dict):
    data = [data]

for student in data:
    print(f"Name: {student['name']}, Class: {student['class']}, Marks: {student['marks']}, Result: {student['result']}")

# Excel me save, Day 6 wala hi kaam
df = pd.DataFrame(data)
df.to_excel("image_result.xlsx", index=False)
print("\nExcel ban gayi: image_result.xlsx")