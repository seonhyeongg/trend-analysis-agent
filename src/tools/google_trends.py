from langchain_core.tools import tool
from pytrends.request import TrendReq
from pytrends.exceptions import ResponseError
import pandas as pd
from typing import List, Dict, Any
import time
import random


@tool
def get_interest_over_time(keyword: str) -> List[Dict[str, Any]]:
    """주어진 키워드에 대한 시간 경과에 따른 관심도 데이터를 가져온다.

    `pytrends` 라이브러리를 사용하여 Google Trends 데이터를 수집한다.
    호출 시마다 새로운 TrendReq 세션을 생성하여 사용한다.

    Google Trends API에서 발생할 수 있는 429 (Too Many Requests) 오류 발생 시
    최대 3회 재시도하며, 이후에도 실패하면 오류 메시지를 반환한다.

    Args:
        keyword: 분석할 키워드.

    Returns:
        시간 경과에 따른 관심도 데이터 리스트. 각 항목은 날짜와 관심도
        수치를 담은 딕셔너리이다. 데이터가 없거나 오류 발생 시,
        상황에 맞는 메시지 문자열을 반환한다.
    """
    max_retries = 3
    base_delay = 60
    pytrends = TrendReq(hl="ko-KR", tz=540)

    for attempt in range(max_retries):
        try:
            pytrends.build_payload(
                [keyword], cat=0, timeframe="today 5-y", geo="KR", gprop=""
            )
            df = pytrends.interest_over_time()

            if df.empty or keyword not in df.columns:
                return "No data"

            if "isPartial" in df.columns:
                df = df.drop(columns=["isPartial"])

            return df.reset_index().to_dict("records")

        except ResponseError as e:
            if e.response.status_code == 429:
                if attempt < max_retries - 1:
                    delay = base_delay * (2**attempt) + random.uniform(0, 1)
                    print(
                        f"Google Trends API 429 오류. {delay:.2f}초 후 재시도합니다... ({attempt + 1}/{max_retries})"
                    )
                    time.sleep(delay)
                else:
                    print(
                        f"Pytrends 조회 중 최대 재시도 횟수({max_retries})에 도달했습니다. 오류: {e}"
                    )
                    return "Google Trends API 요청 한도 초과로 데이터를 가져오는 데 실패했습니다."
            else:
                print(
                    f"Pytrends API 응답 오류 발생 (상태 코드: {e.response.status_code}): {e}"
                )
                return "Google Trends API 응답 오류로 데이터를 가져오는 데 실패했습니다."
        except Exception as e:
            print(f"Pytrends 조회 중 예상치 못한 오류 발생: {e}")
            return "Google Trends 데이터를 가져오는 데 실패했습니다."

    return "알 수 없는 오류로 Google Trends 데이터를 가져오지 못했습니다."