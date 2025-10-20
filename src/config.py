import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class AppConfig:
    """애플리케이션의 설정을 관리하는 데이터 클래스

    `frozen=True`로 설정되어 한 번 생성된 설정 객체는 변경할 수 없는
    불변(immutable) 객체이다. 모든 설정 값은 환경 변수나 기본값을 통해 초기화된다.

    Attributes:
        openai_api_key: OpenAI API 키.
        tavily_api_key: Tavily API 키.
        serpapi_api_key: SerpApi API 키.
        model_name: 에이전트가 사용할 LLM 모델의 이름.
        max_cycles: 심층 분석을 위해 실행할 최대 검색 루프 횟수.
        output_dir: 분석 결과물(보고서, 차트 등)이 저장될 디렉토리 이름.
    """

    openai_api_key: str = os.getenv("OPENAI_API_KEY")
    tavily_api_key: str = os.getenv("TAVILY_API_KEY")
    serpapi_api_key: str = os.getenv("SERPAPI_API_KEY")

    model_name: str = "gpt-4o-mini"
    max_cycles: int = 2

    output_dir: str = "output"

    def __post_init__(self):
        """객체 초기화 후 필수 API 키들이 모두 설정되었는지 확인한다.

        만약 필수 키 중 하나라도 설정되지 않았다면, `ValueError`를 발생시켜
        프로그램 실행을 중단시킨다.

        Raises:
            ValueError: 필수 환경 변수가 설정되지 않았을 경우 발생한다.
        """
        required_keys = [
            "openai_api_key",
            "tavily_api_key",
            "serpapi_api_key",
        ]
        missing_keys = [key for key in required_keys if not getattr(self, key)]
        if missing_keys:
            raise ValueError(
                f"오류: 다음 필수 환경 변수가 .env 파일에 설정되지 않았습니다: {', '.join(missing_keys)}"
            )


config = AppConfig()
