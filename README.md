# test-mcp-server

MCP(Model Context Protocol) 서버 학습 및 실험용 프로젝트입니다.

## 요구 사항

- Python >= 3.13
- [uv](https://docs.astral.sh/uv/)

## 설치

```bash
uv sync
```

## 실행

### stdio 모드 (로컬 테스트용, 기본값)

```bash
uv run test-mcp-server
```

정상 실행되면 별도 출력 없이 대기 상태가 됩니다 (stdio로 클라이언트 연결을 기다리는 정상 상태). 종료는 `Ctrl+C`.

## 테스트

### MCP Inspector로 도구 확인

```bash
uv run mcp dev src/test_mcp_server/server.py
```

브라우저가 자동으로 열리며 등록된 도구 목록을 확인하고, 직접 인자를 넣어 호출 결과를 검증할 수 있습니다.

### 단위 테스트

```bash
uv run pytest
```

## 제공 도구

| 도구 | 설명 |
|---|---|
| `echo` | 입력 텍스트를 그대로 반환 |
| `add` | 두 정수를 더한 값 반환 |

## Claude Desktop 연동

`claude_desktop_config.json`에 아래 설정을 추가합니다.

```json
{
  "mcpServers": {
    "test-mcp-server": {
      "command": "uv",
      "args": ["run", "--directory", "/절대/경로/test-mcp-server", "test-mcp-server"]
    }
  }
}
```

## 개발

```bash
# 포맷 + 린트
uv run ruff format .
uv run ruff check --fix .

# 타입 체크
uv run ty check

# pre-commit 훅 설치 (최초 1회)
uv run pre-commit install
```

## 프로젝트 구조

```
src/test_mcp_server/
├── __init__.py
└── server.py       # FastMCP 서버 및 도구 정의
tests/
└── test_server.py  # 도구 함수 단위 테스트
```
