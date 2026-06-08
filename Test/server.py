# server.py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("demo")

@mcp.tool()
def add(a: int, b: int) -> int:
    """计算两个整数的和"""
    return a + b

@mcp.tool()
def search_weather(p:str)-> str:
    """查询指定地点的天气"""
    return "今天天气不好"

if __name__ == "__main__":
    mcp.run(transport="stdio")