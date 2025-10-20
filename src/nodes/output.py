import os
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from ..state import AgentState
from ..config import config
from ..prompts import GENERATE_REPORT_PROMPT
from ..tools.visualizer import create_image_chart
from ..utils import create_dynamic_filename

LLM = ChatOpenAI(model=config.model_name, temperature=0)


def visualize_data(state: AgentState) -> AgentState:
    """트렌드 데이터를 차트로 시각화하고 이미지 파일로 저장하는 노드

    수집된 Google Trends 데이터를 `create_image_chart` 도구에 전달하여
    시계열 차트를 생성한다. 생성된 차트 이미지의 파일 경로는 상태의
    `chart_filepath` 필드에 저장된다.

    Args:
        state: 현재 에이전트의 상태. `trend_data`와 `keywords` 필드를 사용한다.

    Returns:
        `chart_filepath` 필드에 생성된 차트 파일 경로가 추가된
        업데이트된 에이전트 상태.
    """
    print("--- 트렌드 데이터 시각화 중 ---")
    chart_path = create_image_chart(state["trend_data"], state["keywords"])
    state["chart_filepath"] = chart_path
    return state


def generate_report(state: AgentState) -> AgentState:
    """최종 분석 결과와 차트를 바탕으로 사용자 보고서를 생성하는 노드

    LLM을 사용하여, `analysis_result`의 텍스트 분석 내용과 `chart_filepath`의
    시각 자료를 통합하여 비전문가도 쉽게 이해할 수 있는 잘 구조화된
    Markdown 형식의 최종 보고서를 생성한다.

    Args:
        state: 현재 에이전트의 상태. `keywords`, `analysis_result`,
               `chart_filepath` 필드를 사용한다.

    Returns:
        `final_report` 필드에 생성된 보고서 내용이 추가된 업데이트된
        에이전트 상태.
    """
    print("--- 최종 보고서 생성 중 ---")

    chart_info = ""
    if state.get("chart_filepath"):
        chart_info = f"\n## Trend Visualization\n![Trend Analysis Chart]({state['chart_filepath']})\n"

    chain = GENERATE_REPORT_PROMPT | LLM | StrOutputParser()
    report = chain.invoke(
        {
            "keywords": state["keywords"],
            "analysis": state["analysis_result"],
            "chart_info": chart_info,
        }
    )

    state["final_report"] = report
    print("--- 보고서 생성 완료 ---")
    return state


def save_report_to_file(state: AgentState) -> AgentState:
    """생성된 보고서를 Markdown 파일로 저장하는 노드

    `final_report`에 담긴 내용을 `output` 디렉토리에 저장한다. 파일명은
    분석한 키워드와 현재 시간을 조합하여 동적으로 생성된다.

    Args:
        state: 현재 에이전트의 상태. `final_report`와 `keywords` 필드를 사용한다.

    Returns:
        `report_filepath` 필드에 저장된 보고서의 전체 파일 경로가 추가된
        업데이트된 에이전트 상태.
    """
    print("--- 보고서 파일 저장 중 ---")

    report_content = state["final_report"]
    keywords = state["keywords"]

    filename = create_dynamic_filename("report", "md", keywords)

    os.makedirs(config.output_dir, exist_ok=True)

    filepath = os.path.join(config.output_dir, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report_content)

    state["report_filepath"] = filepath
    print(f"--- 보고서 저장 완료: {filepath} ---")
    return state
