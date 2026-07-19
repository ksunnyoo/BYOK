"""
app.py
------
브라우저에서 보는 BYOK 멀티모델 콘솔 (Streamlit).
실행: streamlit run app.py
"""

import streamlit as st
from providers import call_gemini, call_groq, call_ollama
from router import route
from logger import log_result, load_history

st.set_page_config(page_title="BYOK 무료 멀티모델 콘솔", page_icon="🔑", layout="wide")

DISPATCH = {
    "gemini": call_gemini,
    "groq": call_groq,
    "ollama": call_ollama,
}
PROVIDER_LABEL = {
    "gemini": "🟢 Gemini",
    "groq": "🟠 Groq",
    "ollama": "🔵 Ollama (로컬)",
}

st.title("🔑 BYOK 기반 AI 멀티모델 콘솔")
st.caption("Gemini + Groq + Ollama · 전부 무료 티어 / 로컬 실행 · 개인 API 키는 서버에 저장되지 않습니다.")

# ── 사이드바: 모델 선택 ──────────────────────────
with st.sidebar:
    st.header("⚙️ 설정")
    mode = st.radio(
        "모델 선택 방식",
        ["자동 라우팅", "직접 선택"],
        help="자동 라우팅: 질문 내용에 따라 알아서 모델을 고릅니다.",
    )
    forced_model = None
    if mode == "직접 선택":
        forced_model = st.selectbox(
            "사용할 모델",
            options=["gemini", "groq", "ollama"],
            format_func=lambda x: PROVIDER_LABEL[x],
        )

    st.divider()
    st.subheader("📊 누적 사용량")
    history = load_history()
    total_in = sum(h["tokens_in"] for h in history)
    total_out = sum(h["tokens_out"] for h in history)
    col1, col2 = st.columns(2)
    col1.metric("입력 토큰", total_in)
    col2.metric("출력 토큰", total_out)

# ── 메인: 채팅 ──────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if "meta" in msg:
            st.caption(msg["meta"])

user_input = st.chat_input("질문을 입력하세요")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    provider = route(user_input, forced_model)
    with st.chat_message("assistant"):
        with st.spinner(f"{PROVIDER_LABEL[provider]} 호출 중..."):
            result = DISPATCH[provider](user_input)
            log_result(result)

        st.write(result["text"])
        meta = (
            f"{PROVIDER_LABEL[result['provider']]} · "
            f"{result['elapsed_sec']}s · "
            f"입력 {result['tokens_in']} / 출력 {result['tokens_out']} 토큰"
        )
        st.caption(meta)

    st.session_state.messages.append(
        {"role": "assistant", "content": result["text"], "meta": meta}
    )
    st.rerun()

# ── 하단: 최근 요청 로그 테이블 ──────────────────
st.divider()
st.subheader("🧾 최근 요청 로그")
if history:
    st.dataframe(list(reversed(history[-10:])), use_container_width=True)
else:
    st.info("아직 요청 기록이 없습니다.")
