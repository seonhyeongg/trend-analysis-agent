from typing import TypedDict, List, Dict, Any


class AgentState(TypedDict):
    """에이전트의 전체 작업 흐름에 걸쳐 상태를 관리하는 데이터 구조"""

    # === 입력 데이터 ===
    keywords: List[str]
    """사용자가 입력한 분석 대상 키워드 리스트"""

    # === 수집된 데이터 ===
    trend_data: Dict[str, List[Dict[str, Any]]]
    """키워드별 Google Trends 시계열 데이터"""
    news_articles: Dict[str, List[Dict[str, str]]]
    """키워드별 Google News 검색 결과"""
    web_search_results: Dict[str, str]
    """키워드별 Tavily 웹 검색 결과"""

    # === 분석 중간 결과 ===
    relationship_analysis: str
    """키워드 간의 관계(경쟁, 관련 등) 분석 결과"""
    summarized_data: Dict[str, str]
    """키워드별 뉴스 및 웹 검색 결과 요약본"""
    analysis_result: str
    """모든 수집 데이터를 종합한 LLM의 심층 분석 결과"""

    # === 심층 분석(루프) 관련 상태 ===
    search_query: str
    """추가 분석을 위해 필요한 웹 검색어"""
    refinement_searches: List[str]
    """추가 검색을 통해 얻은 결과물 리스트"""
    refinement_cycles: int
    """추가 검색(심층 분석)을 수행한 횟수"""

    # === 최종 결과물 ===
    final_report: str
    """사용자에게 제공될 최종 보고서의 Markdown 텍스트"""
    chart_filepath: str
    """생성된 트렌드 분석 차트 이미지의 파일 경로"""
    report_filepath: str
    """디스크에 저장된 최종 보고서 파일의 전체 경로"""
