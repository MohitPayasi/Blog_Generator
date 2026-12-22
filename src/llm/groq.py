from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os
class groq_llm:
    def __init__(self):
        load_dotenv()

    def get_llm(self):
        try:
            api_key = os.getenv('GROQ_API_KEY')
            if not api_key:
                raise ValueError('GROQ_API_KEY is not set in environment or .env')
            os.environ['GROQ_API_KEY'] = api_key
            llm = init_chat_model(
                model='openai/gpt-oss-120b',
                model_provider='groq',
                api_key=api_key,
            )
            return llm
        except Exception as e:
            raise ValueError(f'Check model name and API key: {e}') from e
