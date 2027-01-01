# 추천 글 계획표 (恐貪雷達)

매 영업일 한국 시간 11시 14분 예약 작업이 이 표를 보고 **오늘 날짜(한국 시간)의 글 1개**를 써서 배포해요.
- 오늘 날짜 줄이 있고 상태가 `대기`면 → 그 글을 써요.
- 오늘 줄이 없거나 공식 자료가 아직 안 나왔으면 → 아래 "상시 주제"에서 위에서부터 아직 안 쓴 것 1개.
- 다 쓰면 상태를 `완료 (파일명)`으로 바꾸고 같은 커밋에 포함해요.
- 같은 주제가 이미 `content/learn/`, `content/insights/`에 있으면 건너뛰어요.
- 주간 결산(台股週報)은 매주 일요일 한국 시간 10시대 별도 예약 작업이 써요. 평일 추천 글 작업은 週報를 쓰지 않아요.

## 날짜별 계획 (한국 시간 기준)
| 날짜 | 섹션 | 주제 (대만어 제목 방향) | 근거 공식 자료 | 상태 |
|---|---|---|---|---|
| 2026-12-07 (월) | 台股解析 | 200日線、年線、月線差在哪？台股均線怎麼算、怎麼看 | TWSE 가권지수 종가(우리 캐시로 직접 계산), 12/3~12/4 정정 사례 | 완료 (learn_moving-average-200-day-annual-line.py) |
| 2026-12-08 (화) | 台股解析 | 台積電月營收怎麼看？公開資訊觀測站月營收規定與解讀方法 (12/10 발표 전 예습) | MOPS 월매출 공시 규정, TSMC IR 일정 | 완료 (learn_tsmc-monthly-revenue-mops.py) |
| 2026-12-09 (수) | 雷達洞察 | 聯準會12月決策前瞻：升息對台股、新台幣與恐懼貪婪指數的影響 (우리 데이터: 환율·외국인·지수) | Fed 일정, BLS 고용, 우리 캐시 | 완료 (insight_20261209-fomc-december-preview.py) |
| 2026-12-10 (목) | 雷達洞察 | 聯準會決議後的台股：利率、匯率與外資的連動 (새벽 3시 결과 반영) | Fed 성명·점도표 | 완료 (insight_20261210-fed-hike-twd-foreign.py) |
| 2026-12-11 (금) | 台股解析 | 台積電11月營收解析：月增、年增與第四季進度 (12/10 13:30 대만 공시 후) | MOPS, TSMC IR | 완료 (learn_tsmc-november-2026-revenue.py) |
| 2026-12-13 (일) | 雷達洞察 | 台股週報 12/7～12/11 (일요일 주간 결산 예약 작업이 작성) | TWSE·TAIFEX·MOPS + 우리 데이터 | 완료 (insight_20261213-weekly-review.py) |
| 2026-12-14 (월) | 台股解析 | 台指期結算日是什麼？結算價怎麼算、結算週要注意什麼 (12/16 결산) | TAIFEX 계약 규격·최종결산가 계산 | 완료 (learn_taifex-futures-settlement-day.py) |
| 2026-12-15 (화) | 台股解析 | 台股「限空令」是什麼？平盤以下禁空的規定與影響 | FSC·TWSE 공고 | 완료 (learn_short-selling-ban-taiwan.py) |
| 2026-12-16 (수) | 台股解析 | 央行理監事會怎麼影響台股？利率決策、新台幣與房市管制 (12/17~18 회의 전) | CBC | 완료 (learn_cbc-board-meeting-taiwan-stocks.py) |
| 2026-12-20 (일) | 雷達洞察 | 台股週報 12/14～12/18 (일요일 주간 결산 예약 작업이 작성) | TWSE·TAIFEX·CBC·MOPS + 우리 데이터 | 완료 (insight_20261220-weekly-review.py) |
| 2026-12-21 (월) | 雷達洞察 | 央行12月決議後：新台幣、外資與台股情緒 | CBC 결정문 | 완료 (insight_20261221-cbc-hike-twd-foreign.py) |
| 2026-12-27 (일) | 雷達洞察 | 台股週報 12/21～12/24 (일요일 주간 결산 예약 작업이 작성, 12/25 休市) | TWSE·TAIFEX·MOEA·MOPS + 우리 데이터 | 완료 (insight_20261227-weekly-review.py) |
| 2026-12-31 (목) | 雷達洞察 | 2026年台股年度回顧：恐懼貪婪指數走過的一年 | 우리 데이터 전체, TWSE, DGBAS | 완료 (insight_20261231-2026-annual-review.py) |
| 2027-01-04 (월) | 雷達洞察 | 台股12月月報 + 1月關鍵日 | 우리 데이터, TWSE | 대기 |
| 2027-01-11 (월) | 台股解析 | 台積電12月營收與全年營收解析 (1/10 공시 후) | MOPS | 대기 |

## 상시 주제 (날짜 계획이 없는 날, 위에서부터)
| 섹션 | 주제 | 근거 공식 자료 | 상태 |
|---|---|---|---|
| 台股解析 | 三大法人是什麼？外資、投信、自營商買賣超怎麼看 | TWSE 3대 법인 통계 | 완료 (learn_three-institutional-investors.py) |
| 台股解析 | 台指選擇權賣買權比（Put/Call Ratio）怎麼看？恐貪雷達為什麼用它 | TAIFEX | 완료 (learn_taiex-options-put-call-ratio.py, 2026-12-18) |
| 台股解析 | 台股漲跌幅10%、注意股與處置股是什麼 | TWSE 공고 | 완료 (learn_attention-disposition-stocks.py, 2026-12-22) |
| 台股解析 | 除權息怎麼算？參加除權息前要知道的事 | TWSE | 완료 (learn_ex-dividend-ex-rights-taiwan.py, 2026-12-23) |
| 台股解析 | 現股當沖是什麼？當沖證交稅減半與風險 | TWSE, 財政部 | 완료 (learn_day-trading-tax-taiwan.py, 2026-12-24) |
| 台股解析 | 融資與融券、借券有什麼不同？ | TWSE, TPEx | 완료 (learn_margin-short-sbl-difference.py, 2026-12-25) |
| 台股解析 | ETF折溢價是什麼？買ETF前要看的數字 | TWSE ETF 정보 | 완료 (learn_etf-premium-discount.py, 2026-12-28) |
| 台股解析 | 台股交易時間全整理：盤中零股、盤後交易、夜盤 | TWSE, TAIFEX | 완료 (learn_taiwan-stock-trading-hours.py, 2026-12-29) |
| 台股解析 | 新台幣匯率怎麼影響台股？外資進出與匯率的關係 | CBC, 우리 캐시 | 완료 (learn_twd-exchange-rate-taiwan-stocks.py, 2026-12-30) |
| 雷達洞察 | 七項指標拆解：哪一項最能提前反映台股轉折？ (백테스트 확장) | 우리 데이터 | 완료 (insight_20270101-seven-indicators-lead-test.py, 2027-01-01) |
