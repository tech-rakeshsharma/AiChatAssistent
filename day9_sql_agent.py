from dotenv import load_dotenv
from google import genai
from google.genai import types
import pyodbc

load_dotenv()
client = genai.Client()

def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=(localdb)\\MSSQLLocalDB;"
        "DATABASE=SchoolERP;"
        "Trusted_Connection=yes;"
    )

def get_student_count(class_no: str) -> dict:
    """Kisi class me total kitne student hain, database se batata hai. class_no sirf number me do, jaise '6' ya '10'."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM Registration WHERE Class = ?", class_no)
    count = cursor.fetchone()[0]
    
    conn.close()
    print(f"\n[SQL chala: Class '{class_no}' -> {count} students]")
    return {"class": class_no, "total_students": count}

def get_total_students() -> dict:
    """Pure school me total kitne student hain, ye batata hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Registration")
    count = cursor.fetchone()[0]
    conn.close()
    print(f"\n[SQL chala: Total Students -> {count}]")
    return {"total_students": count}

def search_student(name: str) -> dict:
    """Naam se student dhundhta hai aur uski class batata hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT sName, Class FROM Registration WHERE sName LIKE ?", f"%{name}%")
    rows = cursor.fetchall()
    conn.close()
    
    students = [{"name": row[0], "class": row[1]} for row in rows]
    print(f"\n[SQL chala: Search '{name}' -> {len(students)} mile]")
    return {"students": students}
def get_total_fees_collection() -> dict:
    """Ab tak total kitni fees collect hui hai, ye batata hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(Amount) FROM FeeReceive")
    total = cursor.fetchone()[0]
    conn.close()
    
    if total is None:
        total = 0
    print(f"\n[SQL chala: Total Fees Collection -> {total}]")
    return {"total_fees_collection": float(total)}

def get_fees_collection(period: str) -> dict:
    """Fees collection batata hai. period me sirf 'today' ya 'month' bhejo."""
    conn = get_connection()
    cursor = conn.cursor()
    
    if period == "today":
        cursor.execute("SELECT SUM(Amount) FROM FeeReceive WHERE CAST(ReceiveDate AS DATE) = CAST(GETDATE() AS DATE)")
    else:
        cursor.execute("SELECT SUM(Amount) FROM FeeReceive WHERE MONTH(ReceiveDate) = MONTH(GETDATE()) AND YEAR(ReceiveDate) = YEAR(GETDATE())")
    
    total = cursor.fetchone()[0]
    conn.close()
    
    if total is None:
        total = 0
    print(f"\n[SQL chala: Fees {period} -> {total}]")
    return {"period": period, "total_fees": float(total)}


chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="Tum ek School Assistant ho. Hinglish me short jawab do. Student count pucha jaye to function use karo, guess bilkul mat karo.",
        tools=[get_student_count, get_total_students, search_student, get_total_fees_collection, get_fees_collection]
    )
)

print("School ERP Assistant ready hai. 'exit' likho band karne ke liye.\n")

while True:
    question = input("You: ")
    if question.lower() == "exit":
        break
    response = chat.send_message(question)
    print("AI:", response.text)
    print("-" * 40)