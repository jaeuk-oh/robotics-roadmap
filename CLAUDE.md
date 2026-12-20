# RoboPath

빌드 없음. `index.html` 하나를 브라우저로 열면 동작한다.

## 지켜야 할 것
- 외부 라이브러리·빌드 도구를 추가하지 않는다. `tools/`의 스크립트도 표준 라이브러리만 쓴다.
- 저장 키 접두어(`t_`, `l_`, `c_`, `m_`, `settings`, `plan`)와 localStorage 키(`robo-roadmap-v1`, `robo-roadmap-ui-v1`)를 바꾸지 않는다. 바꾸면 기존 사용자 데이터가 사라진다.
- 공고 검색은 claude.ai 안에서는 `claude.use('sample')`(webSearch)로 한다. 밖에서는 매주 월요일 `tools/jobs.py`가 OpenAI 웹 검색으로 모아 올린 `jobs.json`을 읽고, 바로 다시 찾을 때만 사용자가 넣은 OpenAI·Anthropic API 키(localStorage `robo-roadmap-apikey`)로 브라우저에서 직접 호출한다. `tools/jobs.py`는 환경 변수 `OPENAI_API_KEY`로만 키를 읽는다. 키를 코드나 저장소에 넣지 않는다.
- `jobs.json`은 공개 저장소에 올라가므로 공고 판단 문구에 사용자 개인 정보(경력·학력 등)를 넣지 않는다. 판단은 공고 요건만 근거로 한다.
- 과제는 `[주차, 내용, 중요도(p·i·t), id]`다. 넷째 값 id(예: `pre-1`)는 완료 기록의 키이므로 한번 정하면 바꾸거나 다른 과제에 다시 쓰지 않는다. 과제를 지우면 그 id는 비워 둔다.
- 지운 id(v3의 `cpp-*`, `il-*`, `hy-*`, `job-1`~`job-5`)는 다시 쓰지 않는다. v4 과제는 `pre-*`, `c1`~`c4-*`, `p2-*`, `p3-*`, `job2-*`, 기초 트랙 `bs-*`다.
- 커리큘럼은 핵심 프로젝트 3개(`PRJ`)에서 역산한다. `PRJ` 트리의 칸은 과제 id 목록으로 상태를 계산하므로, 과제를 바꾸면 해당 칸의 id도 맞춘다.
- 과정 기간(6–24주, `FIX`)은 과정 개강일(`settings.course`, 기본 `COURSE0` 2027-01-26)에 묶인다. 1주차(`settings.start`)는 개강 주 월요일 5주 전으로 계산한다(기본 `V3START` 2026-12-21). 사용자 시작일(`settings.begin`)이 늦으면 사전 준비 과제가 남은 주에 몰린다. 주당 시간과 `settings.slip`은 수료 뒤 단계만 늘리고 줄인다.
- 화면 글은 한국어 존댓말로 쓴다.

## 확인 방법
- Playwright로 `index.html`을 열어 콘솔 오류가 없는지, 360px·1280px 폭에서 가로 스크롤이 없는지 본다.
