from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os
class groq_llm:
    def __init__(self):
        load_dotenv()

    def get_llm(self):
        try:
            os.environ['GROQ_API_KEY']=os.getenv('GROQ_API_KEY')
            llm= init_chat_model(model='openai/gpt-oss-120b',
            model_provider='groq',api_key=os.getenv('GROQ_API_KEY'))
            return llm
        except Exception as e:
            raise ValueError ('Check model name and api')
