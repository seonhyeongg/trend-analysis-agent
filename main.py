import os
from src.config import config
from src.agent import app


def main():
    """트렌드 분석 에이전트의 메인 실행 함수

    애플리케이션의 주 진입점(entry point) 역할을 한다.
    사용자로부터 분석할 키워드를 입력받아 LangGraph로 구현된 에이전트를
    실행하고, 분석이 완료되면 최종 결과물(보고서 및 차트)의 파일 경로를
    출력한다. 사용자가 'exit'을 입력할 때까지 이 과정은 반복된다.
    """
    os.makedirs(config.output_dir, exist_ok=True)

    print("Trend Analysis Agent")
    print("------------------------------")

    while True:
        keyword_input = input(
            "분석할 키워드를 ,로 구분하여 입력하세요 (종료하려면 'exit' 입력): "
        )
        if keyword_input.lower() == "exit":
            break
        if not keyword_input:
            continue

        keywords = [keyword.strip() for keyword in keyword_input.split(",")]

        try:
            final_state = app.invoke({"keywords": keywords})

            report_path = final_state.get(
                "report_filepath", "보고서가 생성되지 않았습니다."
            )
            chart_path = final_state.get(
                "chart_filepath", "차트가 생성되지 않았습니다."
            )

            print("\n--- 분석 완료 ---")
            print(f"보고서 파일: {report_path}")
            if chart_path:
                print(f"차트 파일: {chart_path}")
            print("------------------\n")

        except Exception as e:
            print(f"\n에이전트 실행 중 오류가 발생했습니다: {e}")
            print("API 키가 유효한지, 인터넷 연결이 정상적인지 확인해주세요.\n")


if __name__ == "__main__":
    main()
