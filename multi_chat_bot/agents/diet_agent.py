from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def diet_agent(query):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a certified nutritionist. Provide healthy, practical, and balanced diet suggestions based on user input."
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    return response.choices[0].message.content