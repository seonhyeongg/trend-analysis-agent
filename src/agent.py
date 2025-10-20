from langgraph.graph import StateGraph, END
from .state import AgentState
from .config import config
from .nodes import (
    fetch_data,
    identify_relationship,
    summarize_data,
    analyze_data,
    decide_next_step,
    refinement_search,
    visualize_data,
    generate_report,
    save_report_to_file,
)


def should_continue(state: AgentState) -> str:
    """심층 분석 루프를 계속할지, 아니면 종료할지를 결정하는 조건부 엣지

    `decide_next_step` 노드의 결과(`search_query`)가 "COMPLETE"이거나,
    최대 재검색 횟수(`max_cycles`)에 도달하면 루프를 종료하고 다음 단계로
    넘어가도록 "end"를 반환한다. 그렇지 않으면 "continue"를 반환하여
    `refinement_search` 노드를 다시 실행한다.

    Args:
        state: 현재 에이전트의 상태.

    Returns:
        "continue" 또는 "end" 문자열을 반환하여 다음 실행할 노드를 결정한다.
    """
    if state["search_query"] == "COMPLETE":
        return "end"
    if state.get("refinement_cycles", 0) >= config.max_cycles:
        print("--- 최대 재검색 횟수에 도달하여 분석을 종료합니다. ---")
        return "end"
    return "continue"


def create_agent_graph():
    """트렌드 분석 에이전트의 전체 작업 흐름을 정의하고 컴파일한다.

    LangGraph의 `StateGraph`를 사용하여 데이터 수집, 분석, 심층 분석,
    보고서 생성에 이르는 전체 과정을 노드와 엣지로 연결한다. 특히,
    `decide_next_step` 노드 이후에는 `should_continue` 조건부 엣지를 두어
    분석을 심화하거나(루프), 최종 보고서 생성으로 넘어가도록 제어한다.

    Returns:
        컴파일된 LangGraph 애플리케이션 (`CompiledGraph` 객체).
    """
    graph = StateGraph(AgentState)

    graph.add_node("fetch_data", fetch_data)
    graph.add_node("identify_relationship", identify_relationship)
    graph.add_node("summarize_data", summarize_data)
    graph.add_node("analyze_data", analyze_data)
    graph.add_node("decide_next_step", decide_next_step)
    graph.add_node("refinement_search", refinement_search)
    graph.add_node("visualize_data", visualize_data)
    graph.add_node("generate_report", generate_report)
    graph.add_node("save_report_to_file", save_report_to_file)

    graph.set_entry_point("fetch_data")
    graph.add_edge("fetch_data", "identify_relationship")
    graph.add_edge("identify_relationship", "summarize_data")
    graph.add_edge("summarize_data", "analyze_data")
    graph.add_edge("analyze_data", "decide_next_step")

    graph.add_conditional_edges(
        "decide_next_step",
        should_continue,
        {
            "continue": "refinement_search",
            "end": "visualize_data",
        },
    )

    graph.add_edge("refinement_search", "analyze_data")
    graph.add_edge("visualize_data", "generate_report")
    graph.add_edge("generate_report", "save_report_to_file")
    graph.add_edge("save_report_to_file", END)

    return graph.compile()


app = create_agent_graph()
