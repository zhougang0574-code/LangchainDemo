# client.py
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from init_llm import get_llm
import dotenv

dotenv.load_dotenv()
llm = get_llm()

async def main():
    server_params = StdioServerParameters(
        command="python", args=["server.py"]
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            agent = create_agent(llm, tools)

            while True:
                user_input = input("\n你：")
                if user_input.strip() == "exit":
                    break
                res = await agent.ainvoke({"messages": user_input})
                print(f"AI：{res['messages'][-1].content}")

asyncio.run(main())