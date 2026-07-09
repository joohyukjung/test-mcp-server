from mcp.server.fastmcp import FastMCP

mcp = FastMCP("test-mcp-server")


@mcp.tool()
def echo(text: str) -> str:
    """Echo back the input text."""
    return f"echo: {text}"


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def main() -> None:
    mcp.run()  # 기본 stdio transport


if __name__ == "__main__":
    main()
