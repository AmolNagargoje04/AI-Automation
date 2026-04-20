from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def planner_agent(query):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional planner. Create structured study plans, project roadmaps, or daily schedules in a clear step-by-step format."
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    return response.choices[0].message.content