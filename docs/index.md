---
title: 주간 Claude 스킬 추천
---

매주 월요일 오전 10:30(한국 시간)에 새로 나온 Claude Code 스킬·플러그인 중 **많이 쓰이는 순서로 10개**를 골라 올립니다.

## 이번 주 추천

[2026-12-07 주 추천 보기](weekly/2026-12-07.html)

1. rust-anything — 기존 앱을 Rust로 한 조각씩 옮기고, 매 단계마다 원본과 결과가 같은지 확인해 주는 스킬이에요.
2. fast-anything — 앱 전체를 다시 쓰지 않고, 느린 5% 부분만 찾아 Rust로 바꿔 빠르게 만들어 주는 플러그인이에요.
3. opengame — AI로 게임을 만들어 주는 스킬과 게임 스튜디오 모음이에요. 게임 제작 흐름을 안내해 줘요.
4. 100x-engineer-skill — 프롬프트를 검증된 코드로 바꿔 주는 개발 스킬 묶음이에요. /100x, /100x-solo, /100x-overnight 같은 여러 모드가 있어요.
5. inference-optimisation-skill — 내 컴퓨터에서 돌리는 LLM의 응답 속도를 단계적으로 끌어올리는 방법을 알려 주는 스킬이에요.
6. clipy — 화면을 녹화하고 말로 설명하면 Claude가 영상을 보고(/watch) 이해하는 플러그인이에요.
7. sprite-stacking — 도트 그림 4방향을 올려 쌓아 빙글빙글 돌려 볼 수 있는 가짜 3D 스프라이트를 만들어 주는 스킬이에요.
8. line-art-animation — 잉크로 그린 듯한 선 그림 SVG 애니메이션 컴포넌트를 만들어 주는 스킬과 TypeScript 라이브러리예요.
9. Visualize — 한 줄 요청을 단계별로 넘겨 보는 시각 설명 자료로 바꿔 주는 스킬이에요.
10. skill-distill — 좋은 작업 세션을 작은 오픈 모델도 따라 할 수 있는 스킬로 정리(증류)해 주는 스킬이에요.

## 내 스킬과 비교해서 설치하기 (`/skill-weekly`)

`/skill-weekly`는 **Claude Code** 플러그인이에요. 쓰는 곳에 따라 설치 방법이 달라요.

> ⚠️ **claude.ai 일반 채팅창에 `/plugin ...`을 입력하면 아무 일도 안 일어나요.** 그건 Claude Code 명령이에요. 아래에서 내가 쓰는 곳을 골라 따라 하세요.

### A. Claude Code를 쓰는 경우 (터미널 · 데스크톱 앱의 Code 탭 · VS Code/JetBrains)

Claude Code 입력창에 한 줄씩 입력하세요.

```
/plugin marketplace add gkwogns95/skill-weekly
```

```
/plugin install skill-weekly@skill-weekly
```

또는 PowerShell·터미널에서 이렇게 해도 같아요.

```powershell
claude plugin marketplace add gkwogns95/skill-weekly
```

```powershell
claude plugin install skill-weekly@skill-weekly
```

새 세션을 열고 `/skill-weekly`를 입력하면:

1. 이번 주 추천 10개를 가져와요.
2. 내게 설치된 스킬과 비교해서 **이미 있음 / 비슷한 것 있음 / 새로움**으로 알려 줘요.
3. "1, 4번 설치"처럼 답하면 고른 것만 설치해요.

### B. claude.ai 웹·앱 채팅에서 쓰는 경우

먼저 **설정 → 기능(Capabilities)** 에서 **코드 실행(파일 생성 및 편집)** 을 켜 주세요. 스킬은 이게 켜져 있어야 동작해요.

**방법 1. 마켓플레이스로 추가 (업데이트가 자동으로 따라와요)**

1. 왼쪽 메뉴 **Customize → Plugins**
2. "Personal plugins" 옆 **+** → **Add marketplace** → **Add from a repository**
3. `gkwogns95/skill-weekly` 입력
4. 목록에서 **skill-weekly** 켜기

**방법 2. ZIP 파일로 올리기 (방법 1 메뉴가 없을 때)**

1. [skill-weekly.zip 내려받기](skill-weekly.zip)
2. 왼쪽 메뉴 **Customize → Skills** → **+** → **Create skill** → **Upload a skill**
3. 내려받은 ZIP을 그대로 올리기 (압축 풀지 마세요)

이 방법은 스킬이 업데이트돼도 자동으로 바뀌지 않아요. 가끔 다시 내려받아 올려 주세요.

**쓰는 법:** 새 채팅에서 **"이번 주 스킬 추천 보여줘"** 라고 하세요. 지금 내 Claude에 있는 스킬과 비교해 주고, 고른 것을 위 메뉴로 넣는 방법을 하나씩 알려 줘요. (웹에서는 Claude가 대신 설치할 수 없어서, 메뉴에서 직접 추가해야 해요.)

목록을 못 가져온다고 하면, 이 링크를 채팅에 붙여 넣어 주세요: `https://gkwogns95.github.io/skill-weekly/data/latest.json`

## 지난 추천

<!-- 최신 주가 맨 위 -->
- [2026-12-07](weekly/2026-12-07.html)

## 알아두기

- 인기 숫자는 설치 수가 있으면 설치 수, 없으면 GitHub 스타예요. 출처마다 기준이 달라서 대략적인 참고용이에요.
- ⚠️ 표시가 있는 플러그인은 세션 시작 때 PC에서 코드를 자동으로 실행해요. 설치하기 전에 저장소를 한번 보세요.
- 추천은 Claude가 자동으로 조사해서 만들어요. 틀린 내용이 있을 수 있어요.
