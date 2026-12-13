# RoboPath

로보틱스·피지컬 AI 취업 준비용 학습 대시보드. 파일 하나(`index.html`)로 동작하고 빌드 과정이 없다.

## 구조 (index.html)
- `<style>`: 색은 `:root`의 CSS 변수(`--bg`, `--panel`, `--ink`, `--mute`, `--line`, `--brick`)와 `light-dark()`로 정의한다. 라이트·다크 둘 다 맞아야 한다.
- 본문 섹션: `#main`(오늘 과제·대기열·Skill Gap·D-7), `#calendar`, `#stepsSec`, `#jobs`, `#timeline`, `#curriculum`, `#log`, `#gear`, `#me`.
- 데이터 상수 (약 574행~): `P`(10단계 커리큘럼, 기준 50주), `WG`(주차별 목표, 50개), `GAP`, `MX`(직무 분석), `SRC`(자료), `SK`, `IMP`, `PROJ`, `TPL`, `DIAG`.
- 우선순위 엔진: `/* ===== RoboPath: priority engine ===== */`
- 저장: `/* storage: ... */`. Claude 아티팩트 안에서는 `claude.use('db')` 컬렉션 `data/users/<id>`, 밖에서는 localStorage(`robo-roadmap-v1`, UI는 `robo-roadmap-ui-v1`).
- 이벤트 처리: `/* ===== RoboPath handlers ===== */`

## 지켜야 할 것
- 외부 라이브러리·빌드 도구를 추가하지 않는다. 외부 요청은 Google Fonts 하나뿐이다.
- 저장 키 접두어(`t_`, `l_`, `c_`, `m_`, `settings`, `plan`)와 localStorage 키 이름을 바꾸지 않는다. 바꾸면 기존 사용자 데이터가 사라진다.
- 과제 id는 `단계id_인덱스`라서 `P[].t` 배열 중간에 끼워 넣거나 지우면 완료 기록이 어긋난다. 새 과제는 배열 끝에 추가한다.
- 사용자에게 보이는 글은 한국어, 존댓말("~합니다/~하세요")로 쓴다.
- 동적 문자열은 `esc()`로 이스케이프한 뒤 innerHTML에 넣는다.

## 확인 방법
- `index.html`을 Playwright로 열어 콘솔 오류가 없는지, 360px 폭과 1280px 폭에서 가로 스크롤이 생기지 않는지 본다.

## 도구 선호
- UI 작업: 21st(컴포넌트 참고), Hallmark(AI 티 나는 디자인 피하기)가 설치돼 있으면 참고한다.
- 영어 글: unslop이 설치돼 있으면 쓴다(독일어·영어 전용, 한국어에는 쓰지 않는다).

## 브랜치
- 작업은 지정된 `claude/...` 브랜치에서 하고, 요청이 있을 때만 PR을 만든다.
