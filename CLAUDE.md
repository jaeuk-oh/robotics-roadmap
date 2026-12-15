# RoboPath

빌드 없음. `index.html` 하나를 브라우저로 열면 동작한다.

## 지켜야 할 것
- 외부 라이브러리·빌드 도구를 추가하지 않는다.
- 저장 키 접두어(`t_`, `l_`, `c_`, `m_`, `settings`, `plan`)와 localStorage 키(`robo-roadmap-v1`, `robo-roadmap-ui-v1`)를 바꾸지 않는다. 바꾸면 기존 사용자 데이터가 사라진다.
- 공고 검색은 claude.ai 안에서는 `claude.use('sample')`(webSearch), 밖에서는 사용자가 넣은 Anthropic API 키(localStorage `robo-roadmap-apikey`)로 브라우저에서 직접 호출한다. 키를 코드나 저장소에 넣지 않는다.
- 과제는 `[주차, 내용, 중요도(p·i·t), id]`다. 넷째 값 id(예: `pre-1`)는 완료 기록의 키이므로 한번 정하면 바꾸거나 다른 과제에 다시 쓰지 않는다. 과제를 지우면 그 id는 비워 둔다.
- 1–24주(`FIX`)는 패스트캠퍼스 과정 일정에 묶여 있어 주당 시간을 바꿔도 늘어나지 않는다. 시작일 기본값은 `V3START`(2026-12-21)다.
- 화면 글은 한국어 존댓말로 쓴다.

## 확인 방법
- Playwright로 `index.html`을 열어 콘솔 오류가 없는지, 360px·1280px 폭에서 가로 스크롤이 없는지 본다.
