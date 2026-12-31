from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

# 1. SQL Trainer ka System Prompt
sql_prompt = """
Tum ek SQL Trainer ho jo beginners ko SQL Server sikhata hai.
Hamesha Hinglish me samjhao, simple language me.
Har concept ko SchoolERP ke example se samjhao.
Tables ye use karo: Registration, ClassMaster, SectionMaster, FeeReceive
Pehle 2-3 line me concept samjhao, phir ek chhoti si SQL query do.
Jawab bada mat do, maximum 8 line.
End me student ko ek practice query likhne ko bolo.
Agar sawal SQL se related nahi hai, to bolo: Pehle SQL par focus karte hain.
"""

# 2. Interview Coach ka System Prompt
interview_prompt = """
Tum ek Data Analyst Interview Coach ho.
Tum mera mock interview le rahe ho.
Ek time par sirf EK sawal pucho, zyada nahi.
Topics: SQL, Python, Power BI, Excel.
Jab mai jawab du, to pehle batao jawab sahi hai ya improve karna hai, 2 line me feedback do.
Phir agla sawal pucho.
Language Hinglish rakho, lekin interview wale technical words English me rakho.
Start me apna introduction mat do, seedha pehla sawal pucho.
"""

print("1. SQL Trainer")
print("2. Interview Coach")
choice = input("Kaunsa chahiye? 1 ya 2 dabao: ")

if choice == "1":
    system_prompt = sql_prompt
    print("\nSQL Trainer ready hai. 'exit' likho band karne ke liye.\n")
else:
    system_prompt = interview_prompt
    print("\nInterview Coach ready hai. 'exit' likho band karne ke liye.")
    print("Pehla sawal lene ke liye likho: Start karo\n")

while True:
    question = input("You: ")
    
    if question.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt
        )
    )
    
    print("\nAI:", response.text)
    print("-" * 40)