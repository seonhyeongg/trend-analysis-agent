from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from ..state import AgentState
from ..config import config
from ..prompts import (
    IDENTIFY_RELATIONSHIP_PROMPT,
    SUMMARIZE_DATA_PROMPT,
    ANALYZE_DATA_PROMPT,
)

LLM = ChatOpenAI(model=config.model_name, temperature=0)


def identify_relationship(state: AgentState) -> AgentState:
    """키워드 간의 관계를 분석하고 정의하는 노드

    두 개 이상의 키워드가 주어졌을 때, LLM을 사용하여 키워드들이 서로
    경쟁 관계인지, 관련 개념인지, 혹은 관계가 없는지를 분석한다. 키워드가
    하나일 경우에는 이 단계를 건너뛴다.

    Args:
        state: 현재 에이전트의 상태. `keywords` 필드를 사용한다.

    Returns:
        `relationship_analysis` 필드에 키워드 관계 분석 결과가 추가된
        업데이트된 에이전트 상태.
    """
    print("--- 키워드 관계 분석 중 ---")

    if len(state["keywords"]) <= 1:
        state["relationship_analysis"] = "Single keyword analysis."
        print("--- 키워드가 하나이므로 관계 분석을 건너뜁니다 ---")
        return state

    chain = IDENTIFY_RELATIONSHIP_PROMPT | LLM | StrOutputParser()
    relationship = chain.invoke({"keywords": state["keywords"]})

    state["relationship_analysis"] = relationship
    print(f"--- 관계 분석 완료: {relationship} ---")
    return state


def summarize_data(state: AgentState) -> AgentState:
    """수집된 뉴스 및 웹 검색 결과를 키워드별로 요약하는 노드

    각 키워드에 대해 수집된 뉴스 기사와 웹 검색 결과를 하나로 묶어,
    LLM을 통해 핵심 내용(주요 이벤트, 여론 등)을 간결하게 요약한다.

    Args:
        state: 현재 에이전트의 상태. `keywords`, `news_articles`,
               `web_search_results` 필드를 사용한다.

    Returns:
        `summarized_data` 필드에 키워드별 요약 결과가 추가된
        업데이트된 에이전트 상태.
    """
    print("--- 수집된 데이터 요약 중 ---")
    summaries = {}
    chain = SUMMARIZE_DATA_PROMPT | LLM | StrOutputParser()

    for keyword in state["keywords"]:
        print(f"  - 키워드 '{keyword}' 데이터 요약...")
        data_to_summarize = (
            f"News Articles:\n{state['news_articles'].get(keyword, 'N/A')}\n\n"
            f"Web Search Results:\n{state['web_search_results'].get(keyword, 'N/A')}"
        )

        summary = chain.invoke(
            {"keyword": keyword, "data_to_summarize": data_to_summarize}
        )
        summaries[keyword] = summary

    state["summarized_data"] = summaries
    print("--- 데이터 요약 완료 ---")
    return state


def analyze_data(state: AgentState) -> AgentState:
    """모든 데이터를 종합하여 심층적인 비교 분석을 수행하는 노드

    키워드 관계, 트렌드 데이터, 요약된 뉴스 및 웹 검색 결과, 추가 검색(refinement) 결과의
    모든 정보를 종합하여 LLM을 통해 포괄적인 비교 분석을 생성한다.

    Args:
        state: 현재 에이전트의 상태. 분석에 필요한 모든 데이터 필드를 사용한다.

    Returns:
        `analysis_result` 필드에 최종 분석 결과가 추가된 업데이트된
        에이전트 상태.
    """
    print(f"--- 데이터 분석 중 (Cycle #{state.get('refinement_cycles', 0)}) ---")

    refinement_info = ""
    if state.get("refinement_searches"):
        refinement_info = (
            "\nAdditionally, here are the results from targeted refinement searches:\n"
            + "\n".join(state["refinement_searches"])
        )

    formatted_data = ""
    for keyword in state["keywords"]:
        formatted_data += f"--- Data for '{keyword}' ---\n"
        formatted_data += (
            f"1. Google Trends Data: {state['trend_data'].get(keyword, 'No data')}\n\n"
        )
        formatted_data += f"2. Summary of News & Web Results:\n{state['summarized_data'].get(keyword, 'No summary available.')}\n\n"

    chain = ANALYZE_DATA_PROMPT | LLM | StrOutputParser()
    analysis = chain.invoke(
        {
            "keywords": state["keywords"],
            "relationship": state["relationship_analysis"],
            "formatted_data": formatted_data,
            "refinement_info": refinement_info,
        }
    )

    state["analysis_result"] = analysis
    print("--- 데이터 분석 완료 ---")
    return state
