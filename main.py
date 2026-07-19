"""
main.py
-------
터미널에서 바로 실행하는 가장 간단한 버전.
실행: python main.py
"""

from providers import call_gemini, call_groq, call_ollama
from router import route
from logger import log_result

DISPATCH = {
    "gemini": call_gemini,
    "groq": call_groq,
    "ollama": call_ollama,
}


def run(prompt: str, force: str | None = None) -> dict:
    provider = route(prompt, force)
    result = DISPATCH[provider](prompt)
    log_result(result)

    print("\n--- 응답 ---")
    print(result["text"])
    print()
    return result


if __name__ == "__main__":
    print("=== BYOK 무료 멀티모델 콘솔 (CLI) ===")
    print("종료하려면 Ctrl+C 또는 'exit' 입력\n")

    while True:
        user_input = input("질문을 입력하세요: ").strip()
        if user_input.lower() in ("exit", "quit"):
            break
        if not user_input:
            continue
        run(user_input)
