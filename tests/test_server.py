# tests/test_server.py
from test_mcp_server.server import add, echo


def test_add():
    assert add(1, 2) == 3


def test_echo():
    assert echo("hi") == "echo: hi"
