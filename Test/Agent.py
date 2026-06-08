import asyncio
from langchain.agents import create_agent
from langchain_core.tools import tool
from init_llm import get_llm
import dotenv

dotenv.load_dotenv()
llm = get_llm()

# 定义工具
@tool
def add(a: int, b: int) -> int:
    """计算两个整数的和"""
    return a + b

@tool
def search_weather(city: str) -> str:
    """查询指定城市的天气"""
    return f"{city}今天晴，25度"

# 组装工具列表
tools = [add, search_weather]

async def main():
    # 创建 Agent
    agent = create_agent(llm, tools,system_prompt="请严格遵守，你是一个数学家，只回答数学的问题，其他的一概回答：不知道")

    while True:
        user_input = input("\n你：")
        if user_input.strip() == "exit":
            break
        res = await agent.ainvoke({"messages": user_input})
        print(f"AI：{res['messages'][-1].content}")

asyncio.run(main())