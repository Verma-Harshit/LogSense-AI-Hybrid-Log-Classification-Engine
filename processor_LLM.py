from dotenv import load_dotenv
from groq import Groq
import os


load_dotenv()


groq = Groq(api_key=os.getenv("GROQ_API_KEY"))

def classify_with_llm(log_message):
    prompt = f"""
Classify the log message into ONLY one of these categories:
- Workflow Error
- Deprecation Warning

If you cannot determine the category, return: Unclassified.
Return ONLY the category name. No explanation.

Log message:
{log_message}
"""

    chat_completion = groq.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert log classification assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=20
    )

    return chat_completion.choices[0].message.content.strip()




if __name__ == "__main__":
    logs = [
        "Case escalation for ticket ID 7324 failed because the assigned support agent is no longer active",
        "The 'ReportGenerator' module will be retired in version 4.0. Please migrate to the 'AdvanceAnalyticsSuite'",
        "System reboot initiated by user 12345."
    ]

    for log in logs:
        print(log, "->", classify_with_llm(log))
