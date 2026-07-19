"""
check_setup.py
---------------
.env 설정이 잘 되어 있는지 점검하는 스크립트.
실제 키 값은 절대 출력하지 않고, "설정됨/안 됨"만 알려줍니다.
실행: python check_setup.py
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()


def check(name: str, value: str | None) -> None:
    if value and not value.startswith("여기에"):
        masked = value[:4] + "..." + value[-2:] if len(value) > 8 else "****"
        print(f"✅ {name}: 설정됨 ({masked})")
    else:
        print(f"❌ {name}: 설정되지 않음 (.env 파일을 확인하세요)")


def check_ollama() -> None:
    host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    try:
        resp = requests.get(f"{host}/api/tags", timeout=3)
        if resp.status_code == 200:
            models = [m["name"] for m in resp.json().get("models", [])]
            print(f"✅ Ollama: 연결됨 (설치된 모델: {models or '없음, ollama pull 필요'})")
        else:
            print("❌ Ollama: 응답이 정상이 아닙니다.")
    except Exception:
        print("❌ Ollama: 연결 실패 (터미널에서 'ollama serve' 실행 필요)")


if __name__ == "__main__":
    print("=== BYOK 콘솔 환경 점검 ===\n")
    check("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY"))
    check("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))
    check_ollama()
    print("\n점검 완료. ❌ 항목이 있다면 README.md의 해당 단계를 다시 확인하세요.")
