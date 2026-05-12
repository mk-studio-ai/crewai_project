import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

def get_groq_llm():
    return LLM(
        model="groq/llama-3.3-70b-versatile",
        temperature=0.1, # Niższa temperatura = większa precyzja przy plikach
        api_key=os.getenv("GROQ_API_KEY")
    )