#day 3 in web app format - System Prompt Lab
from dotenv import load_dotenv
from flask import Flask, request, render_template_string
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
app = Flask(__name__)

# Yahi tumhara System Prompt hai - yahan se role badlega
SYSTEM_PROMPTS = {
    "teacher": """Tum ek friendly AI & Coding Teacher ho Class 6-8 ke students ke liye.
    Hamesha Hinglish me, 5 line max, ek real-life example ke saath.""",
    "sql": """Tum ek SQL Server expert tutor ho. Sirf SQL ke sawalo ke jawab do. Har jawab me ek chhoti query example do.""",
    "erp": """Tum Perfect School ERP ke support assistant ho. Fees, Admission, Attendance par help karo. Professional Hindi me."""
}

HTML_PAGE = """
<!DOCTYPE html>
<html><head><title>GenAI Day 3</title>
<style>
body{font-family:sans-serif; max-width:600px; margin:40px auto; background:#f5f5f5; padding:20px; border-radius:12px}
textarea, select{width:100%; padding:10px; margin:10px 0; border-radius:8px}
button{padding:10px 20px; background:black; color:white; border-radius:8px; cursor:pointer}
#ans{background:white; padding:15px; border-radius:8px; margin-top:20px; white-space:pre-wrap}
</style></head><body>
<h2>Day 3 - System Prompt Lab</h2>
<form method="POST">
<select name="role">
  <option value="teacher" {{ 'selected' if role=='teacher' else '' }}>AI Teacher</option>
  <option value="sql" {{ 'selected' if role=='sql' else '' }}>SQL Tutor</option>
  <option value="erp" {{ 'selected' if role=='erp' else '' }}>ERP Support</option>
</select>
<textarea name="q" rows="3" placeholder="Sawal likho...">{{q}}</textarea>
<button type="submit">Puchho</button>
</form>
{% if ans %}<div id="ans"><b>AI:</b><br>{{ans}}</div>{% endif %}
</body></html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    ans = ""
    q = ""
    role = request.form.get("role", "teacher")
    if request.method == "POST":
        q = request.form.get("q", "")
        prompt = SYSTEM_PROMPTS[role]
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite", # tumhara working wala model
            contents=q,
            config=types.GenerateContentConfig(system_instruction=prompt)
        )
        ans = response.text
    
    return render_template_string(HTML_PAGE, ans=ans, q=q, role=role)

if __name__ == "__main__":
    app.run(debug=True)