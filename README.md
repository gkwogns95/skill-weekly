# skill-weekly

매주 월요일 오전 10:30(한국 시간)에 새로 나온 Claude Code 스킬·플러그인 중 많이 쓰이는 순서로 10개를 골라 올리는 저장소입니다.

- **웹페이지:** https://gkwogns95.github.io/skill-weekly/
- **내 스킬과 비교해서 설치:** **Claude Code**(터미널 · 데스크톱 앱 Code 탭 · IDE) 입력창에 아래 두 줄을 한 번만 입력하고, 새 세션에서 `/skill-weekly`를 입력하세요. claude.ai 일반 채팅창에서는 동작하지 않아요. 채팅만 쓰는 경우는 [웹페이지](https://gkwogns95.github.io/skill-weekly/)의 안내 B를 보세요.

```
/plugin marketplace add gkwogns95/skill-weekly
```

```
/plugin install skill-weekly@skill-weekly
```

## 구성

| 경로 | 내용 |
| --- | --- |
| `docs/` | 웹페이지(GitHub Pages). `weekly/`에 주별 추천, `data/latest.json`에 이번 주 데이터 |
| `plugins/skill-weekly/` | `/skill-weekly` 스킬 (각자 PC에서 비교·설치) |
| `ROUTINE.md` | 매주 실행되는 클라우드 작업의 지시서 |

추천은 Claude가 자동으로 조사해서 만들어요. 틀린 내용이 있을 수 있어요.
