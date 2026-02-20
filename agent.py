from openai import OpenAI
import os
from tools import search_web, save_to_file
from memory import Memory
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

memory = Memory()

def run_agent(goal):
    memory.add(f"User goal: {goal}")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an AI agent. Decide steps and use tools."},
            {"role": "user", "content": goal}
        ]
    )

    plan = response.choices[0].message.content
    memory.add(plan)

    # Simple logic for demo
    if "research" in goal.lower():
        topic = goal.replace("Research", "").strip()
        result = search_web(topic)
        summary = f"Summary about {topic}:\n{result}"
        save_to_file("research.txt", summary)
        return summary

    return "Task completed."
