from dotenv import load_dotenv
from google import genai
from google.genai import types
from fastapi import FastAPI
from pydantic import BaseModel
import pyodbc
from fastapi.middleware.cors import CORSMiddleware          #Browser dusri jagah se API ko bulayega to bina iske rok dega. 


load_dotenv()
client = genai.Client()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_connection():
   return pyodbc.connect(
          "DRIVER={ODBC Driver 18 for SQL Server};"
          "SERVER=(localdb)\\MSSQLLocalDB;"
          "DATABASE=SchoolERP;"
          "Trusted_Connection=yes;"
      )

def get_all_class_counts() -> dict:
    """Saari class me kitne-kitne student hain, ek saath batata hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT Class, COUNT(*) FROM Registration GROUP BY Class ORDER BY Class")
    rows = cursor.fetchall()
    conn.close()
    
    result = [{"class": row[0], "total_students": row[1]} for row in rows]
    print(f"\n[SQL chala: All Class Counts -> {len(result)} class mili]")
    return {"classes": result}

def get_student_count(class_no: str) -> dict:
    """Kisi class me total kitne student hain, database se batata hai. class_no sirf number me do, jaise '6'."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Registration WHERE Class = ?", class_no)
    count = cursor.fetchone()[0]
    conn.close()
    return {"class": class_no, "total_students": count}

def get_total_students() -> dict:
    """Pure school me total kitne student hain, ye batata hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Registration")
    count = cursor.fetchone()[0]
    conn.close()
    return {"total_students": count}

def search_student(name: str) -> dict:
    """Naam se student dhundhta hai aur uski class batata hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT sName, Class FROM Registration WHERE sName LIKE ?", f"%{name}%")
    rows = cursor.fetchall()
    conn.close()
    return {"students": [{"name": r[0], "class": r[1]} for r in rows]}

def get_total_fees_collection() -> dict:
    """Ab tak total kitni fees collect hui hai, ye batata hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(Amount) FROM FeeReceive")
    total = cursor.fetchone()[0] or 0
    conn.close()
    return {"total_fees_collection": float(total)}

def make_chat():
    return client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            #system_instruction="Tum ek School Assistant ho. Hinglish me short jawab do. Data pucha jaye to function use karo, guess mat karo.",
            system_instruction="Tum ek School Assistant ho. Hinglish me short jawab do. Data pucha jaye to function use karo, guess mat karo. Jab list deni ho to har class alag line me likho, jaise Class 6: 42 student.",
            tools=[get_student_count, get_total_students, search_student, get_total_fees_collection, get_all_class_counts]
        )
    )

# chat = make_chat()     #for single session, but we want multiple sessions, so we will use session_id to manage different chat sessions.  
chats = {}          # for storing the chat session and context across multiple requests on different endpoints. This allows the assistant to remember previous interactions and provide more contextually relevant responses.
# class Question(BaseModel):    for single session, but we want multiple sessions, so we will use session_id to manage different chat sessions.
#     question: str
class Question(BaseModel):
    question: str
    session_id: str = "default"

@app.get("/")
def home():
    return {"message": "School AI Assistant API chal rahi hai"}

# @app.post("/ask")                                         #for single session, but we want multiple sessions, so we will use session_id to manage different chat sessions.
# def ask(data: Question):
#     response = chat.send_message(data.question)
#     return {"answer": response.text}

@app.post("/ask")
def ask(data: Question):
    if data.session_id not in chats:
        chats[data.session_id] = make_chat()
    
    chat = chats[data.session_id]
    try:
        response = chat.send_message(data.question)
    except Exception as e:
        print("Error aaya, chat reset kar raha hu:", e)
        chats[data.session_id] = make_chat()
        response = chats[data.session_id].send_message(data.question)
    
    return {"answer": response.text}

@app.post("/reset")
def reset(data: Question):
    if data.session_id in chats:
        del chats[data.session_id]
    return {"message": "Chat reset ho gayi"}