from mcp.server.mcpserver import MCPServer

from app.knowledge.search import search

mcp = MCPServer("ax-mcp-server")


@mcp.tool()
def search_docs(query: str, k: int = 5) -> list[dict]:
    """사내 규정 문서에서 질문과 관련된 근거 조각을 찾는다.
    답변할 때는 반드시 결과의 source를 출처로 붙이고, 결과가 없으면 모른다고 답한다."""
    return search(query, k)


@mcp.tool()
def draft_request(title: str, team: str, body: str, due: str | None = None) -> dict:
    """업무 요청 미리보기를 만든다. 저장하지 않는다. 사용자가 확인한 뒤 create_request로 저장한다."""
    raise NotImplementedError  # Day 2


@mcp.tool()
def create_request(draft_id: str) -> dict:
    """확인이 끝난 draft를 Notion 요청 DB에 저장하고 페이지 URL을 돌려준다."""
    raise NotImplementedError  # Day 2


if __name__ == "__main__":
    # shortcut: 인증 없이 127.0.0.1에만 연다. 외부에 열기 전(Day 6) Bearer 토큰 검사를 붙인다
    mcp.run(transport="streamable-http")
