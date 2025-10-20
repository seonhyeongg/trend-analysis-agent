import time
import random
from ..state import AgentState
from ..tools.google_trends import get_interest_over_time
from ..tools.google_news_search import search_google_news
from ..tools.tavily_search import search_web_with_tavily


def fetch_data(state: AgentState) -> AgentState:
    """입력된 키워드에 대한 초기 데이터를 수집하는 노드

    에이전트 워크플로우의 시작점으로서, 각 키워드에 대해 Google Trends,
    Google News, Tavily 웹 검색 도구를 호출하여 데이터를 수집한다.
    또한, 이후의 심층 분석 단계를 위해 관련 상태 변수들을 초기화한다.

    Args:
        state: 현재 에이전트의 상태. `keywords` 필드가 반드시 포함되어야 한다.

    Returns:
        데이터 수집이 완료되고 `trend_data`, `news_articles`,
        `web_search_results` 필드가 채워진 업데이트된 에이전트 상태.
    """
    print("--- 데이터 수집 중 ---")
    keywords = state["keywords"]

    state["refinement_cycles"] = 0
    state["refinement_searches"] = []

    trend_data = {}
    news_articles = {}
    web_search_results = {}

    for keyword in keywords:
        print(f"  - 키워드 '{keyword}'에 대한 데이터 수집...")

        print("Google Trend 데이터 수집...")
        sleep_time = random.uniform(30, 60)
        print(f"{sleep_time:.1f}초 대기...")
        time.sleep(sleep_time)
        trend_data[keyword] = get_interest_over_time.invoke(keyword)

        print("Google News 데이터 수집...")
        news_articles[keyword] = search_google_news.invoke(keyword)

        print("Web Search 데이터 수집...")
        web_search_results[keyword] = search_web_with_tavily.invoke(keyword)

    state["trend_data"] = trend_data
    state["news_articles"] = news_articles
    state["web_search_results"] = web_search_results

    print("--- 데이터 수집 완료 ---")
    return state
