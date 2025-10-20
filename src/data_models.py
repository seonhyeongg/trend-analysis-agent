from pydantic import BaseModel, Field
from typing import Literal


class StepDecision(BaseModel):
    """LLM의 다음 행동 단계를 결정하기 위한 데이터 구조

    이 Pydantic 모델은 `decide_next_step` 노드에서 LLM의 출력을 구조화하는 데
    사용된다. LLM은 분석 결과를 바탕으로 분석을 완료할지, 아니면 추가적인
    정보를 얻기 위해 웹 검색을 수행할지를 결정한다.

    Attributes:
        decision: LLM이 내린 결정. "COMPLETE" 또는 "SEARCH" 중 하나이다.
        query: `decision`이 "SEARCH"일 경우, 웹 검색에 사용할 검색어.
    """

    decision: Literal["COMPLETE", "SEARCH"] = Field(
        description="The decision on the next step."
    )
    query: str | None = Field(
        None, description="The search query to use if the decision is 'SEARCH'."
    )
