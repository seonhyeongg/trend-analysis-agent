# Trend Analysis Agent

LangGraph와 다양한 검색 도구를 활용하여, 특정 키워드에 대한 트렌드를 자동으로 분석하고 리포트를 생성하는 에이전트 프로젝트입니다.

## 📌 주요 기능

- **다중 소스 데이터 수집**: Google Trends, Google News, 웹 검색(Tavily) 등 여러 소스에서 실시간 데이터를 수집합니다.
- **AI 기반 심층 분석**: LLM을 사용하여 키워드 간의 관계(경쟁, 연관 등)를 정의하고, 수집된 데이터를 바탕으로 종합적인 비교 분석을 수행합니다.
- **자동 심화 및 반복**: 분석 결과가 충분하지 않다고 판단되면, 에이전트가 스스로 추가 검색어를 생성하여 분석을 심화하는 반복 루프를 실행합니다.
- **시각화 및 리포트 자동 생성**: 분석된 트렌드 데이터를 시계열 차트로 시각화하고, 전체 분석 내용을 담은 Markdown 형식의 최종 보고서를 자동으로 생성합니다.

## ✨ LangGraph 구조

이 에이전트는 LangGraph 라이브러리를 기반으로 한 상태 머신(State Machine)으로 작동하며, 각 기능은 독립적인 노드(Node)로 구현되어 있습니다.

```mermaid
graph TD
    A["fetch_data <br> (초기 데이터 수집)"] --> B("identify_relationship <br> (키워드 관계 분석)");
    B --> C("summarize_data <br> (데이터 요약)");
    C --> D("analyze_data <br> (종합 분석)");
    D --> E{"decide_next_step <br> (추가 검색 결정)"};
    E -- continue --> F["refinement_search <br> (추가 정보 검색)"];
    F --> D;
    E -- end --> G["visualize_data <br> (차트 시각화)"];
    G --> H("generate_report <br> (보고서 생성)");
    H --> I("save_report_to_file <br> (파일로 저장)");
    I --> J([END]);
```

## 🚀 실행 방법

1.  **레포지토리 클론 및 디렉토리 이동**

    ```bash
    git clone git@github.com:seonhyeongg/trend-analysis-agent.git
    cd trend-analysis-agent
    ```

2.  **가상환경 설정 및 라이브러리 설치**

    ```bash
    # 가상환경 생성
    uv sync
    # 가상환경 활성화
    source .venv/bin/activate
    # uv를 사용하여 라이브러리 설치
    ```

3.  **.env 파일 설정**
    `.env.example` 파일을 복사하여 `.env` 파일을 생성하고, 아래의 API 키를 입력합니다.

    ```env
    OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
    TAVILY_API_KEY="YOUR_TAVILY_API_KEY"
    SERPAPI_API_KEY="YOUR_SERPAPI_API_KEY"
    ```

4.  **에이전트 실행**
    ```bash
    python main.py
    ```
    이후 터미널의 안내에 따라 분석할 키워드를 입력합니다.

## 📂 프로젝트 구조

```
Trend-Analysis-Agent/
├── .env                          # API 키 등 환경 변수 설정
├── main.py                       # 에이전트 실행 진입점
├── pyproject.toml                # 프로젝트 의존성 및 설정
├── README.md
└── src/
    ├── agent.py                  # LangGraph 기반 에이전트 워크플로우 정의
    ├── config.py                 # 애플리케이션 설정 관리
    ├── data_models.py            # Pydantic 데이터 모델 정의
    ├── prompts.py                # LLM에 사용될 프롬프트 템플릿
    ├── state.py                  # 에이전트 상태(AgentState) 정의
    ├── utils.py                  # 유틸리티 함수
    ├── nodes/                    # 에이전트의 각 기능 노드
    │   ├── analysis.py           # 데이터 분석 및 요약
    │   ├── collection.py         # 데이터 수집
    │   ├── decision.py           # 다음 행동 결정 및 심화 검색
    │   └── output.py             # 시각화 및 보고서 생성/저장
    └── tools/                    # 외부 서비스 연동 도구
        ├── google_news_search.py
        ├── google_trends.py
        ├── tavily_search.py
        └── visualizer.py
```
