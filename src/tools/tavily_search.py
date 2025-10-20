from langchain_core.tools import tool
from tavily import TavilyClient
from src.config import config


@tool
def search_web_with_tavily(query: str) -> str:
    """Tavily 검색 엔진을 사용하여 웹에서 정보를 검색한다.

    최신 이벤트, 여론, 특정 주제에 대한 토론 등 동적인 정보를
    파악하는 데 사용된다. `basic` 검색 깊이와 최대 5개의 결과를 요청한다.

    Args:
        query: 웹에서 검색할 검색어.

    Returns:
        검색 결과를 요약한 문자열. 각 결과는 출처 URL과 함께 제공된다.
        오류 발생 시, 오류 메시지를 담은 문자열을 반환한다.
    """
    try:
        client = TavilyClient(api_key=config.tavily_api_key)
        response = client.search(query=query, search_depth="basic", max_results=5)
        return "\n".join(
            [
                f"Source: {res['url']}\nContent: {res['content']}"
                for res in response["results"]
            ]
        )
    except Exception as e:
        return f"Tavily 검색 중 오류가 발생했습니다: {e}"
