from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser

from ..state import AgentState
from ..config import config
from ..prompts import DECIDE_NEXT_STEP_PROMPT
from ..tools.tavily_search import search_web_with_tavily
from ..data_models import StepDecision

LLM = ChatOpenAI(model=config.model_name, temperature=0)


def decide_next_step(state: AgentState) -> AgentState:
    """분석의 다음 단계를 결정하는 노드

    LLM을 사용하여 현재까지의 분석 결과가 충분히 포괄적인지, 아니면 특정
    정보를 보강하기 위한 추가 웹 검색이 필요한지를 판단한다.

    Args:
        state: 현재 에이전트의 상태. `analysis_result` 필드를 사용한다.

    Returns:
        `search_query` 필드가 LLM의 결정에 따라 업데이트된 에이전트 상태.
        분석 완료 시 "COMPLETE", 추가 검색 시 해당 검색어가 저장된다.
    """
    print("--- 다음 단계 결정 중 ---")

    parser = PydanticOutputParser(pydantic_object=StepDecision)

    chain = DECIDE_NEXT_STEP_PROMPT | LLM | parser

    decision = chain.invoke(
        {
            "analysis": state["analysis_result"],
            "format_instructions": parser.get_format_instructions(),
        }
    )

    if decision.decision == "COMPLETE":
        print("--- 결정: 분석 완료 ---")
        state["search_query"] = "COMPLETE"
    else:
        print(f"--- 결정: 추가 검색 필요 (검색어: {decision.query}) ---")
        state["search_query"] = decision.query

    return state


def refinement_search(state: AgentState) -> AgentState:
    """결정된 검색어로 추가 웹 검색을 수행하여 분석을 심화하는 노드

    `decide_next_step` 노드에서 추가 검색이 필요하다고 결정했을 경우, 해당
    검색어(`search_query`)를 사용하여 Tavily 웹 검색을 실행한다. 검색 결과는
    `refinement_searches` 리스트에 추가되며, 분석 루프 횟수(`refinement_cycles`)
    가 1 증가한다.

    Args:
        state: 현재 에이전트의 상태. `search_query` 필드를 사용한다.

    Returns:
        `refinement_searches`와 `refinement_cycles` 필드가 업데이트된
        에이전트 상태.
    """
    query = state["search_query"]
    print(f"--- 추가 검색 수행 중: {query} ---")

    state["refinement_cycles"] += 1

    search_result = search_web_with_tavily.invoke(query)
    state["refinement_searches"].append(search_result)

    print("--- 추가 검색 완료 ---")
    return state
