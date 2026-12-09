---
title: 주간 Claude 스킬 추천
---

매주 월요일 오전 10:30(한국 시간)에 **최근 14일 안에 나온 Claude 스킬·플러그인 중 지난 7일 동안 가장 빠르게 뜬 10개**를 골라 올립니다.

## 이번 주 추천

[2026-12-07 주 추천 보기](weekly/2026-12-07.html)

1. 3D 모델링 엔진 — AI가 3D 모델을 만들 수 있게 해 주는 아주 작은(약 1MB) 3D 모델링 도구예요.
2. opengame — 코딩 에이전트로 Unity·Unreal 같은 게임을 만들고, 모바일 미니게임과 광고 게임까지 내보내도록 돕는 스킬 모음이에요.
3. nanolize — 저장소 전체를 '절반 크기의 코드'로 줄여 주는 플러그인이에요.
4. clara — 프로젝트 보드를 저장소 안 Markdown 파일로 관리하는 프로젝트 관리 플러그인이에요.
5. make-the-film — 코딩 에이전트가 한 줄 아이디어로 짧은 영화·모션 영상을 코드로 만들게 하는 스킬이에요.
6. walle — Claude Code와 Codex가 작업하면서 남기는 임시 파일·스냅샷 같은 찌꺼기를 찾아 정리해 주는 도구예요.
7. unprompted — AI가 만든 흔한 디자인('AI 티') 대신 개성 있는 웹 디자인을 만들게 돕는 도구예요.
8. inkworks — '어떻게 동작하는지'를 설명하는 인터랙티브 3D 페이지를 공학 도면처럼 만들어 주는 스킬이에요.
9. go-anything — 내 앱을 Go 언어로 한 조각씩 다시 쓰고, 매 단계마다 원본과 결과가 같은지 확인해 주는 스킬이에요.
10. ratchet — CLAUDE.md·AGENTS.md·SKILL.md에 적은 규칙을 '검사 가능한 규칙'으로 바꿔 주는 도구예요.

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

**자동 업데이트 켜기 (한 번만):** Claude Code에서 `/plugin` 입력 → **Marketplaces** 탭 → **skill-weekly** 선택 → **auto-update** 켜기. 직접 추가한 마켓플레이스는 기본으로 꺼져 있어서 한 번 켜 줘야 해요. 켜 두면 세션을 시작하고 몇 분 안에 새 버전을 받아 와요. 안 켜도 `/skill-weekly`를 실행할 때마다 새 버전이 있는지 확인해서 업데이트해요.

### B. claude.ai 웹·앱 채팅에서 쓰는 경우

먼저 **설정 → 기능(Capabilities)** 에서 **코드 실행(파일 생성 및 편집)** 을 켜 주세요. 스킬은 이게 켜져 있어야 동작해요.

**방법 1. 마켓플레이스로 추가 (업데이트가 자동으로 따라와요)**

1. 왼쪽 메뉴 **Customize → Plugins**
2. "Personal plugins" 옆 **+** → **Add marketplace** → **Add from a repository**
3. `gkwogns95/skill-weekly` 입력
4. 목록에서 **skill-weekly** 켜기
5. 같은 마켓플레이스 메뉴에서 **Sync automatically** 를 켜면 새 버전이 자동으로 들어와요. (안 보이면 가끔 **Check for updates** 를 눌러 주세요.)

**방법 2. ZIP 파일로 올리기 (방법 1 메뉴가 없을 때)**

1. [skill-weekly.zip 내려받기](skill-weekly.zip)
2. 왼쪽 메뉴 **Customize → Skills** → **+** → **Create skill** → **Upload a skill**
3. 내려받은 ZIP을 그대로 올리기 (압축 풀지 마세요)

이 방법은 스킬이 업데이트돼도 자동으로 바뀌지 않아요. 가끔 다시 내려받아 올려 주세요.

**쓰는 법:** 새 채팅에서 **"이번 주 스킬 추천 보여줘"** 라고 하세요. 지금 내 Claude에 있는 스킬과 비교해 주고, 고른 것을 위 메뉴로 넣는 방법을 하나씩 알려 줘요. (웹에서는 Claude가 대신 설치할 수 없어서, 메뉴에서 직접 추가해야 해요.)

목록을 못 가져온다고 하면, 이 링크를 채팅에 붙여 넣어 주세요: `https://gkwogns95.github.io/skill-weekly/data/latest.json`

## 지난 추천

<!-- 최신 주가 맨 위 -->

- [2026-12-07 주](weekly/2026-12-07.html)

## 알아두기

- **추천 목록은 업데이트할 필요가 없어요.** 매주 새 목록을 그때그때 받아 와요. 업데이트가 필요한 건 `/skill-weekly` 프로그램 자체가 바뀔 때뿐이에요.
- 인기 숫자는 설치 수가 있으면 설치 수, 없으면 GitHub 스타예요. 출처마다 기준이 달라서 대략적인 참고용이에요.
- ⚠️ 표시가 있는 플러그인은 세션 시작 때 PC에서 코드를 자동으로 실행해요. 설치하기 전에 저장소를 한번 보세요.
- 추천은 Claude가 자동으로 조사해서 만들어요. 틀린 내용이 있을 수 있어요.
