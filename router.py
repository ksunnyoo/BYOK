"""
router.py
---------
입력 내용을 보고 어떤 모델(Gemini / Groq / Ollama)에게 보낼지 결정합니다.
사용자가 직접 모델을 지정하면 그 지정을 최우선으로 따릅니다.
"""

CODE_KEYWORDS = ["코드", "디버그", "함수", "code", "debug", "python", "javascript", "에러"]
ANALYSIS_KEYWORDS = ["이미지", "표", "분석", "차트", "요약", "그래프"]


def route(prompt: str, force: str | None = None) -> str:
    """
    prompt: 사용자 입력
    force: "gemini" / "groq" / "ollama" 중 하나를 직접 지정하면 그대로 사용
    반환값: 선택된 프로바이더 이름
    """
    if force:
        return force

    lowered = prompt.lower()

    if any(keyword in lowered for keyword in CODE_KEYWORDS):
        return "groq"  # 코드/디버깅 관련 → 속도 빠른 Groq

    if any(keyword in lowered for keyword in ANALYSIS_KEYWORDS):
        return "gemini"  # 분석/이미지 관련 → 멀티모달 Gemini

    return "ollama"  # 그 외 일반 질문 → 로컬 무료 Ollama
