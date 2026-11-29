# -*- coding: utf-8 -*-
import json, re, html as H
from bible import verses
CCI = "/workspace/cci"
VER = "v5.0.1"; DATE = "2026-11-29"; ASSET_V = "20261129c"
def strip(t): return re.sub(r'\^\d+', '', t)
_c = json.load(open(f"{CCI}/creeds.json")); _h = json.load(open(f"{CCI}/heidelberg.json"))
_b = json.load(open(f"{CCI}/belgic.json")); _d = json.load(open(f"{CCI}/dort.json"))
HCQ = {q['q']: dict(q, ld=l['number'], url=l.get('url', _h['url'])) for l in _h['lordsdays'] for q in l['questions']}
BCA = {a['number']: a for a in _b['articles']}
DH = {1: _d['heads'][0], 2: _d['heads'][1], 3: _d['heads'][2], 4: _d['heads'][2], 5: _d['heads'][3]}
DLAB = {1: "第一项教义", 2: "第二项教义", 3: "第三、四项教义", 4: "第三、四项教义", 5: "第五项教义"}
CREEDS = _c
QUOTES = []   # (source_key, text) for verification
def bc_body(n): return strip(BCA[n]['text']).split('\n\n- ')[0].strip()
def dort_art(h, n):
    for a in DH[h]['articles']:
        if a['number'] == n: return a
    raise KeyError((h, n))
def dort_body(h, n): return strip(dort_art(h, n)['text']).split('\n\n- ')[0].strip()
def esc(s): return H.escape(s, quote=True)

import vref
CUR_NOTES=[]
BASE_NOTES=[
"信经与三项联合信条的中文正文及本站引文，均逐字取自 <a href=\"https://ccifellowship.org/books/book-of-praise\" target=\"_blank\" rel=\"noopener\">ccifellowship.org《敬拜手册》</a>，构建时与现场页面及本地 JSON 程序核对。",
"弹出经文为<strong>和合本修订版（RCUV，2010）</strong>简体文本，离线打包；原始 JSON 来自信望爱站 bible.fhl.net（version=rcuv）。正文中先前核对过的引文摘句仍为和合本（CUV），与弹出层版本可能用词不同。",
"地图上的行省范围、航线与箭头是教学示意，不是精密复原的古代道路。互动底图可在 OpenStreetMap、CARTO、Esri、OpenTopoMap、DARE 等来源间切换；某一来源失败会自动改用下一个，全部失败则使用本站打包的 Natural Earth 矢量（公有领域）。概念讲解图为离线 SVG，不依赖网络。",
"年代采用保守福音派与改革宗学者常用的近似值（多依据迦流铭文、使徒行传与教父记载），个别书卷有不同主张。",
"图标记忆地图的图块标题与图标为本站学习辅助，不是信条或圣经原文；点按图块可查看说明并跳到对应章节。短标题完整显示，不截断。"
,"讲解、图表、口诀与记忆钩为本站学习整理，不是任何教会的正式文件；权威在圣经，其次在教会公认的信条。"
]
def src(html):
    """Register a provenance/disclaimer note; returns empty so it leaves the body."""
    CUR_NOTES.append(html); return ""
def srcbox():
    items=BASE_NOTES+CUR_NOTES; CUR_NOTES.clear()
    # de-dup while preserving order
    seen=set(); out=[]
    for t in items:
        if t in seen: continue
        seen.add(t); out.append(t)
    body="".join(f"<p>{t}</p>" for t in out)
    return ('<h2 id="src">来源与说明</h2><details class="srcbox" id="src-notes"><summary>展开本页的数据出处、图例说明与局限</summary>'
            f'<div class="srcbox-b">{body}<p>各版来源目录与校验表见 <a href="sources.html">来源 · 校验</a>。</p></div></details>')
def parse_ref(r):
    m=re.match(r"^(\D+?)\s*(\d+):(\d+)(?:-(\d+)(?::(\d+))?)?$", r.strip())
    if not m: return None
    code=vref.NAME.get(m.group(1))
    if not code: return None
    c1,v1=int(m.group(2)),int(m.group(3))
    if m.group(5): c2,v2=int(m.group(4)),int(m.group(5))
    elif m.group(4): c2,v2=c1,int(m.group(4))
    else: c2,v2=c1,v1
    if not vref.ok(code,c1,v1) or not vref.ok(code,c2,v2): return None
    return code,c1,v1,c2,v2
def vr_span(label, parsed=None):
    parsed=parsed or parse_ref(label)
    if not parsed: return esc(label)
    code,c1,v1,c2,v2=parsed
    vref.REFS.add((code,c1,v1,c2,v2)); vref.STATS["refs"]+=1
    return f'<span class="vr" data-r="{vref._key(code,c1,v1,c2,v2)}" tabindex="0" role="button">{esc(label)}</span>'

def cq(item, compact=False):
    """返回逐字引文块（来自 ccifellowship.org）。item: ('hc',n[,excerpt]) / ('bc',n[,excerpt]) / ('dort',head,n[,excerpt])"""
    kind = item[0]
    if kind == 'hc':
        n = item[1]; q = HCQ[n]; full = strip(q['answer']); qq = strip(q['question'])
        ex = item[2] if len(item) > 2 else None
        label = f"海德堡要理问答 第{n}问（主日{q['ld']}）"; url = q['url']
        body = ex or full
        if ex: assert ex in full, ("HC", n, ex)
        QUOTES.append(('hc', n, body)); QUOTES.append(('hcq', n, qq))
        inner = f'<p class="q">{esc(qq)}</p><p class="a">{esc(body)}</p>'
        cls = "hc"
    elif kind == 'bc':
        n = item[1]; a = BCA[n]; full = bc_body(n); ex = item[2] if len(item) > 2 else None
        if ex: assert ex in full, ("BC", n, ex)
        body = ex or full; label = f"比利时信条 {a['title']}"; url = a['url']
        QUOTES.append(('bc', n, body)); inner = "".join(f'<p>{esc(p)}</p>' for p in body.split('\n\n') if p.strip()); cls = "bc"
    else:
        h, n = item[1], item[2]; a = dort_art(h, n); full = dort_body(h, n); ex = item[3] if len(item) > 3 else None
        if ex: assert ex in full, ("DORT", h, n, ex)
        body = ex or full; label = f"多特信经 {DLAB[h]} {a['title']}"; url = a['url']
        QUOTES.append(('dort', (h, n), body)); inner = "".join(f'<p>{esc(p)}</p>' for p in body.split('\n\n') if p.strip()); cls = "dt"
    part = "（节录）" if len(item) > (3 if kind == 'dort' else 2) else ""
    return (f'<blockquote class="cci {cls}" data-cci="{kind}"><div class="cci-h"><span class="tag">{"📘" if cls=="hc" else "📗" if cls=="bc" else "📕"} {esc(label)}{part}</span>'
            f'<a href="{url}" target="_blank" rel="noopener">CCI 原文 ↗</a></div>{inner}</blockquote>')

VCACHE = {}
def vtext(ref):
    if ref in VCACHE: return VCACHE[ref]
    t = None
    m = re.match(r'^(\D+?)(\d+):(\d+)(?:-(\d+))?$', ref)
    if m:
        try: t = verses(ref)
        except Exception as e: print("VERSE FAIL", ref, e); t = None
    VCACHE[ref] = t; return t

def md(s):
    s = esc(s).replace("&quot;", "\"")
    def vref(m):
        r = H.unescape(m.group(1)); sp=vr_span(r)
        if sp!=esc(r): return sp
        t = vtext(r)
        if t: return f'<span class="vr" data-r="" data-legacy="{esc(r)}" tabindex="0" role="button">{esc(r)}</span>'
        return f'<span class="vs0">{esc(r)}</span>'
    s = re.sub(r'\{\{(.+?)\}\}', vref, s)
    s = re.sub(r'\+\+(.+?)\+\+', r'<span class="app">\1</span>', s)
    s = re.sub(r'@@(.+?)@@', r'<span class="mnemo">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b class="key">\1</b>', s)
    s = re.sub(r'!!(.+?)!!', r'<span class="hard">\1</span>', s)
    s = re.sub(r'==(.+?)==', r'<span class="cov">\1</span>', s)
    s = re.sub(r'\[\[(.+?)\]\]', r'<span class="term">\1</span>', s)
    return s

def verse_card(ref, cls=""):
    t = vtext(ref); assert t, ref
    return f'<figure class="kv {cls}"><blockquote>{esc(t)}</blockquote><figcaption>— {vr_span(ref)}（正文摘句：和合本；点按出处看修订版）</figcaption></figure>'
TIPN={"key":("重点","✦"),"hard":("难点","⚠"),"cov":("圣约","🤝"),"term":("术语","◈"),"app":("应用","🌱"),"mnemo":("记忆","🧠")}
def tip(kind, title, body):
    n,ic=TIPN[kind]
    return f'<aside class="tip t-{kind}"><span class="tip-k">{ic} {n}</span><b>{title}</b><p>{md(body)}</p></aside>' 

NAV = [("index.html","🏠","首页"),("bible.html","📜","圣经·圣约"),("history.html","🗺️","时间线"),("maps.html","🧭","地图馆"),
       ("paul-major.html","⚖️","四大书信"),("paul-prison.html","⛓️","狱中书信"),("paul-pastoral.html","🏠","教牧书信"),
       ("general.html","⛪","大公书信"),("doctrine.html","📘","教义"),("creeds.html","✝️","三大信经"),
       ("memory.html","🧠","记忆"),("sources.html","🔖","来源")]

CN="一二三四五六七八九十"
def cn(n):
    if n<=0: return str(n)
    if n<=10: return CN[n-1]
    if n<20: return "十"+CN[n-11]
    if n%10==0: return CN[n//10-1]+"十"
    return CN[n//10-1]+"十"+CN[n%10-1]

def _plain(t):
    t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'^[一二三四五六七八九十百]+、\s*','',t)
    t=re.sub(r'^\d+\.\d+(?:\.\d+)?\s*','',t)
    return t.strip()

def number_and_toc(body, fn=""):
    rx=re.compile(r'<h([2-4]) id="([^"]+)"([^>]*)>(.*?)</h\1>', re.S)
    n2=n3=n4=0; items=[]; parts=[]; last=0
    for m in rx.finditer(body):
        lv,hid,attrs,inner=int(m.group(1)),m.group(2),m.group(3),m.group(4)
        if lv==2: n2+=1; n3=0; n4=0; num=cn(n2)+"、"
        elif lv==3: n3+=1; n4=0; num=f"{n2}.{n3} "
        else: n4+=1; num=f"{n2}.{n3}.{n4} "
        plain=_plain(inner)
        stripped=re.sub(r'^[一二三四五六七八九十百]+、\s*','',re.sub(r'^\d+\.\d+(?:\.\d+)?\s*','',inner,count=1),count=1)
        labeled=f'<span class="hnum">{num}</span>{stripped}'
        parts.append(body[last:m.start()]); parts.append(f'<h{lv} id="{hid}"{attrs}>{labeled}</h{lv}>'); last=m.end()
        items.append((lv,hid,num+plain))
    parts.append(body[last:]); body="".join(parts)
    return body, toc_html(items, fn)

def toc_html(items, fn):
    g=['<div class="toc-sec" id="toc-global"><div class="toc-sh">全站</div><ol class="toc-g">']
    for i,(h,ic,t) in enumerate(NAV,1):
        g.append(f'<li><a href="{h}" class="{"on" if h==fn else ""}"><span class="hnum">{cn(i)}、</span>{ic} {t}</a></li>')
    g.append('</ol></div>')
    if not items:
        return "".join(g)+'<div class="toc-sec"><div class="toc-sh">本页</div><p class="toc-empty">本页无分节标题。</p></div>'
    def close_to(lv, st):
        out=[]
        while st and st[-1]>=lv:
            out.append('</ol></li>'); st.pop()
        return "".join(out)
    html=['<div class="toc-sec" id="toc-page"><div class="toc-sh">本页</div><ol class="toc-l">']
    st=[]
    for lv,hid,txt in items:
        html.append(close_to(lv, st))
        html.append(f'<li class="toc-n lv{lv}" data-lv="{lv}"><div class="toc-row"><button type="button" class="toc-tw" aria-expanded="true" hidden aria-label="折叠"></button><a href="#{hid}" class="t{lv}">{esc(txt)}</a></div><ol>')
        st.append(lv)
    html.append(close_to(1, st))
    html.append('</ol></div>')
    return "".join(g)+"".join(html)

def page(fn, title, sub, body, hero_cls="", extra_head=""):
    vref.REFS.add(("ROM",1,17,1,17))
    body, toc = number_and_toc(body, fn)
    nav = "".join(f'<a href="{h}" class="{"on" if h==fn else ""}"><span>{i}</span>{t}</a>' for h, i, t in NAV)
    idx = [h for h, _, _ in NAV].index(fn)
    prv = NAV[idx-1] if idx > 0 else None; nxt = NAV[idx+1] if idx < len(NAV)-1 else None
    pn = '<nav class="pn">' + (f'<a href="{prv[0]}">← {prv[1]} {prv[2]}</a>' if prv else '<span></span>') + (f'<a href="{nxt[0]}">{nxt[1]} {nxt[2]} →</a>' if nxt else '<span></span>') + '</nav>'
    pref = (f'<link rel="prefetch" href="{prv[0]}">' if prv else '') + (f'<link rel="prefetch" href="{nxt[0]}">' if nxt else '')
    return f"""<!doctype html><html lang="zh-CN" data-theme="night"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)} · 新约书信深读 GROKstudy</title><meta name="description" content="{esc(sub)}">
<script>try{{var t=localStorage.getItem('nt-theme');if(t)document.documentElement.dataset.theme=t;if(localStorage.getItem('nt-toc')==='0')document.documentElement.classList.add('toc-off');var w=parseInt(localStorage.getItem('nt-tocw')||'0',10);if(w>=200&&w<=800)document.documentElement.style.setProperty('--tocw',w+'px')}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/style.css?v={ASSET_V}"><link rel="stylesheet" href="assets/imm.css?v={ASSET_V}">{pref}{extra_head}</head><body>
<a class="skip" href="#main">跳到正文</a>
<div class="bg" aria-hidden="true"><i></i><i></i><i></i></div><div class="clouds" aria-hidden="true"><i></i><i></i><i></i></div><div id="prog"></div>
<header class="top"><button id="tocbtn" class="ib" aria-label="目录" title="显示/隐藏目录 (T)">☰</button><a class="brand" href="index.html">📖 新约书信<b>深读</b></a>
<nav class="mainnav">{nav}</nav><button id="navbtn" class="ib" aria-label="页面菜单">▦</button><button id="themebtn" class="ib" aria-label="切换主题" title="切换明暗">🌗</button></header>
<div class="navdrop" id="navdrop">{nav}</div>
<div id="tocwrap">
<aside id="toc" aria-label="目录">
<div class="toc-h"><b>📑 目录</b>
<div class="toc-btns"><button type="button" class="btn sm" id="toc-ex" title="全部展开">全部展开</button><button type="button" class="btn sm" id="toc-col" title="全部折叠">全部折叠</button></div>
<input id="tocq" type="search" placeholder="筛选目录…" aria-label="筛选目录"><button class="ib sm" id="tocx" aria-label="收起目录">✕</button></div>
{toc}
</aside>
<div id="tocresizer" role="separator" aria-orientation="vertical" aria-label="拖动调整目录宽度" tabindex="0"></div>
</div>
<div id="scrim"></div>
<main id="main"><section class="hero {hero_cls}"><div class="hero-in"><p class="eyebrow">新约书信 · 欧陆改革宗深读 · {VER}</p><h1>{title}</h1><p class="sub">{sub}</p></div></section>
<div class="legend" id="legend"><span class="key">重点</span><span class="hard">难点</span><span class="cov">圣约</span><span class="term">术语</span><span class="app">应用</span><span class="mnemo">记忆</span><span class="vr" data-r="ROM.1.17" tabindex="0" role="button">罗1:17</span><small class="lg-vs">点按蓝色出处，弹出和合本修订版</small><span class="lg-cci">📘📗📕 CCI 逐字引文</span></div>
{body}
{pn}
{srcbox()}
<footer class="foot glass"><p>新约书信深读 · nt-epistles-{DATE.replace("-","")}-{VER}-GROKstudy</p></footer>
</main><button id="totop" class="fab" aria-label="回到顶部">↑</button>
<script src="assets/app.js?v={ASSET_V}" defer></script><script src="assets/maps.js?v={ASSET_V}" defer></script><script src="assets/verse.js?v={ASSET_V}" defer></script><script src="assets/imm.js?v={ASSET_V}" defer></script></body></html>"""


_W = json.load(open("/workspace/Westminster-Standards-GROKstudy/generator/data/standards.json"))
def _ws(t): return re.sub(r'⟦\d+⟧', '', t)
def wq(kind, a, b=None, ex=None):
    """威斯敏斯特引文（RTF-USA 简体中文译本，贾少彬 译）。kind: wcf(ch,sec) / wsc(q) / wlc(q)"""
    if kind == 'wcf':
        full = _ws(_W['wcf'][a-1]['secs'][b-1]['text']); label = f"威斯敏斯特信仰告白 {a}.{b}（{_W['wcf'][a-1]['title']}）"
    else:
        it = _W[kind][a-1]; full = _ws(it['ques']) + "　" + _ws(it['ans']); label = ("威斯敏斯特小要理问答" if kind=='wsc' else "威斯敏斯特大要理问答") + f" 第{a}问"
    body = ex or full
    if ex: assert ex in full, (kind, a, b, ex)
    QUOTES.append(('w'+kind, (a, b), body))
    return (f'<blockquote class="cci ws" data-cci="w"><div class="cci-h"><span class="tag">📙 {esc(label)}{"（节录）" if ex else ""}</span>'
            f'<span class="src">RTF-USA 中文译本</span></div><p>{esc(body)}</p></blockquote>')
