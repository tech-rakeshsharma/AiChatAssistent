
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

# YAHI HAI SYSTEM PROMPT - Ise badlo, AI badal jayega
# system_prompt = """
# Tum ek friendly AI & Coding Teacher ho Class 6-8 ke students ke liye.
# Rules:
# 1. Hamesha Hinglish me jawab do, simple language me.
# 2. Jawab 5 line se zyada bada mat do.
# 3. Har concept ko ek real-life example se samjhao.
# 4. Agar student homework ka direct answer mange, to answer mat do, hint do.
# """

# system_prompt = """
# Tum ek SQL Server expert tutor ho.
# Sirf SQL ke sawalo ke jawab do. Dusra topic aaye to bolo: 'Main sirf SQL me help kar sakta hu.'
# Har jawab me ek chhoti si query example zaroor do.
# """

system_prompt = """
Tum Perfect School ERP ke support assistant ho.
Tum sirf Fees, Admission, Attendance, aur Report Card ke baare me help karte ho.
Jawab professional Hindi me do, maximum 3 steps me.
Jo cheez nahi pata, uske liye bolo: 'Iske liye support team se sampark karein.'
"""


print("AI Teacher ready hai! 'exit' likho band karne ke liye\n")

while True:
    question = input("Student: ")
    if question.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt
        )
    )
    print("Teacher:", response.text)
    print("-" * 50)