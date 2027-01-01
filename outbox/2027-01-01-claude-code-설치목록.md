# Claude Code 설치 목록 점검

**점검일시:** 2027-01-01
**Claude Code 버전:** 2.1.358

## 1. 스킬

`C:\Users\Administrator\.claude\skills\` 폴더에 설치된 스킬 59개:

- anatomy
- cpp-development
- enhance-prompt
- figma
- gepeto
- gsap-core
- gsap-frameworks
- gsap-performance
- gsap-plugins
- gsap-react
- gsap-scrolltrigger
- gsap-timeline
- gsap-utils
- hyperframes-cli
- hyperframes-registry
- hyperframes
- markitdown
- media-use
- moneyprinterturbo-video
- openverse-search
- orca-cli
- orca-computer-use
- orchestration
- pinokio
- reachmora-blocky-moments
- remotion-to-hyperframes
- reverse-any-video
- site-md
- slideshow
- steal-local
- style-sampling
- taste-design
- threejs-accessibility
- threejs-animation
- threejs-assets
- threejs-audio
- threejs-debugging
- threejs-deployment
- threejs-geometry
- threejs-html
- threejs-interaction
- threejs-lighting
- threejs-materials
- threejs-particles
- threejs-performance
- threejs-physics
- threejs-postprocessing
- threejs-product-viewer
- threejs-r3f
- threejs-scene
- threejs-shaders
- threejs-spatial-data
- threejs-testing
- threejs-upgrade
- threejs-web
- threejs-webgpu
- threejs-xr

Project 폴더 (`C:\Users\Administrator\.claude\projects\C--Users-Administrator\`)에 `.claude\skills\` 디렉터리 없음

모든 스킬에 SKILL.md 파일 존재 (확인: glob 결과에서 SKILL.md 경로 확인)

## 2. 플러그인

`C:\Users\Administrator\.claude\plugins\` 아래 설치된 플러그인:
- cache/
- data/
- marketplaces/
- store/

settings.json의 enabledPlugins 확인 결과:
- ponytail@ponytail: true

실제 설치된 개별 플러그인: 없음 (marketplaces만 존재)

## 3. MCP 서버

`.claude.json` 또는 settings.json에 mcpServers 설정 없음 (모든 JSON 파일 검색 결과: 설정 파일 없음)

실제로 연결된 MCP 서버 (ListMcpResourcesTool 결과):
- kie (KIE.ai)
- blender (Blender)

## 4. 기타

- `C:\Users\Administrator\.claude\commands\`: 없음
- `C:\Users\Administrator\.claude\skills\pinokio\SKILL.md` 존재
- **Claude Code 버전:** 2.1.358

## 결론

| 항목 | 설치 상태 |
|------|----------|
| 스킬 | 59개 (all have SKILL.md) |
| 플러그인 | ponytail만 설정됨, 실제 설치본 없음 |
| MCP 서버 | kie, blender 연결됨 |
| commands 폴더 | 없음 |
| 버전 | 2.1.358 |

점검 완료