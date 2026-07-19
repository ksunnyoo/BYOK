# 🔑 BYOK 기반 AI 멀티모델 콘솔 (완전 무료)

Gemini + Groq + Ollama 세 가지 무료 AI 모델을 하나의 콘솔에서 사용하는 프로젝트입니다.
질문 내용에 따라 자동으로 적절한 모델을 골라 호출하고, 토큰 사용량과 로그를 보여줍니다.

**비용: 0원** (모두 무료 티어 또는 로컬 실행)

---

## 📋 준비물
- Python 3.10 이상
- 터미널(명령 프롬프트) 사용법 기본 지식
- 인터넷 연결 (Ollama 모델 다운로드 시에만 필요, 이후엔 오프라인 가능)

---

## 1단계. Python 설치 확인

터미널을 열고 아래 명령어를 입력합니다.

```bash
python3 --version
```

`Python 3.10.x` 처럼 버전이 나오면 OK입니다. 없다면 https://www.python.org 에서 설치하세요.

---

## 2단계. 프로젝트 파일 준비

이 대화에서 받은 파일들을 폴더 하나(`byok-free-console`)에 모아둡니다. 그 다음 터미널에서 그 폴더로 이동합니다.

```bash
cd byok-free-console
```

---

## 3단계. 가상환경 만들기 (선택이지만 강력 추천)

다른 프로젝트와 패키지가 섞이지 않도록 독립된 공간을 만듭니다.

```bash
python3 -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

터미널 앞에 `(venv)` 표시가 뜨면 성공입니다.

---

## 4단계. 필요한 패키지 설치

```bash
pip install -r requirements.txt
```

---

## 5단계. API 키 발급받기 (전부 무료, 카드 등록 불필요)

### 5-1. Gemini API 키
1. https://aistudio.google.com/apikey 접속
2. Google 계정으로 로그인
3. **"Create API Key"** 버튼 클릭
4. `AIza`로 시작하는 키가 생성됩니다 → 복사해두기

### 5-2. Groq API 키
1. https://console.groq.com/keys 접속
2. 계정 생성 또는 로그인
3. **"Create API Key"** 클릭
4. `gsk_`로 시작하는 키가 생성됩니다 → 복사해두기 (⚠️ 이 화면을 벗어나면 다시 볼 수 없으니 꼭 복사)

### 5-3. Ollama 설치 (키 필요 없음, 완전 로컬)

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh
```
Windows는 https://ollama.com 에서 설치 파일 다운로드.

설치 후, 사용할 모델을 다운로드합니다 (최초 1회, 용량 약 2GB):

```bash
ollama pull llama3.2
```

Ollama를 백그라운드에서 실행 상태로 둡니다:

```bash
ollama serve
```
(이미 실행 중이라는 메시지가 뜨면 정상입니다. 별도 터미널 창에 켜두세요.)

---

## 6단계. 키를 `.env` 파일에 안전하게 저장하기

⚠️ **가장 중요한 단계입니다.** 이 파일은 절대 GitHub에 올라가면 안 됩니다.

```bash
cp .env.example .env
```

생성된 `.env` 파일을 텍스트 에디터로 열어서, 5단계에서 복사해둔 키를 붙여넣습니다.

```
GEMINI_API_KEY=AIzaSy로_시작하는_실제_키
GROQ_API_KEY=gsk_로_시작하는_실제_키
OLLAMA_HOST=http://localhost:11434
```

저장 후 닫습니다.

---

## 7단계. 설정이 잘 됐는지 점검하기

```bash
python check_setup.py
```

`✅` 표시가 뜨면 정상입니다. `❌`가 있다면 해당 단계를 다시 확인하세요. (실제 키 값은 화면에 노출되지 않습니다.)

---

## 8단계. 실행하기

### 방법 A. 터미널에서 간단히 (CLI)
```bash
python main.py
```
질문을 입력하면 자동으로 적절한 모델이 선택되어 답변합니다.

### 방법 B. 브라우저 콘솔 (추천, 원본 이미지의 '콘솔' 화면과 동일한 형태)
```bash
streamlit run app.py
```
자동으로 브라우저가 열리며 `http://localhost:8501` 에서 채팅형 콘솔을 사용할 수 있습니다.
- 사이드바에서 자동 라우팅 / 직접 모델 선택 가능
- 화면 하단에서 최근 요청 로그, 토큰 사용량 확인 가능

---

## 9단계. GitHub에 안전하게 업로드하기

### 9-1. Git 초기화
```bash
git init
git add .
git status
```

`git status` 결과에 **`.env`가 절대 포함되어 있으면 안 됩니다.** (`.gitignore`가 이미 막아줍니다.) 목록에 `.env`가 보이면 즉시 중단하고 `.gitignore` 파일 내용을 다시 확인하세요.

### 9-2. 커밋 및 업로드
```bash
git commit -m "Initial commit: BYOK 무료 멀티모델 콘솔"
git branch -M main
git remote add origin https://github.com/사용자명/저장소이름.git
git push -u origin main
```

### 9-3. 업로드 후 최종 확인 (필수)
GitHub 저장소 페이지에서 파일 목록을 직접 확인해, `.env` 파일이 보이지 않는지 점검하세요. `.env.example`만 보여야 정상입니다.

만약 실수로 `.env`를 이미 커밋했다면:
1. 즉시 해당 API 키들을 재발급(기존 키 폐기) 받으세요.
2. `git rm --cached .env` 실행 후 다시 커밋/푸시하세요. (단, 이미 올라간 커밋 히스토리에는 남아있을 수 있어 키 재발급이 가장 확실한 방법입니다.)

---

## 📂 파일 구성
```
byok-free-console/
├── .env.example      # 키 입력 양식 (안전, GitHub에 올라가도 됨)
├── .gitignore         # .env를 Git에서 제외시키는 설정
├── requirements.txt    # 필요 패키지 목록
├── providers.py         # Gemini/Groq/Ollama 호출 함수
├── router.py             # 어떤 모델을 쓸지 결정하는 로직
├── logger.py              # 로그·토큰 사용량 기록
├── main.py                 # 터미널용 실행 파일
├── app.py                   # 브라우저 콘솔 (Streamlit)
└── check_setup.py            # 설정 점검 스크립트
```

---

## ❓ 자주 발생하는 문제

| 증상 | 원인 / 해결 |
|---|---|
| `GEMINI_API_KEY가 설정되지 않았습니다` | `.env` 파일에 실제 키를 넣었는지, 파일명이 정확히 `.env`인지 확인 |
| Ollama 연결 실패 | 터미널에서 `ollama serve`가 켜져 있는지 확인 |
| `ModuleNotFoundError` | `pip install -r requirements.txt`를 가상환경 활성화 상태에서 다시 실행 |
| Groq 요청이 너무 빨리 한도 초과 | 무료 티어는 분당 요청 수 제한이 있음, 잠시 후 재시도 |
