from dotenv import load_dotenv
from google import genai
from google.genai import types
import json
import pandas as pd
import pyodbc

load_dotenv()
client = genai.Client()

#SQL Server Connection - Server ka naam apne wala check kar lena
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=.\\SQLEXPRESS;"
    "DATABASE=SchoolERP;"
    "Trusted_Connection=yes;"
)
cursor = conn.cursor()

system_prompt = """
Tum ek Student Data Extractor ho.
User student ki detail normal language me dega.
Tumhe sirf JSON list me jawab dena hai, koi extra line nahi.
Format ye hoga:
[
  {"name": "amit kumar", "class": 10, "subject": "maths", "marks": 85, "result": "Pass"}
]
Agar marks 33 se kam hai to result Fail, warna Pass.
"""

all_students = []

print("Student ki detail bolo. 'exit' likho band karne ke liye.\n")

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
    
    data = json.loads(response.text)
    if isinstance(data, dict):
        data = [data]

    print("\nAI JSON:", data)

    # 1. SQL Server me Save
    for student in data:
        cursor.execute(
            "INSERT INTO StudentResult (Name, Class, Subject, Marks, Result) VALUES (?, ?, ?, ?, ?)",
            student['name'], student['class'], student['subject'], student['marks'], student['result']
        )
        all_students.append(student)
    conn.commit()
    print(f"{len(data)} student database me save ho gaye")

    # 2. Excel me Save
    df = pd.DataFrame(all_students)
    df.to_excel("student_result.xlsx", index=False)
    print("Excel file update ho gayi: student_result.xlsx")
    print("-" * 40)

conn.close()
print("Program band. Total students:", len(all_students))