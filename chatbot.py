from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPEN_AI_KEY"))

def load_docs():
    #load documentation here to send to user
    with open("docs.txt", "r", encoding="utf-8") as f:
        return f.read()

def chatty(prompt):
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return res.choices[0].message.content.strip()

if __name__ == "__main__":
    if not client.api_key:
        print("ERROR: Cannot access Chatty at the moment. Please try again later!")
    else:
        while True:
            usr_input = input("You: ")
            if usr_input.lower() in ["quit", "exit", "bye"]:
                break
            res = chatty(usr_input)
            print("Chatty: ", res)