# 恐貪雷達 (feargreedtaiwan.com) — 작업 규칙

대만 증시 공포탐욕지수 사이트. 목표는 **애드센스 승인**이에요. 심사에서 "가치 없는 콘텐츠"로 떨어지지 않으려면
**공식 자료 + 우리만의 계산·분석·의견**이 있어야 해요. 뉴스를 옮겨 적는 글은 쓰지 않아요.
사용자는 비개발자예요. 보고는 **한국어, 친근한 말투**로 해요. 사이트 글은 **대만 번체 중국어**로 써요.

## 1. 저장소 구조
| 위치 | 내용 | 파일 이름 | 주소 |
|---|---|---|---|
| `content/posts/` | 每日日報 (일보) | `blog_post_YYYYMMDD.py` | `/blog/YYYYMMDD` |
| `content/insights/` | 雷達洞察 (우리 데이터 분석, 주보·월보 포함) | `insight_YYYYMMDD-english-slug.py` | `/insights/YYYYMMDD-slug` |
| `content/learn/` | 台股解析 (공식 제도·공시 해설, 상시 글) | `learn_english-slug.py` | `/learn/slug` |
| `data/latest.json` | 최신 지수·지표·4개 시장·history (Actions가 자동 갱신) | | |
| `data/tw_cache.json` | TWSE/TAIFEX 원자료 일별 캐시 (taiex, breadth, margin, foreign, pcr, fx) | | |
| `docs/CONTENT_PLAN.md` | 날짜별 추천 글 계획표 + 상시 주제 목록 | | |
| `tools/blogkit.py` | 글 작성 도구: `table, callout, warn, keypoints, toc, line_chart, bar_chart, latest, cache, series, backtest, backtest_table` | | |

- `public/`은 Actions가 만들어요. **절대 커밋하지 않아요.**
- 형식은 기존 글을 그대로 따라 해요: 일보 `content/posts/blog_post_20261204.py`, 분석 `content/insights/insight_20261205-weekly-review.py`, 해설 `content/learn/learn_foreign-futures-net-short.py`.
- 필수 변수: `DATE_ISO, DATE_ID, PUBLISHED_ISO, TITLE, META_TITLE, DESCRIPTION, EXCERPT, TAGS, build()`
  - 일보는 `TW_SCORE, US_SCORE` 필수, `JP_SCORE, KR_SCORE` 권장. 台股解析은 `SOURCES=[(기관, 자료명, URL)]` 필수, `DATE_ID`=슬러그.
  - 이미 공개된 글을 고치면 `UPDATED_ISO`를 추가해요.
- 최소 분량(공백 제외): 일보 1,200자 / 洞察·解析 2,500자. 洞察은 차트(`<svg`)+표, 解析은 표 필수. 실제 목표는 일보 2,500~4,000자, 洞察·解析 3,500자 이상.
  - **분량은 항상 확인**(사용자 요청 2026-12-23): 빌드 검사에서 `checks.char_count`로 공백 제외 글자 수를 재고, 목표(일보 2,500자↑, 洞察·解析 3,500자↑)에 못 미치면 우리 계산·해설·FAQ를 보강해서 다시 검사한 뒤 push해요. 숫자 나열이나 같은 말 반복으로 채우지 않아요.

## 1-1. 가독성과 그래프 (사용자 요청 2026-12-23 — 모든 글에 적용: 일보·解析·洞察·週報)
- **모든 글에 그래프(`line_chart`/`bar_chart`)를 넣어요.** 개수는 글 길이와 내용에 맞게 판단해요(기준: 일보 1~2개, 解析·洞察 2~4개, 週報·月報 3개 이상). 그래프가 없으면 push하지 않아요.
- 그래프는 독자가 「한눈에」 이해하도록: 표를 그대로 다시 그리지 말고 **글의 핵심 주장 하나를 보여 주는** 그래프로. 제목에 무엇을 보여 주는지 쓰고(예: 「外資20日累計買賣超：連續第三週賣超」), `source=`에 출처·계산 방법을 적어요. 계열은 2~3개 이하로.
- 그래프 바로 아래에 1~3문장으로 「이 그래프에서 볼 것」을 설명해요.
- 데이터는 `data/` 캐시(`series()`, `cache()`) 또는 확인된 공식 숫자·우리 계산값만 써요(시나리오는 「假設」라고 표시).
- 가독성 규칙: 문단은 3~4문장 이하, 소제목(h2)마다 핵심 한 줄을 굵게(`<b>`), 긴 설명은 목록·표로 나누고, 어려운 용어는 처음 나올 때 쉬운 말로 풀어요. 글 앞부분에 keypoints와 toc를 둬요.
- 빌드 검사에서 `<svg` 개수도 같이 확인해요.

## 2. 글쓰기 원칙 (애드센스용 핵심)
1. **공식 자료 먼저**: 증권거래소(TWSE), 선물거래소(TAIFEX), 公開資訊觀測站(MOPS), 금융감독위원회(FSC), 중앙은행(CBC), 미국 BLS·Fed. 숫자는 `data/` 캐시와 공식 발표 기준.
2. **뉴스는 배경용**: 사건 설명에만 짧게, 반드시 자기 말로 바꿔 써요. 다른 사람의 의견·전망을 그대로 옮기지 않아요.
3. **우리만의 가치**를 매 글에 넣어요: 직접 계산(이동평균, 20일 누적, 명목금액 환산, 시나리오), 우리 지표 해석, 백테스트(`backtest_table()`), 과거 비교.
4. **「恐貪雷達觀點」** 섹션 필수: 우리 판단 + 근거 + 독자가 할 일(분할·레버리지 주의 등). 투자 권유가 아님을 callout으로.
5. 확인 안 된 숫자는 쓰지 않아요. 틀린 걸 발견하면 다음 글에서 **정정 안내** + 원문 수정(`UPDATED_ISO`).
6. 대만식 표현만 사용(번체자, 台股·加權指數·外資·融資 등). 간체자는 빌드 실패. 개인 사생활·스캔들 내용은 다루지 않아요.
7. TAGS에 검색 키워드: 항상 `台股恐懼貪婪指數`, `恐貪指數` + 주제 키워드.
   - 제목·META_TITLE 키워드 (Search Console 실제 검색어 기준, 2026-12): `台股恐懼貪婪指數`(1위)를 앞쪽에, 가능하면 `加權指數`와 `台灣`도 함께
     (예: `台灣恐懼貪婪指數`, `恐懼貪婪指數台灣`, `台股貪婪指數`, `台股恐懼指數`도 자주 검색됨). 일보 META_TITLE 예: `台股恐懼貪婪指數12/9：加權指數…｜…`
8. 마지막 줄 `<p class="small muted">資料來源：…</p>`에 공식 출처를 먼저 적어요.
9. 관련 글(일보↔解析↔洞察)을 본문 링크로 서로 연결해요.

## 2-1. 모든 글에 「그 시점의 공포탐욕지수」 필수
- 글을 쓰는 시점의 `data/latest.json` 값을 **숫자 그대로 적어서** 고정해요(빌드할 때마다 바뀌는 `latest()` 호출로 본문 숫자를 만들지 않기 — 옛 글 숫자가 바뀌면 안 돼요).
- 넣을 것: 台股恐懼貪婪指數 점수·구간(極度恐懼/恐懼/中性/貪婪/極度貪婪)·기준일(`tw.as_of`)·전일·1주 전·1개월 전, 7개 지표 점수, 美·日·韓 지수와 구간.
- 일보: 본문 앞부분(keypoints 바로 다음)에 「今日恐懼貪婪指數」 표. 일보 파일의 `TW_SCORE, US_SCORE, JP_SCORE, KR_SCORE`도 같은 값.
- 台股解析·雷達洞察: 「撰文時的市場情緒」 작은 표(대만 점수·구간·기준일 + 美·日·韓) 1개, 그리고 주제와 지수를 연결하는 문단 1개.

## 2-2. 공식 자료 출처 (한국의 DART 같은 곳 — 이걸 근거로 써야 "가치 있는 콘텐츠"가 돼요)
| 기관 | 무엇을 볼 수 있나 | 주소 |
|---|---|---|
| **公開資訊觀測站 MOPS** (대만판 DART) | 상장사 重大訊息, 月營收, 財報, 法說會, 股利, 庫藏股, 增資 | https://mops.twse.com.tw |
| 臺灣證券交易所 TWSE | 지수·종가, 三大法人, 融資融券, 外資持股, 本益比·殖利率, 除權息, 注意·處置股, 시장 공고 | https://www.twse.com.tw |
| 臺灣期貨交易所 TAIFEX | 三大法人 期貨·選擇權 未平倉, Put/Call Ratio, 大額交易人, 契約 규격·결산 | https://www.taifex.com.tw |
| 證券櫃檯買賣中心 TPEx | 상장(上櫃) 종목 통계·融資·三大法人 | https://www.tpex.org.tw |
| 臺灣集中保管結算所 TDCC | 集保 股權分散表(대주주·개인 보유 분포) | https://www.tdcc.com.tw |
| 金融監督管理委員會 FSC | 시장 안정 조치, 제도 변경 보도자료 | https://www.fsc.gov.tw |
| 中央銀行 CBC | 理監事會 결정, 금리, 환율, 외환보유액 | https://www.cbc.gov.tw |
| 行政院主計總處 DGBAS | GDP, CPI, 실업률 | https://www.dgbas.gov.tw |
| 財政部 MOF 統計 | 수출입(海關進出口) | https://www.mof.gov.tw |
| 國家發展委員會 NDC | 景氣對策信號 | https://www.ndc.gov.tw |
| 經濟部 MOEA 統計處 | 外銷訂單, 工業生產 | https://www.moea.gov.tw |
| 기업 IR | 예: 台積電 투자자 관계(월매출·실적 일정) | https://investor.tsmc.com |
| 미국 공식 | Fed(FOMC 성명), BLS(고용·CPI), BEA(GDP·PCE) | federalreserve.gov, bls.gov, bea.gov |

- **글마다 공식 자료 2곳 이상**을 직접 확인(WebSearch·WebFetch)하고, 그 숫자를 우리가 다시 계산·해석해요. 뉴스는 사건 배경용으로만, 본문의 20% 이하.
- 일보에는 「今日官方數據」 성격의 표(전일 TWSE 三大法人·融資, TAIFEX 外資淨部位 등)를 넣고, 그날 MOPS에 나온 주목할 공시(월매출, 대형 重大訊息 등)가 있으면 1개 골라 짧게 해설해요.
- `資料來源`에는 기관명 + 자료명(+ 가능하면 주소)을 먼저, 뉴스는 뒤에 "參考" 표시.

## 3. 일보 시간 규칙 (한국 시간 기준, 대만 = 한국 −1시간)
- 대만장: 한국 10:00~14:30. `data/latest.json`의 `tw`는 **직전 거래일 마감** 값이에요.
- 한국 10:00 이후 ~ 14:30: **盤中(장중)** 일보. 제목 `MM/DD 盤中｜…`, 직전 마감 데이터 + 오늘 장 초반 흐름. 스코어보드는 직전 마감.
- 한국 10:00 이전: **盤前(장전)** 일보. 장 마감(15:40 이후): **收盤** 일보.
- 대만 휴장일(주말·공휴일)에는 일보를 쓰지 않아요. 확인: 증권거래소 휴장일표, 또는 오늘 장 관련 뉴스가 없는지.

## 4. 배포 절차 (사용자가 바로 push·배포를 허락했어요)
```bash
cd <repo> && git pull --rebase -q                       # 봇 커밋이 하루 4번 있으니 꼭 먼저
# 1) 글 파일 작성
# 2) 임시 폴더에서 빌드 검사 (public을 저장소에 남기지 않기 위해)
rm -rf /tmp/b && cp -r . /tmp/b && cd /tmp/b && python3 tools/build_site.py   # 실패하면 push 금지, 고친 뒤 다시
python3 -c "import sys;sys.path.insert(0,'tools');import checks;s=open('public/blog/YYYYMMDD.html',encoding='utf-8').read();a=s[s.index('<article'):s.index('</article>')];print('글자수',checks.char_count(a),'그래프',a.count('<svg'),'표',a.count('<table'))"
# 3) 커밋 & push (content/ 또는 docs/ 파일만 add)
cd <repo> && git add content/... docs/... && git commit -m "post: MM/DD 日報 ..." -m "<세션이 알려주는 attribution 줄>"
git pull --rebase -q && git -c push.negotiate=true push origin main
```
- push하면 GitHub Actions가 빌드 후 Cloudflare에 배포해요(약 2~4분).
- 배포 확인: 몇 분 뒤 `WebFetch`로 `https://feargreedtaiwan.com/blog/YYYYMMDD` 등을 열어 제목이 보이는지 확인.
- `scripts/`, `tools/`, `config.py`, `.github/` 수정은 사용자가 요청했을 때만 해요.

## 5. 사용자 보고 (한국어)
- 무엇을 올렸는지(제목, 핵심 3~4줄, 우리 관점), 사이트 주소, 배포 확인 결과.
- 일보를 올렸을 때는 `docs/CONTENT_PLAN.md`를 보고 **「오늘/이번 주 같이 올리면 좋은 글」**을 표로 추천.
- 실패하면 원인과 다음 조치를 쉽게 설명.
