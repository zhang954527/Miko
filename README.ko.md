<div align="center">
  <img src="static/logo-mochi.png" alt="Miko" width="92" />
  <h1>Miko</h1>
  <p><strong>항상 대기하며 기다림 없는 개인 올라운드 AI 에이전트 —— 여러 기기의 네이티브 AI CLI를 하나로 오케스트레이션</strong></p>
  <p>
    <a href="README.md">English</a> ·
    <a href="README.zh-CN.md">简体中文</a> ·
    <a href="README.ja.md">日本語</a> ·
    <strong>한국어</strong> ·
    <a href="worker/README.md">Worker 가이드</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.9+-3776ab?logo=python&logoColor=white" alt="Python 3.9+" />
    <img src="https://img.shields.io/badge/License-MIT-22c55e" alt="MIT License" />
    <img src="https://img.shields.io/badge/UI_언어-8개_언어_지원_(EN|ZH|JA|KO|FR|PT|ES|DE)-6366f1" alt="8 UI Languages" />
    <img src="https://img.shields.io/badge/Local--First-SQLite%20%2B%20제로_텔레메트리-0ea5e9" alt="Local First" />
  </p>
</div>

---

## 핵심 아키텍처: 전이중 듀얼 루프(Full-Duplex Dual-Loop)

기존 AI 코딩 도구는 에이전트가 응답을 마칠 때까지 입력창이 막혀 **기다려야 하는 문제**가 있습니다. **Miko는 '즉각 대화(System-1)'와 '비동기 병렬 실행(System-2)'을 완전히 분리한 전이중 듀얼 루프 아키텍처로 흐름이 끊기지 않는 경험을 제공합니다.**

<p align="center">
  <img src="docs/assets/miko-dual-loop-architecture.svg" alt="Miko Full-Duplex Dual-Loop Architecture" width="100%" />
</p>

### 실시간 대화 및 5-레인 인텐트 라우팅 메커니즘

1. **Loop 1 — System-1 초고속 프론트데스크 (첫 토큰 `< 1초`, 도구 호출 0회)**
   - 실행 중인 작업, 최근 완료 요약, 고정 세션, 연결된 Worker CLI, 공유 메모리 Wiki 인덱스를 담은 `<dot_world_state>` 스냅샷을 메모리에서 약 2ms 만에 읽습니다.
   - 무거운 도구를 호출하지 않고 즉시 자연스러운 답변을 스트리밍하며(`전송됨 → 읽음 → 입력 중 → 스트림` 메신저 리듬), 입력창은 **항상 논블로킹** 상태를 유지해 언제든 추가 질문이나 방향 전환이 가능합니다.
2. **결정론적 5-레인 인텐트 라우터 (`<dot_action>`)**
   - **`direct_reply`** — 일상 대화, 지식 Q&A, 진행 상황 확인은 Loop 1에서 즉시 완료됩니다.
   - **`spawn_bg_job`** — 날씨·일정 확인 등 가벼운 읽기 전용 조회는 백그라운드 워커가 조용히 처리한 뒤 핵심 결과 카드를 메인 채팅으로 돌려보냅니다.
   - **`dispatch_session`** — 코딩, 디버깅, 코드 리뷰, 심층 리서치는 독립 세션과 **자동 Git Worktree** 및 통합 TODO를 생성하며, **사용자의 원문 입력과 이미지를 재작성 없이 그대로 전달**합니다.
   - **`continue_session`** — 기존 또는 고정된 세션의 전체 히스토리, 작업 디렉터리, Worktree 컨텍스트를 그대로 이어서 실행합니다.
   - **`steer / cancel`** — 실행 중인 백그라운드 작업에 실시간 조건 추가, 방향 수정 또는 즉시 중단 신호를 보냅니다.
3. **Loop 2 — System-2 비동기 병렬 실행 평면 & 실시간 리턴 버스**
   - **LocalWorker**와 원격 **Worker 노드**(`pa_worker.py`)에 걸쳐 최대 24개 CLI 턴을 병렬 스케줄링합니다.
   - 작업이 끝나면 WebSocket + SQLite WAL 리턴 버스를 통해 요약 카드를 전달하고, 하단 **작업 수신함**(다중 기기 실시간 읽음/안 읽음 동기화)과 System-1 월드 상태를 즉시 갱신합니다.

---

## 주요 강점

- **기다림 없는 실시간 대화** — 작업이 돌아가는 중에도 입력창이 절대 막히지 않으며, 백그라운드 자동 분배·병렬 실행·완료 보고가 매끄럽게 이어집니다.
- **네이티브 하네스 최적성 철학: 자체 하네스 없음 · 무주입 · CLI 직접 연동** — 각 프런티어 모델은 함께 학습된 공식 네이티브 하네스 안에서 가장 뛰어난 성능을 발휘합니다. Miko는 **별도의 커스텀 에이전트 하네스를 덧씌우거나 침습적 프롬프트·도구 스키마를 주입하지 않고**, 공식 **Claude Code**, **OpenAI Codex**, **Antigravity / Gemini** 및 커스텀 프록시를 **네이티브 CLI 계층 그대로 직접 연결**해 도구 체인·추론 품질·MCP·Hooks·Skills·권한 정책과 **터미널 양방향 히스토리 동기화**를 100% 보존합니다.
- **간결하고 직관적인 UI와 부드러운 60fps 애니메이션** — 학습 비용 없이 빠르고 쾌적하게 쓸 수 있는 미니멀 인터페이스(원클릭 집중 사이드바 접기, 방해 없는 플로팅 수신함, 모바일 좌측 엣지 스와이프 제스처, 다크/라이트/크림 3종 테마)와 60fps 미세 애니메이션(부드러운 스트리밍, 전송/읽음 체크 전환, 수신함 퇴장 모션, 앵커 고정 무점프 히스토리 스크롤)을 PC와 모바일 모두에서 제공합니다.
- **8개 UI 언어 기본 지원** — **English, 简体中文, 日本語, 한국어, Français, Português, Español, Deutsch** 총 **8개 언어**를 새로고침 없이 실시간 전환할 수 있습니다.
- **구독형 프로액티브 레이더** — arXiv 논문, GitHub 저장소, Hacker News, 관심 주제를 구독하면 원문과 코드를 깊게 읽고 핵심 3줄 요약을 능동적으로 푸시합니다.
- **진정한 개인 올라운드 에이전트** — 코딩, 자동 Git Worktree 격리, 라인 단위 Diff 리뷰, GitHub/GitLab/Linear/Jira 이슈 연동, 통합 TODO, 다중 머신 자동화(MacBook + Linux + GPU 서버), 모바일 PWA를 하나로 통합했습니다.
- **CLI 간 통합 장기 메모리 (Compiled Wiki)** — `SessionStart` Hook과 정기 큐레이터로 선호도와 의사결정을 Markdown Wiki에 자동 축적해 CLI를 바꿔도 맥락이 이어집니다.
- **로컬 퍼스트 & 프라이버시 우선** — 개인 PC나 프라이빗 서버에서 완전 셀프 호스팅. SQLite WAL, PBKDF2 + `HttpOnly` 인증, 아웃바운드 전용 Worker WebSocket(명령 허용목록 + 감사 로그), 제로 텔레메트리.

---

## Miko vs. Orca 비교

[Orca](https://github.com/stablyai/orca)는 병렬 Git Worktree 코딩에 특화된 데스크톱 ADE입니다. **Miko는 '코딩 전용 IDE'를 넘어 '24×7 개인 올라운드 에이전트 허브'를 지향합니다:**

| 항목 | **Miko** | **Orca (`stablyai/orca`)** |
| :--- | :--- | :--- |
| **핵심 포지션** | **24×7 개인 올라운드 에이전트** (즉각 대화 + 코딩 + 리서치 + 레이더 + 통합 TODO + 크로스 머신) | **코딩 중심 데스크톱 ADE** (다중 Worktree 코딩 환경) |
| **인터랙션 모델** | **전이중 듀얼 루프**: 언제든 즉시 응답, 5-레인 분배, 작업 수신함 및 원클릭 세션 승격 | Worktree 단위 턴 기반 터미널 워크스페이스 |
| **UI 및 크로스 디바이스** | **경량 Python Hub** 하나로 60fps Web/PWA(**8개 언어**) 제공 + 무의존성 `pa_worker.py` | 무거운 Electron 데스크톱 앱 중심 |
| **능동 인텔리전스** | **내장 레이더**가 논문/오픈소스를 자동 정독 후 먼저 요약 보고 | 수동 프롬프트 기반 실행 중심 |
| **CLI 통합 메모리** | **Compiled Wiki**를 모든 CLI에서 Hook으로 자동 공유 | Worktree / 세션별 컨텍스트 격리 |
| **네이티브 터미널 동기화** | 로컬·원격 터미널 CLI 히스토리와 **실시간 양방향 동기화** | 앱 내부 세션 중심 |
| **Worktree 및 리뷰** | 자동 Git Worktree 격리, 분할 파일 탐색기, 라인 단위 Diff 리뷰 및 이슈 연동 내장 | Git Worktree 격리 및 Diff 코멘트 내장 |

---

## 빠른 시작

### 방법 1: AI 에이전트로 원커맨드 자동 설치·배포 (추천)

이미 **Claude Code**, **Codex**, **Antigravity**를 쓰고 계신다면 아래 한 줄을 터미널에 붙여넣기만 하세요(`claude` 대신 `codex`나 `agy` 사용 가능). 클론부터 환경 구성, 실행, 오류 자동 해결 및 접속 검증까지 한 번에 끝내줍니다:

```bash
claude "https://github.com/zhang954527/Miko.git 를 ~/Miko 에 클론하고 Python 3.10+ 가상환경(.venv)을 만들어 requirements.txt 를 설치해줘. 이 머신에 설치된 코딩 CLI(claude, codex, agy 등)를 확인한 뒤 Miko Hub 를 백그라운드로 실행하고(기본 127.0.0.1:14500, 사용 중이면 빈 포트 자동 선택, 필요 시 systemd/LaunchAgent 설정) HTTP 200 응답까지 검증해줘. 설치나 실행 중 오류가 나면 자동으로 해결하고, 바로 열 수 있는 주소와 감지된 CLI 목록을 알려줘."
```

Cursor, Windsurf 등 AI 코딩 에디터 채팅창에 그대로 붙여넣어도 됩니다:

```text
이 머신에 Miko(https://github.com/zhang954527/Miko.git)를 바로 사용할 수 있는 상태까지 설치·배포해줘:
1. ~/Miko 에 저장소를 클론(이미 있으면 업데이트).
2. Python 3.10+ 가상환경(.venv) 생성 후 requirements.txt 설치.
3. 사용 가능한 코딩 CLI(claude, codex, agy 등) 자동 감지 및 보고.
4. Miko Hub 를 127.0.0.1:14500 에서 백그라운드 실행하고 HTTP 200 검증.
5. 환경·의존성 오류가 발생하면 자동 수정한 뒤 브라우저에서 열 수 있는 URL을 알려줘.
```

### 방법 2: 수동 설치 및 실행

```bash
git clone https://github.com/zhang954527/Miko.git
cd Miko
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Miko Hub 실행 (기본 주소: http://127.0.0.1:14500)
python3 server.py
```

브라우저에서 `http://127.0.0.1:14500`에 접속하면 첫 실행 시 **초기 비밀번호 설정 화면**이 나타나며 바로 시작할 수 있습니다. MacBook이나 원격 서버를 Worker 노드로 연결하는 방법은 [worker/README.md](worker/README.md)를 참고하세요.

---

## 라이선스

[MIT](LICENSE)
