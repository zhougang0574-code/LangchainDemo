import dotenv
import os
from langchain.chat_models import init_chat_model

def get_llm():
    dotenv.load_dotenv()
    model = init_chat_model(
        model="qwen-plus",
        model_provider="openai",
        api_key=os.getenv("aliQwen-api"),
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    return model