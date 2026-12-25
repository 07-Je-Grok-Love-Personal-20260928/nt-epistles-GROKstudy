# -*- coding: utf-8 -*-
"""v6.0.0 可视化模块：论证流程图（罗 1–8 / 来 7–10 / 加 2–3）、主题 × 21 卷热力矩阵、写作地 → 收信地关系示意图。"""
from common import md, esc

FLOWS = {
    "rom": (
        "🗺️ 罗马书 1–8 章论证流程图（知罪 → 称义 → 联合 → 得荣）",
        [
            ("1:18–3:20", "🌑 普世定罪", "外邦人压制真理，犹太人有律法却不守，全人类在神法庭前无可推诿。", "#ff5a7a", "{{罗3:23}}"),
            ("3:21–4:25", "⚖️ 因信称义", "基督作挽回祭满足神公义；如亚伯拉罕在受割礼前因信算为义。", "#ffc44d", "{{罗3:25}}"),
            ("5:1–5:21", "🤝 两大元首", "在亚当里众人被定罪而死；在末后亚当基督里众人白白称义得生命。", "#c084fc", "{{罗5:19}}"),
            ("6:1–7:25", "🌱 联合与争战", "受洗归入基督的死与复活，脱离罪的奴役；律法圣洁却无力胜过肉体。", "#3ee0a0", "{{罗6:4}}"),
            ("8:1–8:39", "👑 圣灵与得荣", "在基督里不再定罪，圣灵印证儿子名分；预知→预定→呼召→称义→得荣永不隔绝。", "#5eb0ff", "{{罗8:30}}"),
        ]
    ),
    "heb": (
        "🗺️ 希伯来书 7–10 章论证流程图（祭司 → 新约 → 圣所 → 献祭）",
        [
            ("7:1–7:28", "👑 麦基洗德等次", "亚伯拉罕向麦基洗德献十分之一；基督按无穷生命大能永远作大祭司，远超利未祭司。", "#ffc44d", "{{来7:25}}"),
            ("8:1–8:13", "📜 更美之约", "引用耶31:31-34：律法写在心版、罪孽不再记念，旧约礼仪渐旧渐衰。", "#c084fc", "{{来8:6}}"),
            ("9:1–9:28", "🏛️ 天上真圣所", "地上会幕只是影像；基督借永远的灵带自己的血一次进入天上真圣所。", "#5eb0ff", "{{来9:12}}"),
            ("10:1–10:18", "✝️ 一次永远成全", "牛羊的血不能除罪；基督一次献上自己，便叫得以成圣的人永远完全。", "#3ee0a0", "{{来10:14}}"),
            ("10:19–10:39", "🚪 坦然进前", "既借宝血开通又新又活的路，就当存诚心亲近神、不可停止聚会、警醒不退后。", "#ff5a7a", "{{来10:19-25}}"),
        ]
    ),
    "gal": (
        "🗺️ 加拉太书 2–3 章法庭式论证流程图（唯独信心 → 亚伯拉罕之约 → 儿子名分）",
        [
            ("2:11–2:14", "⚡ 安提阿冲突", "彼得因怕奉割礼的人退去与外邦人同席，保罗当面抵挡：这不合福音真理。", "#ff5a7a", "{{加2:14}}"),
            ("2:15–2:21", "⚖️ 唯独因信称义", "人称义不是因行律法，乃因信耶稣基督；若义借律法得，基督就是徒然死了。", "#ffc44d", "{{加2:16}}"),
            ("3:1–3:9", "🔥 圣灵与亚伯拉罕", "领受圣灵是因听信福音，不是靠行律法；亚伯拉罕信神算为义，万国必因信得福。", "#5eb0ff", "{{加3:6-8}}"),
            ("3:10–3:18", "✝️ 咒诅与应许", "凡靠律法的都在咒诅下；基督为我们受了咒诅，430年后颁布的律法不能废掉先立的应许。", "#c084fc", "{{加3:13}}"),
            ("3:19–3:29", "🕊️ 脱离训蒙师傅", "律法原是暂时的训蒙师傅引到基督；既已信主受洗披戴基督，皆同为神的儿子与后嗣。", "#3ee0a0", "{{加3:24-29}}"),
        ]
    ),
}

def flowchart_html(bid):
    f = FLOWS.get(bid)
    if not f:
        return ""
    title, steps = f
    nodes = []
    for idx, (rng, head, desc, col, ref) in enumerate(steps, 1):
        arr = '<div class="af-arr" aria-hidden="true"><span>➜</span></div>' if idx < len(steps) else ""
        nodes.append(
            f'<div class="af-node glass" style="--ac:{col};--i:{idx}">'
            f'<div class="af-top"><span class="af-n">{idx}</span><span class="af-rng">{esc(rng)}</span></div>'
            f'<b>{esc(head)}</b>'
            f'<p>{md(desc)}</p>'
            f'<div class="af-ref">{md(ref)}</div>'
            f'</div>{arr}'
        )
    return (
        f'<div class="af-wrap" id="{bid}-flow">'
        f'<h4 id="{bid}-flow-t">{esc(title)}</h4>'
        f'<div class="af-track">{"".join(nodes)}</div>'
        f'</div>'
    )

# 主题 × 21 卷热力矩阵：0=未突出, 1=提及, 2=重要, 3=核心主轴
THEMES = [
    ("just", "称义", "#ffc44d"),
    ("sanc", "成圣", "#3ee0a0"),
    ("chri", "基督论", "#5eb0ff"),
    ("eccl", "教会论", "#2dd4bf"),
    ("spir", "圣灵", "#ff7ab6"),
    ("cove", "圣约", "#c084fc"),
    ("suff", "受苦", "#ff5a7a"),
    ("esch", "末世", "#ff9f43"),
]

HEAT = {
    "rom": [3, 3, 2, 2, 3, 3, 2, 2],
    "1co": [1, 3, 2, 3, 3, 2, 1, 3],
    "2co": [2, 2, 2, 2, 2, 3, 3, 2],
    "gal": [3, 2, 2, 1, 3, 3, 1, 1],
    "eph": [2, 3, 3, 3, 3, 2, 1, 1],
    "php": [2, 2, 3, 2, 1, 1, 3, 2],
    "col": [1, 2, 3, 2, 1, 2, 1, 1],
    "1th": [1, 3, 1, 2, 2, 1, 2, 3],
    "2th": [1, 2, 1, 2, 1, 1, 2, 3],
    "1ti": [1, 2, 2, 3, 1, 1, 1, 1],
    "2ti": [1, 2, 2, 2, 2, 1, 3, 2],
    "tit": [2, 3, 2, 3, 2, 1, 1, 2],
    "phm": [2, 2, 1, 2, 1, 2, 1, 0],
    "heb": [2, 2, 3, 2, 2, 3, 3, 2],
    "jas": [2, 3, 1, 2, 1, 2, 2, 2],
    "1pe": [1, 3, 2, 2, 2, 3, 3, 2],
    "2pe": [1, 3, 2, 1, 2, 1, 1, 3],
    "1jn": [2, 3, 3, 2, 2, 2, 1, 2],
    "2jn": [0, 2, 3, 2, 0, 1, 0, 1],
    "3jn": [0, 2, 1, 3, 0, 1, 0, 0],
    "jud": [1, 2, 2, 2, 2, 1, 1, 3],
}

PG_MAP = {
    "major": "paul-major.html",
    "early": "paul-prison.html",
    "prison": "paul-prison.html",
    "pastoral": "paul-pastoral.html",
    "heb": "general.html",
    "gen": "general.html",
}

LVL_TEXT = {0: "·", 1: "○", 2: "◐", 3: "●"}
LVL_TIP = {0: "未单列", 1: "提及", 2: "重要", 3: "核心主轴"}

def theme_matrix_html(eps):
    pills = '<button type="button" class="mx-f on" data-col="-1">全部主题</button>' + "".join(
        f'<button type="button" class="mx-f" data-col="{i}" style="--tc:{c}">{esc(n)}</button>'
        for i, (_, n, c) in enumerate(THEMES)
    )
    ths = "".join(f'<th style="--tc:{c}">{esc(n)}</th>' for _, n, c in THEMES)
    rows = []
    for e in eps:
        bid = e["id"]
        href = f'{PG_MAP[e["g"]]}#{bid}'
        vals = HEAT.get(bid, [1]*8)
        tds = []
        for idx, v in enumerate(vals):
            _, tn, tc = THEMES[idx]
            tds.append(
                f'<td class="mx-c l{v}" data-col="{idx}" style="--tc:{tc}" title="{esc(e["n"])} · {esc(tn)}：{LVL_TIP[v]}">'
                f'<a href="{href}" aria-label="{esc(e["n"])} {esc(tn)} {LVL_TIP[v]}">{LVL_TEXT[v]}</a></td>'
            )
        rows.append(
            f'<tr><th scope="row" class="mx-bk"><a href="{href}">{e["ic"]} {esc(e["ab"])}</a></th>{"".join(tds)}</tr>'
        )
    return (
        '<h2 id="theme-matrix">🔥 跨卷对照：21 卷 × 八大核心主题热力矩阵</h2>'
        '<div class="mx-wrap glass" id="mx-wrap">'
        f'<div class="mx-bar" role="group" aria-label="高亮主题">{pills}</div>'
        '<div class="mx-legend"><span>● 核心主轴</span><span>◐ 重要</span><span>○ 提及</span><span>· 未单列</span><span class="mx-swipe">← 左右滑动查看全部主题 →</span></div>'
        '<div class="tbl mx-scroll"><table class="matrix-tbl"><thead><tr><th>书卷</th>' + ths + '</tr></thead>'
        '<tbody>' + "".join(rows) + '</tbody></table></div>'
        '</div>'
    )

def write_send_svg():
    """响应式 SVG：写作地 → 收信地关系示意图（含动画虚线弧）。"""
    # 左侧 5 个写作地，右侧 7 个收信区
    lefts = [
        ("rom_w", "🏛️ 罗马（被囚/晚年）", 120, 70, "#a78bfa"),
        ("eph_w", "🏺 以弗所（三旅/晚年）", 120, 155, "#ffc44d"),
        ("cor_w", "⚓ 哥林多（二/三旅）", 120, 240, "#4fb3ff"),
        ("mac_w", "⛰️ 马其顿（三旅/晚年）", 120, 325, "#3fd39a"),
        ("jer_w", "🕊️ 耶路撒冷 / 巴勒斯坦", 120, 410, "#2dd4bf"),
    ]
    rights = [
        ("rom_r", "罗马教会", 700, 62, "#ffc44d"),
        ("cor_r", "哥林多教会", 700, 122, "#ffc44d"),
        ("mac_r", "腓立比 · 帖撒罗尼迦", 700, 182, "#4fb3ff"),
        ("asi_r", "以弗所 · 歌罗西 · 老底嘉", 700, 242, "#a78bfa"),
        ("gal_r", "加拉太 · 克里特", 700, 302, "#3fd39a"),
        ("pet_r", "小亚细亚五省", 700, 362, "#ff6b8b"),
        ("dis_r", "散居信徒 / 普世教会", 700, 422, "#2dd4bf"),
    ]
    L = {k: (x, y, c) for k, _, x, y, c in lefts}
    R = {k: (x, y, c) for k, _, x, y, c in rights}
    # (from, to, label, bend_y_offset, color)
    arcs = [
        ("rom_w", "asi_r", "弗 · 西 · 门 · 提后", -32, "#a78bfa"),
        ("rom_w", "mac_r", "腓", -12, "#a78bfa"),
        ("rom_w", "pet_r", "彼前 · 彼后", 28, "#ff6b8b"),
        ("eph_w", "cor_r", "林前", -20, "#ffc44d"),
        ("eph_w", "dis_r", "约壹 · 约贰 · 约叁", 16, "#ffc44d"),
        ("cor_w", "rom_r", "罗", -34, "#4fb3ff"),
        ("cor_w", "mac_r", "帖前 · 帖后", -10, "#4fb3ff"),
        ("mac_w", "cor_r", "林后", 10, "#3fd39a"),
        ("mac_w", "asi_r", "提前", 14, "#3fd39a"),
        ("mac_w", "gal_r", "多（往克里特）", 8, "#3fd39a"),
        ("jer_w", "gal_r", "加（叙利亚安提阿）", -18, "#2dd4bf"),
        ("jer_w", "dis_r", "雅 · 犹 · 来", 12, "#2dd4bf"),
    ]
    parts = [
        '<rect width="840" height="470" rx="18" class="ws-bg"/>',
        '<text x="120" y="30" text-anchor="middle" class="ws-hd">✍️ 主要写作地</text>',
        '<text x="410" y="30" text-anchor="middle" class="ws-sub">书信传递方向与归属</text>',
        '<text x="700" y="30" text-anchor="middle" class="ws-hd">📬 主要收信地</text>',
    ]
    for i, (fk, tk, lab, dy, col) in enumerate(arcs):
        x1, y1, _ = L[fk]
        x2, y2, _ = R[tk]
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2 + dy
        parts.append(
            f'<path class="ws-arc" d="M{x1+96},{y1} Q{mx:.0f},{my:.0f} {x2-96},{y2}" '
            f'fill="none" stroke="{col}" stroke-width="2.2" stroke-opacity=".75" style="animation-delay:{i*0.08:.2f}s"/>'
        )
        lx = mx + (20 if i % 2 else -20)
        ly = my - 4
        parts.append(
            f'<text x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle" fill="{col}" font-size="11.5" font-weight="700">{esc(lab)}</text>'
        )
    for _, name, x, y, col in lefts:
        parts.append(
            f'<g class="ws-nd"><rect x="{x-96}" y="{y-18}" width="192" height="36" rx="10" fill="var(--bg2)" stroke="{col}" stroke-width="1.6"/>'
            f'<text x="{x}" y="{y+5}" text-anchor="middle" class="ws-t">{esc(name)}</text></g>'
        )
    for _, name, x, y, col in rights:
        parts.append(
            f'<g class="ws-nd"><rect x="{x-96}" y="{y-17}" width="192" height="34" rx="10" fill="var(--bg2)" stroke="{col}" stroke-width="1.6"/>'
            f'<text x="{x}" y="{y+5}" text-anchor="middle" class="ws-t">{esc(name)}</text></g>'
        )
    svg = f'<svg class="ws-svg" viewBox="0 0 840 470" role="img" aria-label="21 卷书信写作地到收信地关系示意图">{"".join(parts)}</svg>'
    return (
        '<h2 id="write-send">✉️ 写作地 → 收信地关系示意图</h2>'
        '<figure class="ws-card glass">' + svg +
        '<figcaption>左栏为主要写作中心，右栏为主要收信教会与区域（部分书卷如希伯来书、雅各书为散居信徒/普世教会）。</figcaption></figure>'
    )
