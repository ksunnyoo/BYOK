"""
logger.py
---------
각 요청의 결과(모델, 소요 시간, 토큰 수)를 콘솔에 출력하고 usage.log 파일에 기록합니다.
※ 개인 API 키는 절대 이 로그에 남기지 않습니다.
"""

import json
from datetime import datetime

LOG_PATH = "usage.log"


def log_result(result: dict, log_path: str = LOG_PATH) -> None:
    entry = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "provider": result["provider"],
        "elapsed_sec": result["elapsed_sec"],
        "tokens_in": result["tokens_in"],
        "tokens_out": result["tokens_out"],
        "error": result.get("error", False),
    }

    print(
        f"[{entry['provider'].upper()}] "
        f"{entry['elapsed_sec']}s | "
        f"입력토큰:{entry['tokens_in']} 출력토큰:{entry['tokens_out']}"
    )

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def load_history(log_path: str = LOG_PATH) -> list[dict]:
    """usage.log 파일을 읽어 리스트로 반환 (Streamlit 콘솔의 로그 패널용)."""
    try:
        with open(log_path, "r", encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    except FileNotFoundError:
        return []
