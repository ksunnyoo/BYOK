"""
providers.py
------------
Gemini / Groq / Ollama, 세 가지 무료 AI 모델을 호출하는 함수 모음.
각 함수는 동일한 형태의 결과(dict)를 반환하도록 통일했습니다.
"""

import os
import time
import requests
from dotenv import load_dotenv

# .env 파일에서 환경변수(키)를 불러옵니다.
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")


def _empty_result(provider: str, text: str) -> dict:
    """키가 없거나 오류가 났을 때 콘솔이 죽지 않도록 안전하게 반환하는 결과 형식."""
    return {
        "provider": provider,
        "text": text,
        "elapsed_sec": 0.0,
        "tokens_in": 0,
        "tokens_out": 0,
        "error": True,
    }


def call_gemini(prompt: str) -> dict:
    if not GEMINI_API_KEY or GEMINI_API_KEY.startswith("여기에"):
        return _empty_result("gemini", "⚠️ GEMINI_API_KEY가 .env에 설정되지 않았습니다.")

    try:
        import google.generativeai as genai

        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-2.0-flash")

        start = time.time()
        response = model.generate_content(prompt)
        elapsed = time.time() - start

        usage = response.usage_metadata
        return {
            "provider": "gemini",
            "text": response.text,
            "elapsed_sec": round(elapsed, 2),
            "tokens_in": usage.prompt_token_count,
            "tokens_out": usage.candidates_token_count,
            "error": False,
        }
    except Exception as e:
        return _empty_result("gemini", f"⚠️ Gemini 호출 중 오류: {e}")


def call_groq(prompt: str) -> dict:
    if not GROQ_API_KEY or GROQ_API_KEY.startswith("여기에"):
        return _empty_result("groq", "⚠️ GROQ_API_KEY가 .env에 설정되지 않았습니다.")

    try:
        from groq import Groq

        client = Groq(api_key=GROQ_API_KEY)

        start = time.time()
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
        )
        elapsed = time.time() - start

        usage = response.usage
        return {
            "provider": "groq",
            "text": response.choices[0].message.content,
            "elapsed_sec": round(elapsed, 2),
            "tokens_in": usage.prompt_tokens,
            "tokens_out": usage.completion_tokens,
            "error": False,
        }
    except Exception as e:
        return _empty_result("groq", f"⚠️ Groq 호출 중 오류: {e}")


def call_ollama(prompt: str, model: str = "llama3.2") -> dict:
    try:
        start = time.time()
        resp = requests.post(
            f"{OLLAMA_HOST}/api/generate",
            json={"model": model, "prompt": prompt, "stream": False},
            timeout=120,
        )
        elapsed = time.time() - start
        resp.raise_for_status()
        data = resp.json()

        return {
            "provider": "ollama",
            "text": data.get("response", ""),
            "elapsed_sec": round(elapsed, 2),
            "tokens_in": data.get("prompt_eval_count", 0),
            "tokens_out": data.get("eval_count", 0),
            "error": False,
        }
    except requests.exceptions.ConnectionError:
        return _empty_result(
            "ollama",
            "⚠️ Ollama에 연결할 수 없습니다. 'ollama serve'가 실행 중인지 확인하세요.",
        )
    except Exception as e:
        return _empty_result("ollama", f"⚠️ Ollama 호출 중 오류: {e}")
