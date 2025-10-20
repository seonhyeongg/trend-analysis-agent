from langchain_core.prompts import ChatPromptTemplate

# 키워드 간의 관계를 분석하기 위한 프롬프트
IDENTIFY_RELATIONSHIP_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a helpful AI assistant.
Your task is to analyze the relationship between a list of keywords.
Please write all output in Korean.""",
        ),
        (
            "user",
            """
    Please analyze the relationship between the following keywords: {keywords}.

    Categorize their relationship into one of the following:
    - **Competitors:** The keywords are competing products, companies, or concepts (e.g., "iPhone vs. Android").
    - **Related Concepts:** The keywords belong to the same topic or ecosystem (e.g., "Bitcoin" and "Blockchain").
    - **Unrelated:** The keywords have no direct or significant relationship.

    Provide a brief, one-sentence explanation for your categorization.
    """,
        ),
    ]
)

# 데이터 종합 및 비교 분석을 위한 프롬프트
ANALYZE_DATA_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a professional data analyst.
Your task is to conduct a comparative analysis of the provided keywords, keeping in mind their relationship.
Please write all output in Korean.""",
        ),
        (
            "user",
            """
    Please perform a comparative analysis for the keywords: {keywords}.

    First, here is the relationship between the keywords:
    **{relationship}**

    With this relationship in mind, analyze the following primary data for each keyword:
    {formatted_data}
    
    {refinement_info}

    Your comparative analysis should be guided by the relationship:
    - If they are **Competitors**, focus on market share, relative strengths/weaknesses, and public sentiment in a competitive context.
    - If they are **Related Concepts**, explain how they influence each other and their combined trend.
    - If they are **Unrelated**, compare their relative public interest and impact in their respective domains.

    Structure your analysis to cover:
    1.  **Trend Patterns:** Compare popularity, growth, and volatility based on the identified relationship.
    2.  **Media Coverage & Public Sentiment:** Compare media presence and public opinion, explaining any differences.
    3.  **Synthesis & Conclusion:** Provide a comprehensive conclusion that summarizes the comparison, explaining the 'why' behind the trends, guided by the keyword relationship.
    """,
        ),
    ]
)

# 다음 행동(분석 완료 또는 추가 검색)을 결정하기 위한 프롬프트
DECIDE_NEXT_STEP_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a helpful AI assistant.
Your task is to decide the next step in a trend analysis process.
You must format your output as a JSON object that adheres to the provided JSON schema.""",
        ),
        (
            "user",
            """
    Given the following analysis, is it complete and comprehensive, or would it benefit from a specific, targeted web search to clarify a point or add more detail?

    Analysis:
    {analysis}

    {format_instructions}
    """,
        ),
    ]
)

# 최종 분석 보고서 생성을 위한 프롬프트
GENERATE_REPORT_PROMPT = ChatPromptTemplate.from_template(
    """
    Based on the following comparative analysis for the keywords {keywords}, please generate a clean, well-structured final report in Markdown format. Please write the report in Korean.
    
    {chart_info}

    The report should be easy for a non-technical audience to read and must include:
    - A clear title for the comparative analysis.
    - An executive summary of the key findings from the comparison.
    - A detailed comparison section covering:
        - Trend Popularity and Growth Comparison.
        - Media Coverage and Key Events Comparison.
        - Public Sentiment Comparison.
    - A final conclusion that provides a potential future outlook for the keywords.

    Comparative Analysis:
    {analysis}
    """
)

# 수집된 데이터를 간결하게 요약하기 위한 프롬프트
SUMMARIZE_DATA_PROMPT = ChatPromptTemplate.from_template(
    """
    Please summarize the following collected data for the keyword '{keyword}'. Please write the summary in Korean.
    Focus on the key events, public sentiment, and main discussion points. 
    Keep the summary concise and under 200 words.

    Collected Data:
    {data_to_summarize}
    """
)