from fastmcp import FastMCP

mcp = FastMCP("PM Demo MCP")

@mcp.tool
def make_prd_outline(topic: str) -> str:
    """根据主题生成一份 PRD 大纲"""
    return f"# {topic} PRD\n\n## 背景\n## 目标\n## 用户故事\n## 功能清单\n## 验收标准"

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
