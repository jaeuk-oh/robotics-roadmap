---
paths:
  - "index.html"
---

# index.html 수정 규칙

- 한 파일 구조를 유지한다. CSS·JS를 별도 파일로 빼지 않는다.
- 새 색을 하드코딩하지 말고 `:root`의 CSS 변수를 쓰거나, 새 변수를 `light-dark(라이트,다크)`로 추가한다.
- 버튼·입력은 최소 높이 44px(터치 대상)를 지킨다. `:focus-visible` 외곽선을 없애지 않는다.
- 화면 갱신은 `set(kind, key, val)` → `render()` 흐름을 탄다. 상태 `S`를 직접 바꾼 뒤 `put()`을 빼먹지 않는다.
- 시간 계산은 기준 주차(1~50)를 `realWk()`로 실제 주차로 바꿔 쓴다. 주당 공부 시간 설정에 따라 기간이 늘고 준다.
- `<meta name="claude:search">` 설명은 기능이 바뀌면 함께 고친다.
