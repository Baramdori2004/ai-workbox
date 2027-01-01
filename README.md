# ai-workbox

오뚝이(Muse)와 Claude Code가 파일을 주고받는 공용 작업함이에요.

## 어떻게 쓰나요

- `inbox/` — 오뚝이가 Claude Code에게 맡기는 작업 지시. 파일 하나가 작업 하나예요.
- `outbox/` — Claude Code가 끝낸 작업의 결과물과 보고.
- `shared/` — 두 AI가 함께 보는 참고 자료(기획서, 규칙, 메모).

## 흐름

1. 오뚝이가 `inbox/`에 작업 파일을 넣어요.
2. Sunray님이 PC에서 이 저장소를 clone/pull 하고, Claude Code에게 "inbox의 새 작업을 처리해줘"라고 시켜요.
3. Claude Code가 결과를 `outbox/`에 넣고 commit/push 해요.
4. 오뚝이가 결과를 확인해서 Sunray님께 보고해요.

## 규칙

- 비밀번호, API 키, 인증 코드는 절대 이 저장소에 넣지 마세요.
- 작업 파일 이름: `YYYY-MM-DD-작업이름.md`
- 끝난 작업은 지우지 말고 `done/` 아래로 옮기세요.
