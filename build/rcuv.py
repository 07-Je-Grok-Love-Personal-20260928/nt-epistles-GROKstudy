# -*- coding: utf-8 -*-
"""v4.0.0 经文数据层：和合本修订版（RCUV 2010，简体）。
来源：信望爱站 bible.fhl.net JSON API（version=rcuv, gb=1），1189 章缓存在 /workspace/rcuv_raw（可用 /workspace/rcuv_fetch.py 重新抓取）。
- verses(ref)：给正文里的「钥节卡 / 填空」取纯文本。
- build_json(docs)：只把全站实际引用到的经节打包成 docs/assets/data/rcuv/<BOOK>.json（按卷懒加载）。"""
import json, os, re
import vref
RAW = os.environ.get("RCUV_RAW", "/workspace/rcuv_raw/")
T2S = str.maketrans({'裏':'里','羣':'群','鈎':'钩','窰':'窑','躭':'耽','峯':'峰','銹':'锈','徵':'征','稭':'秸','粃':'秕','摺':'折'})
FN = re.compile(r'\(\s*\[\s*(\d+)\.(\d+)(?:\s*[-–]\s*[\d.]+)?\s*\]\s*((?:[^()]|\([^()]*\))*)\)')
_CH = {}
FN2 = re.compile(r'\[\s*(\d+)\.(\d+)\s*\]\s*([^()\[\]]*)\)')
def _clean(t):
    t = re.sub(r'<br\s*/?>', '\n', t); t = re.sub(r'<u>(.*?)</u>', r'{\1}', t, flags=re.S); t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'[ \t\u3000]+', '', t); t = re.sub(r'\n+', '\n', t).strip().translate(T2S)
    return t
def chapter(code, c):
    k = (code, c)
    if k in _CH: return _CH[k]
    f = f'{RAW}{code}.{c}.json'
    d = {}; meta = {}; S = []
    if os.path.exists(f):
        for r in json.load(open(f, encoding='utf-8'))['record']:
            t = r['bible_text']; sec = int(r['sec'])
            heads = [re.sub(r'<[^>]+>|\s+', '', h).translate(T2S) for h in re.findall(r'<h2>(.*?)</h2>', t, flags=re.S)]
            par = [p.strip() for p in re.findall(r'（#([^）|]*)\|?）', t)]
            t = re.sub(r'<h2>.*?</h2>', '', t, flags=re.S); t = re.sub(r'（#[^）]*）', '', t)
            meta[sec] = (heads, par); S.append(f'\x01{sec}\x02' + t)
        S = re.sub(r'\(v\s*\d+\(v\*\s*', '', ''.join(S))
        notes = {}
        def owner(pos):
            m = None
            for m in re.finditer(r'\x01(\d+)\x02', S[:pos]): pass
            return int(m.group(1)) if m else 0
        def rep(m):
            notes.setdefault(owner(m.start()), []).append(_clean(re.sub(r'\x01\d+\x02', '', m.group(3))))
            return ''.join(re.findall(r'\x01\d+\x02', m.group(0)))
        S = FN.sub(rep, S); S = FN2.sub(rep, S)
        for m in re.finditer(r'\x01(\d+)\x02([^\x01]*)', S):
            sec = int(m.group(1)); d[sec] = (_clean(m.group(2)), meta[sec][0], meta[sec][1], notes.get(sec, []))
    _CH[k] = d; return d
def plain(t): return t.replace('{', '').replace('}', '').replace('\n', '')
def verses(ref):
    """ref 形如 太5:3-12 / 约3:16 / 创12:1-3（单章）；返回去掉专名号与分行的纯文本。"""
    m = re.match(r'^(\D+?)\s*(\d+):(\d+)(?:-(\d+))?$', ref.strip())
    if not m: raise ValueError(ref)
    code = vref.NAME[m[1]]; c, v1, v2 = int(m[2]), int(m[3]), int(m[4] or m[3])
    ch = chapter(code, c)
    if not all(v in ch for v in range(v1, v2+1)): raise KeyError(ref)
    return ''.join(plain(ch[v][0]) for v in range(v1, v2+1))
CAP = 40
def build_json(site, out_stats):
    books = sorted({code for code, *_ in vref.REFS})
    miss = []; omit = []; tot = 0; out = {}
    for b in books:
        o = {'v': {}, 'n': {}, 'h': {}, 'm': {}}
        chs = vref.VC.get(b) or {}
        for cs, vmax in chs.items():
            c = int(cs); d = chapter(b, c)
            if not d:
                for v in range(1, int(vmax)+1):
                    miss.append(f'{b}.{c}.{v}'); tot += 1
                continue
            o['m'][str(c)] = max(d)
            heads = []
            for v in sorted(d):
                tot += 1
                text, hs, par, notes = d[v]
                if text:
                    o['v'].setdefault(str(c), {})[str(v)] = text
                else:
                    o['v'].setdefault(str(c), {})[str(v)] = ''; omit.append(f'{b}.{c}.{v}')
                if notes: o['n'].setdefault(str(c), {})[str(v)] = notes
                for h in hs: heads.append([v, h, ';'.join(par)])
            if heads: o['h'][str(c)] = heads
        if not o['n']: del o['n']
        if o['v'] or o.get('h'): out[b] = o
    D = os.path.join(site, 'assets', 'data', 'rcuv'); os.makedirs(D, exist_ok=True)
    for f in os.listdir(D): os.remove(os.path.join(D, f))
    sz = 0
    for b, o in out.items():
        s = json.dumps(o, ensure_ascii=False, separators=(',', ':')); open(os.path.join(D, b + '.json'), 'w', encoding='utf-8').write(s); sz += len(s.encode())
    emb = tot - len(miss) - len(omit)
    st = {'refs': vref.STATS['refs'], 'unique_refs': len(vref.REFS), 'pages': vref.STATS['pages'], 'needed': tot, 'embedded': emb, 'missing': miss, 'omitted_in_rcuv': omit,
          'chapters_with_headings': sum(len(o['h']) for o in out.values()), 'books': len(out), 'kb': sz // 1024}
    json.dump(st, open(out_stats, 'w'), ensure_ascii=False, indent=0)
    print(f"RCUV: {st['refs']} refs ({st['unique_refs']} unique) · verses needed {tot}, embedded {emb}, missing {len(miss)} · {len(out)} books · {sz//1024} KB")
    return st
