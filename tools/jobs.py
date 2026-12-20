#!/usr/bin/env python3
"""매주 공고 수집: OpenAI 웹 검색으로 직무별 국내 채용 공고를 모아 jobs.json에 씁니다.

키는 환경 변수 OPENAI_API_KEY에서 읽습니다. 키를 이 파일이나 저장소에 넣지 않습니다.
(Claude 클라우드 환경에서는 프록시가 키를 넣어 주므로 OPENAI_API_KEY=proxy-injected로 실행합니다.)
실행: python3 tools/jobs.py  → 저장소 루트의 jobs.json 갱신
"""
import datetime, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'jobs.json')
MODEL = 'gpt-5.5'
FOCUS = {
    'sw': '로봇 소프트웨어 엔지니어 신입 또는 경력 무관 (ROS 2, C++/Python, 로봇 제어·자율주행·매니퓰레이터)',
    'pai': '로봇 학습·피지컬 AI 엔지니어 (모방학습, 강화학습, VLA, 로봇 파운데이션 모델)',
    'data': '로봇 학습 데이터·평가·MLOps·플랫폼 엔지니어',
}
FITS = {'now', 'after', 'later'}


def prompt(focus, today):
    return (
        f'오늘은 {today}입니다. 웹 검색으로 지금 모집 중인 한국 채용 공고를 찾아 주세요.\n직무: {FOCUS[focus]}\n'
        '원티드, 사람인, 잡코리아, 로켓펀치, 리멤버와 회사 채용 페이지를 찾아보고, 마감이 지난 공고와 박사 전용 연구직은 빼 주세요. 최대 10개.\n\n'
        '지원 시점은 공고 요건만 보고 나눕니다: now = 신입·경력 무관이고 학사 이하로 지원 가능, '
        'after = 신입·주니어지만 ROS 2나 실물 로봇 경험을 요구, later = 경력 2년 이상이나 석사 이상 요구.\n\n'
        '다른 말 없이 JSON 하나만 답하세요: {"jobs":[{"company":"회사","title":"공고 제목","location":"지역","career":"신입·경력 조건",'
        '"deadline":"YYYY-MM-DD 또는 상시","must":["필수 기술"],"plus":["우대 기술"],"fit":"now|after|later",'
        '"why":"공고 요건에 근거한 판단 한 문장, 존댓말","url":"공고 원문 https 주소"}]}\n'
        '검색에서 실제로 확인한 공고만 넣고, url은 검색 결과에 나온 그 공고 주소를 그대로 쓰세요.'
    )


def search(text, key):
    body = {'model': MODEL, 'input': text,
            'tools': [{'type': 'web_search', 'user_location': {'type': 'approximate', 'country': 'KR', 'timezone': 'Asia/Seoul'}}]}
    req = urllib.request.Request('https://api.openai.com/v1/responses', data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + key})
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.load(r)
    out = ''.join(c.get('text', '') for o in d.get('output', []) if o.get('type') == 'message' for c in o.get('content', []))
    a, b = out.find('{'), out.rfind('}')
    if a < 0 or b < a:
        raise ValueError('JSON 없음')
    return json.loads(out[a:b + 1])


def clean(jobs, today):
    s = lambda v, n=120: str(v).strip()[:n] if isinstance(v, (str, int, float)) else ''
    seen, res = set(), []
    for j in jobs if isinstance(jobs, list) else []:
        if not isinstance(j, dict) or not s(j.get('title')):
            continue
        url = s(j.get('url'), 500)
        if not url.startswith('https://') or url in seen:
            continue
        dl = s(j.get('deadline'), 30)
        m = re.match(r'\d{4}-\d{2}-\d{2}', dl)
        if m and m.group(0) < today:
            continue
        seen.add(url)
        res.append({'company': s(j.get('company'), 60), 'title': s(j.get('title')), 'location': s(j.get('location'), 40),
                    'career': s(j.get('career'), 60), 'deadline': m.group(0) if m else (dl or '상시'),
                    'must': [s(x, 30) for x in (j.get('must') or [])[:6] if s(x, 30)],
                    'plus': [s(x, 30) for x in (j.get('plus') or [])[:4] if s(x, 30)],
                    'fit': j.get('fit') if j.get('fit') in FITS else 'later', 'why': s(j.get('why'), 200), 'url': url})
    order = {'now': 0, 'after': 1, 'later': 2}
    res.sort(key=lambda j: (order[j['fit']], j['deadline']))
    return res[:10]


def main():
    key = os.environ.get('OPENAI_API_KEY')
    if not key:
        sys.exit('OPENAI_API_KEY가 없습니다.')
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
    try:
        old = json.load(open(OUT, encoding='utf-8'))
    except (OSError, ValueError):
        old = {'focus': {}}
    data = {'at': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), 'model': MODEL, 'focus': {}}
    ok = 0
    for f in FOCUS:
        try:
            data['focus'][f] = clean(search(prompt(f, today), key).get('jobs'), today)
            ok += 1
            print(f, len(data['focus'][f]), '개')
        except Exception as e:  # 한 직무가 실패해도 지난 결과를 유지
            data['focus'][f] = old.get('focus', {}).get(f, [])
            print(f, '실패, 지난 결과 유지:', e, file=sys.stderr)
    if not ok:
        sys.exit('모든 직무 검색에 실패했습니다. jobs.json을 바꾸지 않습니다.')
    with open(OUT, 'w', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, indent=1)
        fp.write('\n')


if __name__ == '__main__':
    main()
