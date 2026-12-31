import os
from dotenv import load_dotenv
from functools import lru_cache
from langchain_groq import ChatGroq
load_dotenv()
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

@lru_cache(maxsize=1)
def get_llm():
    return ChatGroq(model="qwen/qwen3.8-27b",temperature=0, timeout=60, max_retries=1)







