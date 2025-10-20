from langchain_core.tools import tool
from langchain_teddynote.tools import GoogleNews
from typing import List, Dict


@tool
def search_google_news(query: str) -> List[Dict[str, str]]:
    """주어진 쿼리에 대한 최신 뉴스 기사를 검색한다.

    `langchain_teddynote`의 `GoogleNews` 도구를 사용하여 특정 검색어와
    관련된 최신 뉴스 기사 상위 5개를 가져온다. 검색 중 오류가 발생하면
    오류 메시지를 담은 문자열을 반환한다.

    Args:
        query: 뉴스 기사를 검색할 검색어.

    Returns:
        검색된 뉴스 기사 리스트. 각 기사는 제목, URL, 내용 등을 담은
        딕셔너리 형태이다. 오류 발생 시, 오류 메시지 문자열을 반환한다.
    """
    try:
        news_search = GoogleNews(top_n=5)
        result = news_search.get_news(query)
        return result
    except Exception as e:
        return f"Google 뉴스 검색 중 오류가 발생했습니다: {e}"
