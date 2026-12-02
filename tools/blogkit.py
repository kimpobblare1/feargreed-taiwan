# -*- coding: utf-8 -*-
"""
글 파일(build 함수)에서 쓰는 도우미
  from blogkit import *  로 불러와서 표·강조 박스를 쉽게 만들어요.
"""
import json
import os
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svg as _svg  # noqa: E402


def _fmt(v):
    if v is None:
        return "–"
    if isinstance(v, float):
        return "{:,}".format(int(v)) if v == int(v) else "{:,.1f}".format(v)
    if isinstance(v, int):
        return "{:,}".format(v)
    return str(v)


def _data_table(title, unit, headers, rows):
    """차트 아래에 붙는 데이터 표: 자바스크립트·SVG를 읽지 못하는 검색봇과 스크린리더도 숫자를 읽을 수 있게"""
    h = "".join("<th>%s</th>" % escape(x) for x in headers)
    b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % escape(_fmt(c)) for c in r) for r in rows)
    cap = escape("%s（單位：%s）" % (title, unit) if unit else title)
    return ('<details class="chart-data"><summary>查看圖表數據｜%s</summary><div class="tbl"><table>'
            '<caption class="small muted">%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></details>'
            % (escape(title or "圖表"), cap, h, b))


def line_chart(labels, series, title="", unit="", source="", **kw):
    out = _svg.line_chart(labels, series, title=title, unit=unit, source=source, **kw)
    if not out:
        return out
    names = list(series.keys())
    rows = [[lab] + [series[n][i] if i < len(series[n]) else None for n in names] for i, lab in enumerate(labels)]
    return out + _data_table(title, unit, ["日期／項目"] + names, rows)


def bar_chart(labels, values, title="", unit="", source="", **kw):
    out = _svg.bar_chart(labels, values, title=title, unit=unit, source=source, **kw)
    if not out:
        return out
    return out + _data_table(title, unit, ["日期／項目", "數值"], [[a, b] for a, b in zip(labels, values)])

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

__all__ = ["table", "callout", "warn", "zone_name", "zone_color", "score_chip", "esc", "toc",
           "line_chart", "bar_chart", "keypoints", "latest", "cache", "series", "backtest", "backtest_table"]


def esc(s):
    return escape(str(s))


def table(headers, rows, caption=None):
    """table(["항목","값"], [["台股",45],["美股",38]])  ※ 셀에 HTML을 쓰려면 문자열 앞에 '!'"""
    def cell(v):
        v = str(v)
        return v[1:] if v.startswith("!") else escape(v)
    h = "".join("<th>%s</th>" % cell(x) for x in headers)
    b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % cell(c) for c in r) for r in rows)
    cap = "<caption class='small muted'>%s</caption>" % escape(caption) if caption else ""
    return '<div class="tbl"><table>%s<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cap, h, b)


def callout(html):
    return '<div class="callout">%s</div>' % html


def warn(html):
    return '<div class="callout warn">%s</div>' % html


def _z():
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import config
    return config.ZONES


def zone_name(v):
    for mx, n, _c in _z():
        if v <= mx:
            return n
    return _z()[-1][1]


def zone_color(v):
    for mx, _n, c in _z():
        if v <= mx:
            return c
    return _z()[-1][2]


def score_chip(v):
    return '<b style="color:%s">%d（%s）</b>' % (zone_color(v), v, zone_name(v))


def toc(items):
    """toc([("s1","第一段"),("s2","第二段")]) → 목차"""
    li = "".join('<li><a href="#%s">%s</a></li>' % (a, escape(t)) for a, t in items)
    return '<nav class="toc" aria-label="目錄"><b>本文目錄</b><ol>%s</ol></nav>' % li


def keypoints(items):
    """글 맨 위 '3줄 요약' 박스"""
    li = "".join("<li>%s</li>" % x for x in items)
    return '<div class="keypoints"><b>重點整理</b><ul>%s</ul></div>' % li


# ── 사이트에 쌓인 실제 데이터 (글 안의 그래프를 실데이터로 그릴 때) ──
def latest():
    """data/latest.json → dict (대만·미국·일본·한국 점수와 6개월 기록)"""
    with open(os.path.join(_ROOT, "data", "latest.json"), encoding="utf-8") as f:
        return json.load(f)


def cache():
    """data/tw_cache.json → dict (가권지수·외국인·융자·풋콜 등 원재료)"""
    with open(os.path.join(_ROOT, "data", "tw_cache.json"), encoding="utf-8") as f:
        return json.load(f)


def series(name, start=None, end=None):
    """원재료 하나를 [(날짜, 값)] 으로. name: taiex / fx / margin / foreign / pcr / breadth"""
    d = cache()[name]
    out = [(k, d[k]) for k in sorted(d) if (start is None or k >= start) and (end is None or k <= end)]
    if name == "breadth":
        out = [(k, v[0] - v[1]) for k, v in out]
    return out


# ─────────────────────────────────────────────────────────────
# 恐貪雷達 回測: 지수 구간별로 이후 5/20/60거래일 가권지수 수익률 (빌드할 때마다 최신 데이터로 다시 계산)
# ─────────────────────────────────────────────────────────────
_BT = None
BT_ZONES = [("極度恐懼", 0, 24), ("恐懼", 25, 44), ("中性", 45, 54), ("貪婪", 55, 74), ("極度貪婪", 75, 100)]


def backtest():
    """{'start','end','n','zones':[{name,days,r5,w5,r20,w20,r60,w60,dd20}], 'episodes':[...], 'scores':{date:score}}"""
    global _BT
    if _BT is not None:
        return _BT
    sp = os.path.join(_ROOT, "scripts")
    if sp not in sys.path:
        sys.path.insert(0, sp)
    import update_data as U  # noqa: E402
    c = cache()
    dates = sorted(c["taiex"])
    raw = U.raw_series(c, dates)
    parts, comp, _m = U.score_series(raw, dates)
    disp = {i: U.smooth3(comp, i) for i, x in enumerate(comp) if x is not None}
    idx = [i for i in sorted(disp) if len(parts[i]) >= 6]          # 7개 지표 중 6개 이상 계산된 날만
    px = [c["taiex"][d] for d in dates]

    def fwd(i, n):
        return (px[i + n] / px[i] - 1) * 100 if i + n < len(px) else None

    zones = []
    for name, lo, hi in BT_ZONES:
        ids = [i for i in idx if lo <= disp[i] <= hi]
        z = {"name": name, "range": "%d～%d" % (lo, hi), "days": len(ids)}
        for n in (5, 20, 60):
            r = [fwd(i, n) for i in ids if fwd(i, n) is not None]
            z["r%d" % n] = sum(r) / len(r) if r else None
            z["w%d" % n] = 100.0 * sum(1 for x in r if x > 0) / len(r) if r else None
            z["n%d" % n] = len(r)
        dd = [min(px[i:i + 21]) / px[i] * 100 - 100 for i in ids if i + 20 < len(px)]
        z["dd20"] = sum(dd) / len(dd) if dd else None
        zones.append(z)
    eps, prev = [], None
    for i in idx:
        if disp[i] <= 10 and (prev is None or prev > 10):
            e = {"date": dates[i], "score": disp[i], "close": px[i], "r5": fwd(i, 5), "r20": fwd(i, 20), "r60": fwd(i, 60)}
            win = px[i:min(i + 41, len(px))]
            e["dd40"] = min(win) / px[i] * 100 - 100
            eps.append(e)
        prev = disp[i]
    _BT = {"start": dates[idx[0]], "end": dates[idx[-1]], "n": len(idx), "zones": zones, "episodes": eps,
           "scores": {dates[i]: disp[i] for i in idx}, "taiex_start": px[idx[0]], "taiex_end": px[idx[-1]]}
    return _BT


def _pct(v, sign=True):
    return "–" if v is None else (("%+.1f%%" if sign else "%.0f%%") % v)


def backtest_table(caption=None):
    """구간별 이후 수익률 표 (데이터가 쌓일수록 자동 갱신)"""
    bt = backtest()
    rows = [[z["name"] + "（" + z["range"] + "）", z["days"], _pct(z["r5"]), _pct(z["w5"], False), _pct(z["r20"]), _pct(z["w20"], False),
             _pct(z["r60"]), _pct(z["w60"], False), _pct(z["dd20"])] for z in bt["zones"]]
    cap = caption or ("恐貪雷達回測：%s～%s 共 %d 個交易日，以現行方法重新計算指數；報酬為加權指數價格變化，未含股利。"
                      % (bt["start"].replace("-", "/"), bt["end"].replace("-", "/"), bt["n"]))
    return table(["指數區間", "天數", "5日後平均", "5日上漲機率", "20日後平均", "20日上漲機率", "60日後平均", "60日上漲機率", "20日內平均最大跌幅"],
                 rows, caption=cap)
