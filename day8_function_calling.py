from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

def get_student_count(class_no: int) -> dict:
    """Kisi class me total kitne student hain, ye batata hai."""
    data = {3: 25, 5: 30, 6: 42, 10: 38}
    count = data.get(class_no, 0)
    print(f"\n[Function chala: get_student_count({class_no}) -> {count}]")
    return {"class": class_no, "total_students": count}

def get_fees(class_no: int) -> dict:
    """Kisi class ki monthly fees batata hai."""
    fees = {3: 800, 5: 1000, 6: 1200, 10: 1800}
    amount = fees.get(class_no, 0)
    print(f"\n[Function chala: get_fees({class_no}) -> {amount}]")
    return {"class": class_no, "monthly_fees": amount}

print("School Assistant ready hai. 'exit' likho band karne ke liye.\n")
chat = client.chats.create(
     model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="Tum ek School Assistant ho. Hinglish me short jawab do. Student count ya fees puchi jaye to function use karo, guess mat karo.",
        tools=[get_student_count, get_fees]
    )
)
while True:
    question = input("You: ")
    if question.lower() == "exit":
        break

    # response = client.models.generate_content(
    #     model="gemini-3.5-flash-lite",
    #     contents=question,
    #     config=types.GenerateContentConfig(
    #         system_instruction="Tum ek School Assistant ho. Hinglish me short jawab do. Student count ya fees puchi jaye to function use karo, guess mat karo.",
    #         tools=[get_student_count, get_fees]
    #     )
    # )
    response = chat.send_message(question)
    print("AI:", response.text)
    print("-" * 40)