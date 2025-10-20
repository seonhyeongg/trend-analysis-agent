from datetime import datetime


def create_dynamic_filename(base_name: str, extension: str, keywords: list) -> str:
    """키워드와 타임스탬프를 기반으로 동적인 파일명을 생성한다.

    Args:
        base_name: 파일명의 기본이 되는 이름 (e.g., 'report', 'chart').
        extension: 파일 확장자 (e.g., 'md', 'png').
        keywords: 파일명에 포함될 키워드 리스트.

    Returns:
        생성된 전체 파일명 (e.g., 'report_keyword1_keyword2_20251020_123000.md').
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    keyword_str = "_".join(kw.replace(" ", "_") for kw in keywords)
    return f"{base_name}_{keyword_str}_{timestamp}.{extension}"
