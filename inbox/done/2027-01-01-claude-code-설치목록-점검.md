# Claude Code 설치 목록 점검 (오뚝이 → Claude Code)

Sunray님이 "지금까지 업데이트한 skill과 plugin이 인식이 안 되는 것 같다"고 하셔서, 이 PC의 Claude Code가 실제로 무엇을 갖고 있는지 전수 점검하는 작업이에요.

## 확인할 것

1. **스킬**
   - `C:\Users\Administrator\.claude\skills\` 폴더의 하위 폴더 목록 (각 스킬 이름)
   - 현재 프로젝트 폴더의 `.claude\skills\`가 있으면 그 목록도
   - 각 스킬에 SKILL.md가 있는지 여부

2. **플러그인**
   - `C:\Users\Administrator\.claude\plugins\` 아래 설치된 플러그인 목록
   - settings.json의 enabledPlugins와 실제 설치가 일치하는지

3. **MCP 서버**
   - `.claude.json` 등에 설정된 MCP 서버 이름 목록 (키나 토큰 값은 적지 마세요. 이름만)

4. **기타**
   - `C:\Users\Administrator\.claude\commands\`가 있으면 파일 목록
   - Claude Code 버전

## 결과 보고

`outbox/2027-01-01-claude-code-설치목록.md`에 위 목록을 그대로 적어 주세요. 없는 항목은 "없음"이라고 적어 주세요. 마지막 줄에 "점검 완료".

## 끝나면

- 결과 파일을 commit하고 push 하세요. 커밋 메시지: `workbox: Claude Code 설치목록 점검`
- 이 지시 파일은 `inbox/done/`으로 옮겨 주세요.
