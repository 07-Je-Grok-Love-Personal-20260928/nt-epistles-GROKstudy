# -*- coding: utf-8 -*-
import os, sys, json, re, shutil
sys.path.insert(0, os.path.dirname(__file__))
from common import page, QUOTES, VER, DATE
from eps1 import EPS1; from eps2 import EPS2; from eps3 import EPS3
from epi import epistle, mindtree, gtable, GN
from imm import map_group
import geo, p_whole, p_hist, p_doc, p_creed, p_mem, p_misc, p_maps, p_topics
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "docs")
os.makedirs(os.path.join(D, "assets", "geo"), exist_ok=True)
geo.base_svg(os.path.join(D, "assets", "geo", "med.svg"))
EPS = EPS1 + EPS2 + EPS3
order = ["rom","1co","2co","gal","eph","php","col","1th","2th","1ti","2ti","tit","phm","heb","jas","1pe","2pe","1jn","2jn","3jn","jud"]
byid = {e["id"]: e for e in EPS}; CAN = [byid[i] for i in order]
def grp(fn, title, sub, eps, intro):
    body = f'<h2 id="ov">🗂️ 本组总览</h2>' + map_group(eps, title) + f'<div class="card glass"><p>{intro}</p></div>' + mindtree(title, eps) + gtable(eps) + "".join(epistle(e) for e in eps)
    W(fn, page(fn, title, sub, body))
def convert_vs(html):
    import vref, common, re as _re
    def repl(m):
        label=_re.sub(r"<[^>]+>","",m.group(1))
        parsed=common.parse_ref(label)
        if parsed: return common.vr_span(label, parsed)
        return m.group(0)
    return _re.sub(r'<button type="button" class="vs"[^>]*>([^<]*)</button>', repl, html)
def add_table_labels(html):
    import re as _re, html as _H
    def _proc(m):
        tbl = m.group(0)
        if 'matrix-tbl' in tbl:
            return tbl
        th_m = _re.search(r'(?s)<thead>(.*?)</thead>', tbl)
        if not th_m:
            return tbl
        ths = [_re.sub(r'<[^>]+>', '', x).strip() for x in _re.findall(r'(?s)<th[^>]*>(.*?)</th>', th_m.group(1))]
        if not ths:
            return tbl
        def _row(rm):
            row = rm.group(0)
            idx = [0]
            def _td(tdm):
                i = idx[0]; idx[0] += 1
                attrs, body = tdm.group(1), tdm.group(2)
                if 'data-label=' in attrs or i >= len(ths):
                    return tdm.group(0)
                lab = _H.escape(ths[i], quote=True)
                return f'<td{attrs} data-label="{lab}">{body}</td>'
            return _re.sub(r'(?s)<td([^>]*)>(.*?)</td>', _td, row)
        return _re.sub(r'(?s)<tbody>.*?</tbody>', lambda bm: _re.sub(r'(?s)<tr[^>]*>.*?</tr>', _row, bm.group(0)), tbl)
    return _re.sub(r'(?s)<table[^>]*>.*?</table>', _proc, html)

def W(fn, html):
    import vref
    html=vref.wrap(html)
    html=convert_vs(html)
    html=add_table_labels(html)
    vref.STATS["pages"][fn]=vref.STATS.get("pages",{}).get(fn,0)
    open(os.path.join(D, fn), "w", encoding="utf-8").write(html); print("wrote", fn, len(html)//1024, "KB")
W("index.html", page("index.html", "新约书信", "罗马书到犹大书 21 卷 · 救赎历史与恩典之约 · 欧陆改革宗三项联合信条与三大普世信经", p_misc.index(CAN), "home"))
W("bible.html", page("bible.html", "整本圣经与圣约", "先看全景：书信在创造—堕落—救赎—成全的救赎历史与恩典之约中的位置", p_whole.build(CAN)))
W("history.html", page("history.html", "时间 · 故事 · 地图", "主后 30–95 年：使徒行传的故事线、保罗的行程、写作地与文化区域", p_hist.build(CAN)))
W("maps.html", page("maps.html", "地图馆 · 行程与行省", "罗马帝国行省、四次旅行、押解罗马、彼得前书五省、七教会、耶路撒冷到地极：概念图 + 可切换底图的真实地图", p_maps.build(CAN)))
from common import md
grp("paul-major.html", "保罗四大书信", "罗马书 · 哥林多前书 · 哥林多后书 · 加拉太书——福音的核心与教会的实际", EPS1,
    md("这四卷写于第一、三次宣教旅行期间（约 48–57 年），篇幅最长、教义最集中：**因信称义**（罗、加）与**十字架下的教会生活**（林前、林后）。读的顺序建议：加拉太书 → 罗马书 → 哥林多前书 → 哥林多后书。"))
grp("paul-prison.html", "帖撒罗尼迦书信 · 狱中书信", "帖前 · 帖后（早期）· 以弗所书 · 腓立比书 · 歌罗西书 · 腓利门书（罗马被囚）", EPS2[:6],
    md("帖撒罗尼迦前后书是保罗最早的书信之一，焦点是**主再来**；四卷狱中书信写于罗马软禁时（徒28:30），焦点是**基督与教会**：基督为首（西）、教会是身体（弗）、在基督里喜乐（腓）、在基督里接纳（门）。"))
grp("paul-pastoral.html", "教牧书信", "提摩太前书 · 提摩太后书 · 提多书——神的家、纯正的道、交棒", EPS2[6:],
    md("保罗晚年写给同工的三封信：怎样在神的家中行事（**提前3:15**）、怎样设立长老、怎样守住所托付的善道。提摩太后书是保罗最后的书信。"))
grp("general.html", "希伯来书 · 大公书信", "希伯来书 · 雅各书 · 彼得前后书 · 约翰一二三书 · 犹大书", EPS3,
    md("这八卷写给分散各地的信徒（因此称“大公”或“普通”书信）。希伯来书证明基督“更美”；雅各书要真信心结出行为；彼得书信教导在苦难中盼望；约翰书信给出得救确据的试验；犹大书呼吁为真道争辩。"))
W("doctrine.html", page("doctrine.html", "教义主题 · 信条对照", "十一大教义主题（含圣灵与恩赐）、三项联合信条、威斯敏斯特标准与全站希腊文术语表", p_doc.build()))
W("topics.html", page("topics.html", "专题深研", "异端辨识图谱 · 教会治理与纪律 · 书信祷告与颂赞集锦", p_topics.build()))
W("creeds.html", page("creeds.html", "三大普世信经", "使徒信经 · 尼西亚信经 · 亚他那修信经：干净背诵版、深度对比、为何有三份", p_creed.build()))
W("memory.html", page("memory.html", "记忆 · 自测", "口诀、钥字、记忆卡、钥节填空、小考、记忆宫殿与 21 天计划", p_mem.build(CAN)))
json.dump([[k, str(a), b] for k, a, b in QUOTES], open(os.path.join(ROOT, "build", "quotes.json"), "w"), ensure_ascii=False, indent=0)
stats_f = os.path.join(ROOT, "build", "verify_stats.json")
stats = json.load(open(stats_f)) if os.path.exists(stats_f) else [["状态", "尚未运行 verify.py"]]
W("sources.html", page("sources.html", "学习指南 · 来源与校验", "学习路线、笔记标记图例、引用来源、逐字校验与版本记录", p_misc.sources(stats)))
open(os.path.join(D, ".nojekyll"), "w").write("")
import vref, rcuv, json as _json
stats_r=rcuv.build_json(D, os.path.join(ROOT,"build","vstats.json"))
print("quotes:", len(QUOTES))
print("vrefs found", vref.STATS["refs"], "unique", len(vref.REFS), "rcuv", stats_r)
