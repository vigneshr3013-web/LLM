from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv("key.env")

client = Groq(
    api_key=os.getenv("api_keyy")
)

while True:
    question = input("Ask the question: ")

    if question == "exit":
        break

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print(response.choices[0].message.content)