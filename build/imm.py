# -*- coding: utf-8 -*-
"""v5 图标记忆地图：五种可切换看法，短标题完整不截断。类名用 imm，避开本站地理图 .mmap。"""
import html as H
import re

GN = {"major":("保罗 · 四大书信","#f5b942"),"early":("保罗 · 帖撒罗尼迦书信","#4fb3ff"),"prison":("保罗 · 狱中书信","#a78bfa"),
      "pastoral":("保罗 · 教牧书信","#3fd39a"),"heb":("希伯来书","#ff6b8b"),"gen":("大公书信","#2dd4bf")}
PG={"major":"paul-major.html","early":"paul-prison.html","prison":"paul-prison.html","pastoral":"paul-pastoral.html","heb":"general.html","gen":"general.html"}
CHRONO=["jas","gal","1th","2th","1co","2co","rom","eph","col","phm","php","1ti","tit","1pe","2ti","2pe","heb","jud","1jn","2jn","3jn"]

def _esc(s):
    return H.escape(str(s), quote=True)

def _plain(s):
    s = re.sub(r'\{\{(.+?)\}\}', r'\1', s or '')
    return re.sub(r'(\*\*|!!|==|\[\[|\]\]|@@|\+\+)', '', s)

def _clause(s):
    s = _plain(s).strip()
    s = re.sub(r'（[^）]*）', '', s)
    s = re.split(r'[：；。]', s, 1)[0].strip() or _plain(s)
    return s

def tile(href, emo, num, title, col, i, kind='fit', tip=''):
    cls = 'icm-t' + (' icm-fit-t' if kind == 'fit' else '')
    tip = tip or f'{num} {title}'
    return (
        f'<a class="{cls}" href="{_esc(href)}" style="--c:{col};--i:{i}" data-e="{emo}" '
        f'data-tip="{_esc(tip)}" title="{_esc(str(num)+" "+title)}">'
        f'<b>{_esc(num)}</b><small>{_esc(title)}</small></a>'
    )

def kw(href, num, title, col, tip=''):
    return (
        f'<a class="mmap-kw" href="{_esc(href)}" style="--c:{col}" data-tip="{_esc(tip or title)}" title="{_esc(tip or title)}">'
        f'<b>{_esc(num)}</b><span>{_esc(title)}</span></a>'
    )

def tabs(names):
    btns = []
    for i, (key, lab, tip) in enumerate(names):
        on = ' on' if i == 0 else ''
        sel = 'true' if i == 0 else 'false'
        btns.append(
            f'<button type="button" class="imm-tab{on}" role="tab" data-pane="{key}" '
            f'aria-selected="{sel}" title="{_esc(tip)}">{_esc(lab)}</button>'
        )
    return '<div class="imm-tabs" role="tablist" aria-label="记忆地图看法">' + ''.join(btns) + '</div>'

def panes(views):
    out = []
    for i, (key, html) in enumerate(views):
        hid = '' if i == 0 else ' hidden'
        out.append(f'<div class="imm-pane" data-pane="{key}" role="tabpanel"{hid}>{html}</div>')
    return ''.join(out)

def keyhtml(items):
    return '<span class="icm-k">' + ''.join(
        f'<span style="--c:{c}"><i></i>{_esc(k)}</span>' for k, c in items
    ) + '</span>'

def band(name, cap, col, inner):
    return (
        f'<div class="mmap-band" style="--c:{col}">'
        f'<h5>{_esc(name)} <small>{_esc(cap)}</small></h5>{inner}</div>'
    )

def wrap(kind, title, keys, names, views, note=None):
    # 说明文字下沉到页脚「来源与说明」（BASE_NOTES），图上只保留分类色点图例。
    return (
        f'<div class="imm imm-{kind}" data-imm="{kind}">'
        f'<div class="imm-h"><b>{_esc(title)}</b>{keyhtml(keys)}</div>'
        f'{tabs(names)}{panes(views)}</div>'
    )

NOTE = ''

# ---------- helpers for epistles ----------
def span_of(r, ch):
    r = (r or '').replace('–', '-').replace('—', '-')
    m = re.match(r'^(\d+):(\d+)-(\d+):(\d+)$', r)
    if m:
        return int(m.group(1)), int(m.group(3))
    m = re.match(r'^(\d+):(\d+)-(\d+)$', r)
    if m:
        return int(m.group(1)), int(m.group(1))
    m = re.match(r'^(\d+)-(\d+)$', r)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if ch == 1 and b > 1:
            return 1, 1
        return a, b
    m = re.match(r'^(\d+)$', r)
    if m:
        n = int(m.group(1))
        if ch == 1 and n > 1:
            return 1, 1
        return n, n
    return 1, max(1, ch)

def units(e):
    """Default tiles: one per chapter; one-chapter books use outline segments."""
    ch = e['ch']
    ol = e['ol']
    if ch == 1:
        out = []
        for k, (r, t, *_) in enumerate(ol, 1):
            out.append(dict(num=r, title=_clause(t), full=_plain(t), href=f'#{e["id"]}-ol-{k}',
                            tip=f'{e["n"]} {r}　{_plain(t)}', emo=e['ic'], ol=k))
        return out
    cov = []
    for k, (r, t, *_) in enumerate(ol, 1):
        lo, hi = span_of(r, ch)
        cov.append((lo, hi, k, r, t))
    out = []
    for n in range(1, ch + 1):
        hit = next(((lo, hi, k, r, t) for lo, hi, k, r, t in cov if lo <= n <= hi), None)
        if hit:
            lo, hi, k, r, t = hit
            title = _clause(t)
            full = f'第 {n} 章 · {_plain(t)}'
            tip = f'{e["n"]}第 {n} 章（大纲 {r}）　{_plain(t)}'
            href = f'#{e["id"]}-ol-{k}'
        else:
            title, full, tip, href = f'第 {n} 章', f'{e["n"]}第 {n} 章', f'{e["n"]}第 {n} 章', f'#{e["id"]}-what-ol'
        out.append(dict(num=n, title=title, full=full, href=href, tip=tip, emo=e['ic'], ol=None))
    return out

def place_city(p):
    p = _plain(p)
    for c in ('哥林多', '以弗所', '罗马', '马其顿', '安提阿', '耶路撒冷', '尼哥波立', '意大利'):
        if c in p:
            return c
    if '不详' in p or '可能' in p:
        return '地点不详'
    return '其他'

PLACE_COL = {'哥林多': '#f5b942', '以弗所': '#4fb3ff', '罗马': '#a78bfa', '马其顿': '#3fd39a',
             '安提阿': '#ff8fa3', '耶路撒冷': '#e07a5f', '意大利': '#81b29a', '尼哥波立': '#81b29a',
             '地点不详': '#7c8796', '其他': '#7c8796'}

AUTHOR = {
    'rom': '保罗', '1co': '保罗', '2co': '保罗', 'gal': '保罗', 'eph': '保罗', 'php': '保罗',
    'col': '保罗', '1th': '保罗', '2th': '保罗', '1ti': '保罗', '2ti': '保罗', 'tit': '保罗', 'phm': '保罗',
    'heb': '未署名', 'jas': '雅各', '1pe': '彼得', '2pe': '彼得', '1jn': '约翰', '2jn': '约翰', '3jn': '约翰', 'jud': '犹大',
}
AUTH_COL = {'保罗': '#f5b942', '未署名': '#ff6b8b', '雅各': '#3fd39a', '彼得': '#4fb3ff', '约翰': '#a78bfa', '犹大': '#2dd4bf'}

# 圣约脉络（按本站已有大纲 / 圣约说明，不是另造结构）
COV = {
    'rom': [('罪与审判', '全人类在律法下', 1, 3, '#e07a5f'), ('称义与二亚当', '亚伯拉罕之约的成全', 4, 5, '#c9a227'),
            ('圣灵里的生命', '新心与得荣', 6, 8, '#5aa9e6'), ('橄榄树', '应许对以色列的信实', 9, 11, '#d4af37'),
            ('活祭的教会', '恩约子民的生活', 12, 16, '#81b29a')],
    '1co': [('十字架的智慧', '拆毁人的夸口', 1, 4, '#c9a227'), ('圣洁的团契', '殿与纪律', 5, 6, '#e07a5f'),
            ('自由与爱', '不绊倒弟兄', 7, 10, '#5aa9e6'), ('敬拜与身体', '主餐、恩赐、爱', 11, 14, '#81b29a'),
            ('复活的盼望', '初熟的果子', 15, 16, '#d4af37')],
    '2co': [('新约的职事', '瓦器里的宝贝', 1, 7, '#5aa9e6'), ('恩典的捐项', '基督的贫穷使我们富足', 8, 9, '#c9a227'),
            ('软弱中夸口', '权柄为造就', 10, 13, '#e07a5f')],
    'gal': [('福音的来源', '不在乎人', 1, 2, '#c9a227'), ('亚伯拉罕之约', '律法是启蒙师傅', 3, 4, '#5aa9e6'),
            ('圣灵里的自由', '彼此担当', 5, 6, '#81b29a')],
    'eph': [('三一的颂赞', '拣选、救赎、印记', 1, 1, '#c9a227'), ('一棵新人', '外邦人同为后嗣', 2, 3, '#5aa9e6'),
            ('身体的生活', '合一、家规、军装', 4, 6, '#81b29a')],
    'php': [('捆锁中的福音', '活着就是基督', 1, 1, '#c9a227'), ('虚己的基督', '升高的主', 2, 2, '#5aa9e6'),
            ('以基督为至宝', '向着标竿直跑', 3, 3, '#d4af37'), ('在主里喜乐', '知足与交通', 4, 4, '#81b29a')],
    'col': [('基督是元首', '创造与救赎', 1, 1, '#c9a227'), ('在他里面完全', '拒绝另加的规条', 2, 2, '#5aa9e6'),
            ('求上面的事', '新人与家规', 3, 4, '#81b29a')],
    '1th': [('福音怎样临到', '感恩与心肠', 1, 3, '#c9a227'), ('成圣的生活', '相爱与作工', 4, 4, '#81b29a'),
            ('主再来的盼望', '死人复活与主的日子', 4, 5, '#d4af37')],
    '2th': [('公义的审判', '苦难中的坚忍', 1, 1, '#c9a227'), ('主的日子之前', '不要被人摇动', 2, 2, '#e07a5f'),
            ('安静作工', '不要闲懒', 3, 3, '#81b29a')],
    '1ti': [('神的家', '纯正的道', 1, 3, '#c9a227'), ('好执事的操练', '敬虔的奥秘', 4, 4, '#5aa9e6'),
            ('照管各等人', '为真道打美好的仗', 5, 6, '#81b29a')],
    '2ti': [('守住善道', '不以福音为耻', 1, 2, '#c9a227'), ('圣经的充足', '末世的危险', 3, 3, '#5aa9e6'),
            ('交棒与告别', '传道的托付', 4, 4, '#d4af37')],
    'tit': [('设立长老', '纯正的教导', 1, 1, '#c9a227'), ('恩典教导我们', '各身份的善行', 2, 2, '#5aa9e6'),
            ('重生的洗', '在社会中行善', 3, 3, '#81b29a')],
    'phm': [('爱心里的团契', '问安与感恩', 1, 1, '#c9a227')],
    'heb': [('更美的儿子', '比天使、摩西更美', 1, 4, '#c9a227'), ('麦基洗德的祭司', '永远的中保', 5, 7, '#5aa9e6'),
            ('新约的血', '一次永远的献祭', 8, 10, '#e07a5f'), ('信心与锡安', '出到营外就了基督', 11, 13, '#81b29a')],
    'jas': [('听道行道', '试炼中的智慧', 1, 1, '#c9a227'), ('活的信心', '必有行为', 2, 2, '#5aa9e6'),
            ('舌头与智慧', '从上头来', 3, 3, '#4fb3ff'), ('谦卑归向神', '忍耐与祷告', 4, 5, '#81b29a')],
    '1pe': [('蒙拣选的身份', '君尊的祭司', 1, 2, '#c9a227'), ('寄居者的生活', '在家与在世', 2, 3, '#5aa9e6'),
            ('为义受苦', '指望那荣耀', 3, 5, '#d4af37')],
    '2pe': [('在真知识上长进', '先知与使徒的见证', 1, 1, '#c9a227'), ('假师傅的审判', '旧约的鉴戒', 2, 2, '#e07a5f'),
            ('新天新地', '主的日子必要来到', 3, 3, '#d4af37')],
    '1jn': [('在光中相交', '认罪就蒙赦免', 1, 2, '#c9a227'), ('神的儿女', '行义与相爱', 2, 3, '#5aa9e6'),
            ('神就是爱', '确据与胜过世界', 4, 5, '#81b29a')],
    '2jn': [('真理中的爱', '防备迷惑人的', 1, 1, '#5aa9e6')],
    '3jn': [('与真理同工', '接待与分辨', 1, 1, '#5aa9e6')],
    'jud': [('为真道争辩', '不敬虔者的鉴戒', 1, 1, '#e07a5f')],
}

def _col(e):
    return GN[e['g']][1]

def books_href(e, same=False):
    return f'#{e["id"]}' if same else f'{PG[e["g"]]}#{e["id"]}'

def map_books(eps, title='图标记忆地图 · 21 卷书信', same=False, kind='books'):
    names = [
        ('fit', '一屏图块', '按正典顺序，尽量一屏看完'),
        ('time', '写作年代', '按常用近似年代分组'),
        ('group', '作者群组', '保罗各组 · 希伯来书 · 大公书信'),
        ('place', '写作地点', '按本站采用的写作地分组'),
        ('heat', '关键词谱', '每卷一个完整钥字'),
    ]
    keys = [(GN[g][0].split('·')[-1].strip(), GN[g][1]) for g in ('major', 'early', 'prison', 'pastoral', 'heb', 'gen')]
    fit = ''.join(tile(books_href(e, same), e['ic'], i, e['n'], _col(e), i, 'fit',
                       f'{e["n"]}　钥字：{e["kw"]}　{_plain(e["core"])}')
                  for i, e in enumerate(eps, 1))
    # chronology bands from CHRONO when possible
    by = {e['id']: e for e in eps}
    chrono_ids = [i for i in CHRONO if i in by]
    # if eps is a subset, filter
    if set(by) != set(CHRONO):
        chrono_ids = [i for i in CHRONO if i in by] or [e['id'] for e in eps]
    PERIODS = [
        ('早期七卷', '约 45–57 年', '#f5b942', ['jas', 'gal', '1th', '2th', '1co', '2co', 'rom']),
        ('狱中书信', '约 60–62 年', '#a78bfa', ['eph', 'col', 'phm', 'php']),
        ('六十年代交棒', '约 62–68 年', '#3fd39a', ['1ti', 'tit', '1pe', '2ti', '2pe']),
        ('圣殿前后与晚期', '约 64–95 年', '#2dd4bf', ['heb', 'jud', '1jn', '2jn', '3jn']),
    ]
    time_b = []
    used = set()
    for name, cap, c, ids in PERIODS:
        group = [by[i] for i in ids if i in by]
        if not group:
            continue
        used.update(e['id'] for e in group)
        tiles = ''.join(tile(books_href(e, same), e['ic'], e['ab'], e['n'], c, i, 'fit',
                             f'{e["n"]}　{_plain(e["date"])}')
                        for i, e in enumerate(group, 1))
        time_b.append(band(name, cap, c, f'<div class="icm-g icm-fit">{tiles}</div>'))
    rest = [e for e in eps if e['id'] not in used]
    if rest:
        tiles = ''.join(tile(books_href(e, same), e['ic'], e['ab'], e['n'], '#7c8796', i, 'fit')
                        for i, e in enumerate(rest, 1))
        time_b.append(band('其他', '本组其余书卷', '#7c8796', f'<div class="icm-g icm-fit">{tiles}</div>'))
    # author / group
    order_g = ['major', 'early', 'prison', 'pastoral', 'heb', 'gen']
    grp_b = []
    for g in order_g:
        group = [e for e in eps if e['g'] == g]
        if not group:
            continue
        c = GN[g][1]
        tiles = ''.join(tile(books_href(e, same), e['ic'], e['ab'], e['n'], c, i, 'fit',
                             f'{e["n"]}　{AUTHOR.get(e["id"], "")}　钥字：{e["kw"]}')
                        for i, e in enumerate(group, 1))
        grp_b.append(band(GN[g][0], f'{len(group)} 卷', c, f'<div class="icm-g icm-fit">{tiles}</div>'))
    # place
    cities = []
    for e in eps:
        cty = place_city(e['place'])
        if cty not in [x[0] for x in cities]:
            cities.append((cty, PLACE_COL.get(cty, '#7c8796')))
    place_b = []
    for cty, c in cities:
        group = [e for e in eps if place_city(e['place']) == cty]
        tiles = ''.join(tile(books_href(e, same), e['ic'], e['ab'], e['n'], c, i, 'fit',
                             f'{e["n"]}　写于{_plain(e["place"])}')
                        for i, e in enumerate(group, 1))
        place_b.append(band(cty, f'{len(group)} 卷', c, f'<div class="icm-g icm-fit">{tiles}</div>'))
    heat = ''.join(kw(books_href(e, same), e['ab'], e['kw'], _col(e), f'{e["n"]}　钥字：{e["kw"]}　{_plain(e["core"])}')
                   for e in eps)
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('time', f'<div class="mmap-bands mmap-story">{"".join(time_b)}</div>'),
        ('group', f'<div class="mmap-bands">{"".join(grp_b)}</div>'),
        ('place', f'<div class="mmap-bands">{"".join(place_b)}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap(kind, title, keys, names, views, NOTE)

def map_epistle(e):
    u = units(e)
    col = _col(e)
    i = e['id']
    names = [
        ('fit', '一屏图块', '按章（或段落）图块，尽量一屏看完'),
        ('full', '完整标题', '对应大纲的完整标题，可换行'),
        ('parts', '结构分段', '按本卷结构大纲分组'),
        ('story', '圣约脉络', '按本卷圣约与福音逻辑分组'),
        ('heat', '关键词谱', '本卷重点与钥字'),
    ]
    keys = [(e['kw'], col), (GN[e['g']][0], col)]
    fit = ''.join(tile(x['href'], x['emo'], x['num'], x['title'], col, k, 'fit', x['tip'])
                  for k, x in enumerate(u, 1))
    full = ''.join(tile(x['href'], x['emo'], x['num'], x['full'], col, k, 'full', x['tip'])
                   for k, x in enumerate(u, 1))
    # structure from outline
    parts = []
    for k, (r, t, *_) in enumerate(e['ol'], 1):
        lo, hi = span_of(r, e['ch'])
        if e['ch'] == 1:
            xs = [u[k - 1]] if k <= len(u) else []
        else:
            xs = [x for x in u if isinstance(x['num'], int) and lo <= x['num'] <= hi]
        tiles = ''.join(tile(x['href'], x['emo'], x['num'], x['title'], col, j, 'fit', x['tip'])
                        for j, x in enumerate(xs, 1))
        parts.append(band(r, _plain(t), col, f'<div class="icm-g icm-fit">{tiles}</div>'))
    # covenant
    story = []
    for name, cap, lo, hi, c in COV.get(i, []):
        if e['ch'] == 1:
            xs = u
        else:
            xs = [x for x in u if isinstance(x['num'], int) and lo <= x['num'] <= hi] or u
        tiles = ''.join(tile(x['href'], x['emo'], x['num'], x['title'], c, j, 'fit', x['tip'])
                        for j, x in enumerate(xs, 1))
        story.append(band(name, cap, c, f'<div class="icm-g icm-fit">{tiles}</div>'))
    if not story:
        story = parts
    # keywords from key + kw + mn
    kws = [kw(f'#{i}-key', '钥', e['kw'], col, f'钥字：{e["kw"]}')]
    for n, k in enumerate(e['key'], 1):
        lab = _clause(k)
        kws.append(kw(f'#{i}-key', n, lab, col, _plain(k)))
    kws.append(kw(f'#{i}-mn', '钩', _clause(e['mn']) or '记忆钩', col, _plain(e['mn'])))
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{"".join(parts)}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{"".join(story)}</div>'),
        ('heat', f'<div class="mmap-kws">{"".join(kws)}</div>'),
    ]
    return wrap('ep-' + i, f'图标记忆地图 · {e["n"]} {e["ch"]} 章', keys, names, views, NOTE)

def map_group(eps, title):
    return map_books(eps, f'图标记忆地图 · {title}', same=True, kind='group')

def map_bible():
    eras = [
        ('🌳', '创造', '创1–2', '神与人立约的起点', '#81b29a', '#w1b'),
        ('🍎', '堕落', '创3', '第一亚当失败与女人后裔的应许', '#e07a5f', '#w1b'),
        ('🌈', '挪亚', '创6–9', '保存世界的约', '#4fb3ff', '#w1b'),
        ('⭐', '亚伯拉罕', '创12–22', '因信称义；割礼为印证', '#c9a227', '#w1b'),
        ('⛰️', '摩西 / 西奈', '出19–24', '律法、会幕、献祭是影儿', '#e07a5f', '#w1b'),
        ('👑', '大卫', '撒下7', '永远的王位', '#d4af37', '#w1b'),
        ('⛓️', '被掳与先知', '耶31；结36', '新约：律法写在心上', '#a78bfa', '#w1b'),
        ('✝️', '基督', '福音书', '应许的是与阿们', '#5aa9e6', '#w1b'),
        ('🔥', '五旬节与教会', '徒2', '书信写作的时代', '#f5b942', '#w1c'),
        ('🌅', '再来与新创造', '启21–22', '身体复活与新天新地', '#3fd39a', '#w1c'),
    ]
    covs = [
        ('创3:15', '始约应许', '女人的后裔', '#e07a5f', '#w3a'),
        ('创9', '挪亚之约', '保存世界直到审判', '#4fb3ff', '#w3a'),
        ('创15；17', '亚伯拉罕之约', '因信称义与后裔', '#c9a227', '#w3a'),
        ('出19–24', '摩西之约', '律法是影儿', '#e07a5f', '#w3a'),
        ('撒下7', '大卫之约', '永远的王', '#d4af37', '#w3a'),
        ('耶31', '新约', '心版、赦罪、认识神', '#5aa9e6', '#w3a'),
    ]
    names = [
        ('fit', '一屏图块', '救赎历史十个阶段，尽量一屏看完'),
        ('full', '完整标题', '各阶段的完整说明'),
        ('parts', '正典结构', '旧约 · 福音 · 使徒行传 · 书信 · 启示录'),
        ('story', '圣约脉络', '一个恩典之约的多次施行'),
        ('heat', '关键词谱', '书信读旧约的关键'),
    ]
    keys = [('应许', '#c9a227'), ('影儿', '#e07a5f'), ('成全', '#5aa9e6'), ('盼望', '#3fd39a')]
    fit = ''.join(tile(h, ic, i, t, c, i, 'fit', f'{t}（{r}）　{tip}')
                  for i, (ic, t, r, tip, c, h) in enumerate(eras, 1))
    full = ''.join(tile(h, ic, i, f'{t}：{tip}', c, i, 'full', f'{t}（{r}）　{tip}')
                   for i, (ic, t, r, tip, c, h) in enumerate(eras, 1))
    parts = (
        band('旧约 39 卷', '应许 · 影儿 · 预言', '#c9a227',
             '<div class="icm-g icm-fit">' + ''.join(tile('#w1a', ic, i, t, '#c9a227', i, 'fit')
                                                     for i, (ic, t, r, tip, c, h) in enumerate(eras[:7], 1)) + '</div>')
        + band('四福音与使徒行传', '应验的事件与故事框架', '#5aa9e6',
               '<div class="icm-g icm-fit">' + tile('#w1a', '✝️', '福音', '四福音', '#5aa9e6', 1, 'fit')
               + tile('#w1a', '🔥', '行传', '使徒行传', '#f5b942', 2, 'fit') + '</div>')
        + band('书信 21 卷', '事件的意义与生活', '#81b29a',
               '<div class="icm-g icm-fit">' + tile('index.html#i1', '📨', '21', '新约书信', '#81b29a', 1, 'fit') + '</div>')
        + band('启示录', '终局与新创造', '#3fd39a',
               '<div class="icm-g icm-fit">' + tile('#w1b', '🌅', '终局', '再来与新创造', '#3fd39a', 1, 'fit') + '</div>')
    )
    story = ''.join(band(t, cap, c, f'<div class="icm-g icm-fit">{tile(h, "📜", r, t, c, i, "fit", cap)}</div>')
                    for i, (r, t, cap, c, h) in enumerate(covs, 1))
    heat = ''.join(kw(h, r, t, c, cap) for r, t, cap, c, h in covs)
    heat += kw('#w4b', 'HC', '海德堡三段', '#c9a227', '困苦 · 拯救 · 感恩，像罗马书的骨架')
    heat += kw('#w4c', 'Dort', '多特五要点', '#5aa9e6', '书信中的拣选、救赎、恩典、保守')
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{parts}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{story}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('bible', '图标记忆地图 · 救赎历史与圣约', keys, names, views, NOTE)

def map_history():
    from p_hist import TL, STORY, REG, KW
    names = [
        ('fit', '一屏图块', '时间线要点，尽量一屏看完'),
        ('full', '完整标题', '各事件的完整说明'),
        ('parts', '三类事件', '保罗 · 其他书信 · 世界与教会大事'),
        ('story', '故事线', '从五旬节到以弗所的约翰'),
        ('heat', '关键词谱', '希腊罗马世界的十个词'),
    ]
    keys = [('保罗', '#4fb3ff'), ('其他书信', '#3fd39a'), ('世界与教会', '#e07a5f')]
    CMAP = {'p': '#4fb3ff', 'g': '#3fd39a', 'w': '#e07a5f'}
    items = []
    for n, (y, c, t, d) in enumerate(sorted(TL, key=lambda x: x[0]), 1):
        lab = _plain(t)
        lab = re.sub(r'^📨\s*', '', lab)
        short = _clause(lab)
        items.append(dict(y=y, c=c, col=CMAP[c], title=short, full=lab, tip=f'主后 {y}　{lab}' + (f'（{d}）' if d else ''),
                          href='#h1', emo='📨' if '📨' in t else ('⛵' if c == 'p' else '🏛️')))
    fit = ''.join(tile(x['href'], x['emo'], x['y'], x['title'], x['col'], i, 'fit', x['tip'])
                  for i, x in enumerate(items, 1))
    full = ''.join(tile(x['href'], x['emo'], x['y'], x['full'], x['col'], i, 'full', x['tip'])
                   for i, x in enumerate(items, 1))
    parts = []
    for key, name, cap in (('p', '保罗', '归信、旅行与书信'), ('g', '其他书信', '雅各、彼得、约翰、希伯来、犹大'),
                           ('w', '世界与教会大事', '逼迫、会议、圣殿被毁')):
        xs = [x for x in items if x['c'] == key]
        tiles = ''.join(tile(x['href'], x['emo'], x['y'], x['title'], x['col'], i, 'fit', x['tip'])
                        for i, x in enumerate(xs, 1))
        parts.append(band(name, cap, CMAP[key], f'<div class="icm-g icm-fit">{tiles}</div>'))
    story = []
    for i, (ic, t, r, d, ep) in enumerate(STORY, 1):
        story.append(band(t, f'{r}　📨 {ep}', '#5aa9e6',
                          f'<div class="icm-g icm-fit">{tile("#h2", ic, i, t, "#5aa9e6", i, "fit", d)}</div>'))
    heat = ''.join(kw('#h5a', i, c, '#c9a227', d) for i, (a, c, d) in enumerate(KW, 1))
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{"".join(parts)}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{"".join(story)}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('hist', '图标记忆地图 · 时间与故事', keys, names, views, NOTE)

def map_maps():
    M = [
        ('🏛️', '行省总图', '罗马帝国行省（约主后 60 年）', '#c9a227', '#map-empire-t', 'emp'),
        ('📋', '行省对照', '行省与书信对照表', '#c9a227', '#m-emp-tbl', 'emp'),
        ('⛵', '第一次旅行', '徒13–14，约 46–48', '#4fb3ff', '#map-j1-t', 'j'),
        ('🌊', '第二次旅行', '徒15:36–18:22，约 49–52', '#4fb3ff', '#map-j2-t', 'j'),
        ('🏛️', '第三次旅行', '徒18:23–21:17，约 52–57', '#4fb3ff', '#map-j3-t', 'j'),
        ('⛓️', '押解罗马', '徒27–28，约 59–60', '#a78bfa', '#map-j4-t', 'j'),
        ('🔒', '锁链航程', '从被捕到罗马', '#a78bfa', '#map-prison-t', 'j'),
        ('🪨', '小亚五省', '彼得前书的收信地', '#3fd39a', '#map-peter-t', 'rec'),
        ('💡', '亚细亚七教会', '约翰书信的邻里', '#3fd39a', '#map-seven-t', 'rec'),
        ('🌍', '耶路撒冷到地极', '徒 1:8 的地理', '#e07a5f', '#map-dia-t', 'rec'),
        ('✉️', '21 卷路线', '写作地 → 收信地', '#f5b942', '#map-letters-t', 'rec'),
    ]
    names = [
        ('fit', '一屏图块', '本馆全部地图，尽量一屏看完'),
        ('full', '完整标题', '每张图的完整说明'),
        ('parts', '三类结构', '行省 · 行程航海 · 收信地'),
        ('story', '行程脉络', '四次旅行到锁链进罗马'),
        ('heat', '关键词谱', '读地图时要抓住的口诀'),
    ]
    keys = [('行省', '#c9a227'), ('行程', '#4fb3ff'), ('收信地', '#3fd39a')]
    fit = ''.join(tile(h, ic, i, t, c, i, 'fit', cap) for i, (ic, t, cap, c, h, g) in enumerate(M, 1))
    full = ''.join(tile(h, ic, i, f'{t}：{cap}', c, i, 'full', cap) for i, (ic, t, cap, c, h, g) in enumerate(M, 1))
    parts = []
    for g, name, cap, col in (('emp', '行省', '书信的地址系统', '#c9a227'),
                              ('j', '行程与航海', '保罗怎样走路', '#4fb3ff'),
                              ('rec', '收信地', '分散的群羊', '#3fd39a')):
        xs = [(ic, t, d, c, h) for ic, t, d, c, h, gg in M if gg == g]
        tiles = ''.join(tile(h, ic, i, t, col, i, 'fit', d) for i, (ic, t, d, c, h) in enumerate(xs, 1))
        parts.append(band(name, cap, col, f'<div class="icm-g icm-fit">{tiles}</div>'))
    story_ids = [x for x in M if x[5] == 'j']
    story = ''.join(band(t, cap, c, f'<div class="icm-g icm-fit">{tile(h, ic, i, t, c, i, "fit", cap)}</div>')
                    for i, (ic, t, cap, c, h, g) in enumerate(story_ids, 1))
    heat = ''.join([
        kw('#m-emp', '1', '行省是地址', '#c9a227', '先认行省，再找收信人'),
        kw('#m-j', '2', '旅行是故事', '#4fb3ff', '四次行程把书信放回使徒行传'),
        kw('#map-prison-t', '3', '锁链进罗马', '#a78bfa', '狱中书信的地理'),
        kw('#map-peter-t', '4', '五省是寄居', '#3fd39a', '彼得前书的收信地'),
        kw('#map-seven-t', '5', '七灯在亚细亚', '#3fd39a', '约翰书信的邻里'),
    ])
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{"".join(parts)}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{story}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('maps', '图标记忆地图 · 地图馆', keys, names, views, NOTE)

def map_doctrine():
    T = [
        ('d1', '🔺', '三一与基督', '三一神与基督的位格', '#c9a227', 'guilt'),
        ('d2', '📖', '圣经充足', '圣经的默示与充足', '#4fb3ff', 'guilt'),
        ('d3', '🌑', '罪与败坏', '罪与人的败坏', '#e07a5f', 'guilt'),
        ('d4', '⚖️', '因信称义', '因信称义', '#5aa9e6', 'grace'),
        ('d5', '🌱', '成圣与善行', '成圣与善行', '#81b29a', 'thanks'),
        ('d6', '🌷', '拣选与保守', '拣选与保守', '#a78bfa', 'grace'),
        ('d7', '💧', '恩约与圣礼', '恩典之约与圣礼', '#4fb3ff', 'grace'),
        ('d8', '⛪', '教会与纪律', '教会、职分与纪律', '#3fd39a', 'thanks'),
        ('d9', '🏛️', '国家与家庭', '国家、社会与家庭', '#f5b942', 'thanks'),
        ('d10', '🌅', '末世与盼望', '末世与盼望', '#d4af37', 'thanks'),
        ('d11', '🔥', '圣灵与恩赐', '圣灵与恩赐（重生·果子·恩赐）', '#ff7ab6', 'grace'),
    ]
    names = [
        ('fit', '一屏图块', '十一大教义主题，尽量一屏看完'),
        ('full', '完整标题', '完整主题名'),
        ('parts', '海德堡三段', '困苦 · 拯救 · 感恩'),
        ('story', '圣约脉络', '从启示到盼望'),
        ('heat', '关键词谱', '每题一个完整关键词'),
    ]
    keys = [('困苦', '#e07a5f'), ('拯救', '#5aa9e6'), ('感恩', '#81b29a')]
    fit = ''.join(tile('#' + i, ic, n, t, c, n, 'fit', full)
                  for n, (i, ic, t, full, c, g) in enumerate(T, 1))
    full = ''.join(tile('#' + i, ic, n, full, c, n, 'full', full)
                   for n, (i, ic, t, full, c, g) in enumerate(T, 1))
    parts = []
    for g, name, cap, col in (('guilt', '困苦', '人当知道自己的罪与愁苦', '#e07a5f'),
                              ('grace', '拯救', '怎样从罪里得释放', '#5aa9e6'),
                              ('thanks', '感恩', '怎样为这恩典感谢神', '#81b29a')):
        xs = [x for x in T if x[5] == g]
        tiles = ''.join(tile('#' + i, ic, n, t, col, n, 'fit', full)
                        for n, (i, ic, t, full, c, gg) in enumerate(xs, 1))
        parts.append(band(name, cap, col, f'<div class="icm-g icm-fit">{tiles}</div>'))
    story = ''.join(band(full, t, c, f'<div class="icm-g icm-fit">{tile("#"+i, ic, n, t, c, n, "fit", full)}</div>')
                    for n, (i, ic, t, full, c, g) in enumerate(T, 1))
    heat = ''.join(kw('#' + i, n, t, c, full) for n, (i, ic, t, full, c, g) in enumerate(T, 1))
    heat += kw('#dw', '比', '欧陆与威斯敏斯特', '#c9a227', '三项联合信条与威斯敏斯特标准的侧重比较')
    heat += kw('#glossary', '词', '全站术语表', '#2ee6c7', '希腊文关键词与改革宗核心术语表')
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{"".join(parts)}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{story}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('doc', '图标记忆地图 · 十一大教义主题', keys, names, views, NOTE)

def map_creeds():
    AP = [
        (1, '全能的父', '我信上帝，全能的父，创造天地的主'),
        (2, '独生子', '我信我主耶稣基督，上帝的独生子'),
        (3, '圣灵感孕', '因着圣灵感孕，从童贞女马利亚所生'),
        (4, '童贞女所生', '从童贞女马利亚所生'),
        (5, '彼拉多手下', '在本丢·彼拉多手下受难'),
        (6, '钉十字架', '被钉于十字架，受死，埋葬'),
        (7, '降在阴间', '降在阴间；第三天从死人中复活'),
        (8, '第三天复活', '第三天从死人中复活'),
        (9, '升天', '升天，坐在全能父上帝的右边'),
        (10, '再来审判', '将来必从那里降临，审判活人死人'),
        (11, '圣灵', '我信圣灵'),
        (12, '教会与永生', '圣而公之教会、圣徒相通、罪得赦免、身体复活、永生'),
    ]
    # 12 is a cluster of last articles as on many teaching charts; also offer last items in heat.
    # Better use classic 12:
    AP = [
        (1, '全能的父', '我信上帝，全能的父，创造天地的主'),
        (2, '主耶稣基督', '我信我主耶稣基督，上帝的独生子'),
        (3, '圣灵感孕而生', '因着圣灵感孕，从童贞女马利亚所生'),
        (4, '受难被钉', '在本丢·彼拉多手下受难，被钉于十字架，受死，埋葬'),
        (5, '降间与复活', '降在阴间；第三天从死人中复活'),
        (6, '升天坐右边', '升天，坐在全能父上帝的右边'),
        (7, '再来审判', '将来必从那里降临，审判活人死人'),
        (8, '我信圣灵', '我信圣灵'),
        (9, '圣而公之教会', '我信圣而公之教会'),
        (10, '圣徒相通', '我信圣徒相通'),
        (11, '罪得赦免', '我信罪得赦免'),
        (12, '复活与永生', '我信身体复活，我信永生'),
    ]
    NI = [
        (1, '独一上帝', '我信独一上帝，全能的父，创造天地的主'),
        (2, '独一主基督', '我信独一主耶稣基督，上帝的独生子'),
        (3, '从父而生', '在万世以前为父所生'),
        (4, '与父同质', '出于真神而为真神，受生而非被造，与父一体'),
        (5, '为我们降世', '为要拯救我们世人，从天降临'),
        (6, '道成肉身', '因着圣灵，从童贞女马利亚取着肉身，成为世人'),
        (7, '受难埋葬', '在本丢彼拉多手下，为我们钉在十字架上，受死，埋葬'),
        (8, '复活升天', '照圣经第三天复活，升天，坐在父的右边'),
        (9, '再来审判', '将来必从那里降临，审判活人死人'),
        (10, '圣灵是主', '我信圣灵，赐生命的主，从父而出，与父子同受敬拜'),
        (11, '独一教会', '我信独一、神圣、大公、使徒的教会'),
        (12, '一洗赦罪', '我认使罪得赦的独一洗礼'),
        (13, '复活永生', '我盼望死人复活，并来世的生命'),
    ]
    AT = [
        ('A', '公教信仰', '凡欲得救者必须持守公教信仰', '#81b29a'),
        ('B', '一体三位', '我们敬拜一体三位、三位一体的上帝', '#81b29a'),
        ('C', '位格不紊', '不混淆各位格，也不分割其本质', '#81b29a'),
        ('D', '本质不分', '父、子、圣灵同永恒、同尊严', '#81b29a'),
        ('E', '道成肉身', '主耶稣基督为上帝，又为凡人', '#5aa9e6'),
        ('F', '神人二性', '完全的上帝，又是完全的人', '#5aa9e6'),
        ('G', '一位二性', '二性合于一个位格，不混、不变、不分、不离', '#5aa9e6'),
        ('H', '受苦复活', '为我们受难、降在阴间、复活、升天', '#5aa9e6'),
        ('I', '再来审判', '将来必从那里降临，审判活人死人', '#d4af37'),
    ]
    names = [
        ('fit', '一屏图块', '三份信经条款图块，尽量一屏看完'),
        ('full', '完整标题', '完整条目标题，可换行'),
        ('parts', '三经结构', '使徒 · 尼西亚 · 亚他那修'),
        ('story', '信仰脉络', '使徒信经从创造到永生的顺序'),
        ('heat', '关键词谱', '每条一个完整关键词'),
    ]
    keys = [('使徒 12 条', '#5aa9e6'), ('尼西亚 13 节', '#c9a227'), ('亚他那修', '#81b29a')]
    ap_fit = ''.join(tile('#c-apostles', '🕊️', n, t, '#5aa9e6', n, 'fit', f) for n, t, f in AP)
    ni_fit = ''.join(tile('#c-nicene', '🔥', n, t, '#c9a227', n, 'fit', f) for n, t, f in NI)
    at_fit = ''.join(tile('#c-athanasian', '🛡️', n, t, c, i, 'fit', t) for i, (n, t, f, c) in enumerate(AT, 1))
    ap_full = ''.join(tile('#c-apostles', '🕊️', n, f, '#5aa9e6', n, 'full', f) for n, t, f in AP)
    ni_full = ''.join(tile('#c-nicene', '🔥', n, f, '#c9a227', n, 'full', f) for n, t, f in NI)
    at_full = ''.join(tile('#c-athanasian', '🛡️', n, f, c, i, 'full', f) for i, (n, t, f, c) in enumerate(AT, 1))
    fit = (
        '<div class="cr-pick" role="group" aria-label="选择信经视图">'
        '<button type="button" class="cr-btn on" data-cr="ap">🕊️ 使徒 (12)</button>'
        '<button type="button" class="cr-btn" data-cr="ni">🔥 尼西亚 (13)</button>'
        '<button type="button" class="cr-btn" data-cr="at">🛡️ 亚他那修 (9)</button>'
        '<button type="button" class="cr-btn" data-cr="all">📋 全部 (34)</button>'
        '</div>'
        f'<div class="cr-blk" data-cr="ap"><h5 class="icm-s">🕊️ 使徒信经（12 条）</h5><div class="icm-g icm-fit">{ap_fit}</div></div>'
        f'<div class="cr-blk" data-cr="ni" hidden><h5 class="icm-s">🔥 尼西亚信经（13 节）</h5><div class="icm-g icm-fit">{ni_fit}</div></div>'
        f'<div class="cr-blk" data-cr="at" hidden><h5 class="icm-s">🛡️ 亚他那修信经（9 段）</h5><div class="icm-g icm-fit">{at_fit}</div></div>'
    )
    full = (f'<h5 class="icm-s">🕊️ 使徒信经</h5><div class="icm-g icm-full">{ap_full}</div>'
            f'<h5 class="icm-s">🔥 尼西亚信经</h5><div class="icm-g icm-full">{ni_full}</div>'
            f'<h5 class="icm-s">🛡️ 亚他那修信经</h5><div class="icm-g icm-full">{at_full}</div>')
    parts = ('<div class="mmap-bands">'
             + band('使徒信经', '洗礼的信经 · 12 条', '#5aa9e6', '<div class="icm-g icm-fit">'+ap_fit+'</div>')
             + band('尼西亚信经', '会议的信经 · 13 节', '#c9a227', '<div class="icm-g icm-fit">'+ni_fit+'</div>')
             + band('亚他那修信经', '教导的信经 · 三位一体与基督二性', '#81b29a', '<div class="icm-g icm-fit">'+at_fit+'</div>')
             + '</div>')
    story = '<div class="mmap-bands mmap-story">' + band('从创造到永生', '使徒信经本身的叙事顺序', '#5aa9e6', '<div class="icm-g icm-fit">'+ap_fit+'</div>') + '</div>'
    heat = ''.join(kw('#c-apostles', n, t, '#5aa9e6', f) for n, t, f in AP)
    heat += ''.join(kw('#c-nicene', n, t, '#c9a227', f) for n, t, f in NI)
    views = [
        ('fit', fit),
        ('full', full),
        ('parts', parts),
        ('story', story),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('creeds', '图标记忆地图 · 三大信经条款', keys, names, views, NOTE)

def map_memory(eps):
    pal = [
        ('🚪', '大门', '罗马书', '一座法庭：被告被宣告为义', '#f5b942'),
        ('🛋️', '客厅', '林前林后', '家人与瓦器', '#f5b942'),
        ('🕊️', '阳台', '加拉太书', '鸽子挣脱锁链', '#f5b942'),
        ('🛏️', '卧室', '帖前帖后', '闹钟：主再来', '#4fb3ff'),
        ('💍', '餐厅', '以弗所书', '婚礼餐桌', '#a78bfa'),
        ('😊', '厨房', '腓立比书', '坐牢还在唱歌', '#a78bfa'),
        ('👑', '书房', '歌罗西书', '书架顶端的王冠', '#a78bfa'),
        ('🤝', '门廊', '腓利门书', '主人拥抱逃奴', '#a78bfa'),
        ('🏠', '院子', '教牧书信', '神的家', '#3fd39a'),
        ('⛪', '圣殿模型', '希伯来书', '每一样都写着更美', '#ff6b8b'),
        ('🌱', '花园', '雅各书', '听道行道', '#2dd4bf'),
        ('🪨', '岩石路', '彼得书信', '活石与新天新地', '#2dd4bf'),
        ('💡', '灯塔', '约翰书信', '光、爱、真理', '#2dd4bf'),
        ('🛡️', '城门', '犹大书', '为真道争辩', '#2dd4bf'),
    ]
    names = [
        ('fit', '一屏图块', '21 卷钥字，尽量一屏看完'),
        ('full', '完整标题', '记忆钩全文，可换行'),
        ('parts', '正典口诀', '7-7-7 的三句口诀'),
        ('story', '写作年代', '常用近似顺序'),
        ('heat', '记忆宫殿', '用家里的房间记住书卷'),
    ]
    keys = [(GN[g][0].split('·')[-1].strip(), GN[g][1]) for g in ('major', 'early', 'prison', 'pastoral', 'heb', 'gen')]
    fit = ''.join(tile(f'{PG[e["g"]]}#{e["id"]}', e['ic'], e['ab'], e['kw'], _col(e), i, 'fit',
                       f'{e["n"]}　钥字：{e["kw"]}　{_plain(e["mn"])}')
                  for i, e in enumerate(eps, 1))
    full = ''.join(tile(f'{PG[e["g"]]}#{e["id"]}', e['ic'], e['ab'], _plain(e['mn']), _col(e), i, 'full',
                        f'{e["n"]}　{_plain(e["mn"])}')
                   for i, e in enumerate(eps, 1))
    # 7-7-7 canon
    chunks = [eps[0:7], eps[7:14], eps[14:21]]
    caps = ['罗林林加弗腓西', '帖帖提提多门希', '雅彼彼约约约犹']
    parts = []
    for k, (group, cap) in enumerate(zip(chunks, caps), 1):
        tiles = ''.join(tile(f'{PG[e["g"]]}#{e["id"]}', e['ic'], e['ab'], e['n'], _col(e), i, 'fit')
                        for i, e in enumerate(group, 1))
        parts.append(band(f'第 {k} 句', cap, '#c9a227', f'<div class="icm-g icm-fit">{tiles}</div>'))
    by = {e['id']: e for e in eps}
    PERIODS = [
        ('早期七卷', '雅加帖帖林林罗', '#f5b942', ['jas', 'gal', '1th', '2th', '1co', '2co', 'rom']),
        ('狱中', '弗西门腓', '#a78bfa', ['eph', 'col', 'phm', 'php']),
        ('六十年代', '提多彼提彼', '#3fd39a', ['1ti', 'tit', '1pe', '2ti', '2pe']),
        ('晚期', '来犹约约约', '#2dd4bf', ['heb', 'jud', '1jn', '2jn', '3jn']),
    ]
    story = []
    for name, cap, c, ids in PERIODS:
        tiles = ''.join(tile(f'{PG[by[i]["g"]]}#{i}', by[i]['ic'], by[i]['ab'], by[i]['n'], c, j, 'fit')
                        for j, i in enumerate(ids, 1) if i in by)
        story.append(band(name, cap, c, f'<div class="icm-g icm-fit">{tiles}</div>'))
    heat = ''.join(kw('#m6', i, f'{room} · {book}', c, tip)
                   for i, (ic, room, book, tip, c) in enumerate(pal, 1))
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{"".join(parts)}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{"".join(story)}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('mem', '图标记忆地图 · 21 卷记忆', keys, names, views, NOTE)

def map_sources():
    S = [
        ('📘', '信经信条', 'CCI 逐字引用来源', '#c9a227', '#s1-0'),
        ('🎙️', 'CCI 讲道', '延伸阅读', '#4fb3ff', '#s1-1'),
        ('📖', '经文与地图', 'RCUV、和合本、Natural Earth', '#81b29a', '#s1-2'),
        ('🏫', '改革宗参考', '未直接引用原文，仅供延伸', '#a78bfa', '#s1-3'),
        ('📙', '威斯敏斯特', '比较用中译', '#f5b942', '#s1-4'),
    ]
    names = [
        ('fit', '一屏图块', '五类来源，一屏看完'),
        ('full', '完整标题', '各类的完整说明'),
        ('parts', '引用层级', '逐字引用与延伸阅读'),
        ('story', '数据脉络', '信条 · 经文 · 地图'),
        ('heat', '版本谱', '本站各版本'),
    ]
    keys = [('逐字引用', '#c9a227'), ('经文地图', '#81b29a'), ('延伸', '#a78bfa')]
    fit = ''.join(tile(h, ic, i, t, c, i, 'fit', cap) for i, (ic, t, cap, c, h) in enumerate(S, 1))
    full = ''.join(tile(h, ic, i, f'{t}：{cap}', c, i, 'full', cap) for i, (ic, t, cap, c, h) in enumerate(S, 1))
    parts = band('逐字引用', '信经与三项联合信条', '#c9a227',
                 '<div class="icm-g icm-fit">' + ''.join(tile(h, ic, i, t, c, i, 'fit') for i, (ic, t, cap, c, h) in enumerate(S[:1], 1)) + '</div>')
    parts += band('经文与地图数据', '修订版弹出层与底图', '#81b29a',
                  '<div class="icm-g icm-fit">' + tile('#s1-2', '📖', '2', '经文与地图', '#81b29a', 1, 'fit') + '</div>')
    parts += band('延伸与比较', '讲道、教会网站、威斯敏斯特', '#a78bfa',
                  '<div class="icm-g icm-fit">' + ''.join(tile(h, ic, i, t, c, i, 'fit') for i, (ic, t, cap, c, h) in enumerate(S[1:2]+S[3:], 1)) + '</div>')
    story = ''.join(band(t, cap, c, f'<div class="icm-g icm-fit">{tile(h, ic, i, t, c, i, "fit", cap)}</div>')
                    for i, (ic, t, cap, c, h) in enumerate(S, 1))
    vers = [
        ('v1', '2026-10-23', '首次发布', '#7c8796'),
        ('v2', '2026-11-14', '地图馆与多源底图', '#4fb3ff'),
        ('v3', '2026-11-14', '三级可拖宽目录', '#81b29a'),
        ('v4', '2026-11-29', '来源下沉与修订版弹出', '#a78bfa'),
        ('v5', '2026-11-29', '图标记忆地图', '#c9a227'),
    ]
    heat = ''.join(kw('#s4', n, f'{v} {d}', c, cap) for n, (v, d, cap, c) in enumerate(vers, 1))
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{parts}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{story}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('src', '图标记忆地图 · 来源与版本', keys, names, views, NOTE)


def map_topics():
    ITEMS = [
        ('#tp1-tbl', '⚖️', 1, '犹太割礼派', '加拉太/罗马：信主加割礼废掉恩典', '#ff5a7a', 'heresy'),
        ('#tp1-tbl', '🔮', 2, '诺斯底雏形', '歌罗西/约翰：否认道成肉身与苦修', '#ff5a7a', 'heresy'),
        ('#tp1-tbl', '🔥', 3, '反律纵欲派', '罗6/彼后/犹：曲解恩典放纵情欲', '#ff5a7a', 'heresy'),
        ('#tp1-tbl', '⏳', 4, '末世与复活', '帖后/林前15：主日恐慌与否认复活', '#ff5a7a', 'heresy'),
        ('#tp1-cf',  '📘', 5, '信条护教', '比利时7/29：唯独圣经检验教导', '#ff5a7a', 'heresy'),
        ('#tp2-off', '📖', 6, '牧师教导', '祈祷传道、按正意分解真道', '#3ee0a0', 'gov'),
        ('#tp2-off', '🏛️', 7, '长老监督', '合议治理、品格无可指责', '#3ee0a0', 'gov'),
        ('#tp2-off', '🤝', 8, '执事慈惠', '固守真道、照管怜悯帮扶', '#3ee0a0', 'gov'),
        ('#tp2-disc','🔑', 9, '惩戒挽回', '私劝→报议会→暂停圣餐→悔改接纳', '#3ee0a0', 'gov'),
        ('#tp2-cf',  '📗', 10, '天国钥匙', '海德堡83-85与比利时30-31', '#3ee0a0', 'gov'),
        ('#tp3-pr',  '💡', 11, '弗1认识神', '求赐智慧启示的灵真知道神', '#ffc44d', 'pray'),
        ('#tp3-pr',  '❤️', 12, '弗3测透爱', '求明白基督长阔高深的爱', '#ffc44d', 'pray'),
        ('#tp3-pr',  '🌱', 13, '腓1爱与知', '爱心在知识见识上多而又多', '#ffc44d', 'pray'),
        ('#tp3-pr',  '👑', 14, '西1明旨意', '满心知道神旨意结善果', '#ffc44d', 'pray'),
        ('#tp3-dox', '✨', 15, '罗11颂赞', '万有本于祂、倚靠祂、归于祂', '#a78bfa', 'pray'),
        ('#tp3-dox', '🛡️', 16, '犹24保守', '能保守你们不失脚的独一救主神', '#a78bfa', 'pray'),
    ]
    names = [
        ('fit', '一屏图块', '三大专题 16 节点一屏总览'),
        ('full', '完整标题', '各节点完整要点'),
        ('parts', '三大专题', '护教辨识 · 教会治理 · 祷告颂赞'),
        ('story', '牧养脉络', '护卫真道 → 建造教会 → 归荣耀与神'),
        ('heat', '关键词谱', '16 个核心词快速定位'),
    ]
    keys = [('异端辨识', '#ff5a7a'), ('治理与纪律', '#3ee0a0'), ('祷告', '#ffc44d'), ('颂赞', '#a78bfa')]
    fit = ''.join(tile(h, ic, n, lab, c, n, 'fit', tip) for h, ic, n, lab, tip, c, g in ITEMS)
    full = ''.join(tile(h, ic, n, tip, c, n, 'full', tip) for h, ic, n, lab, tip, c, g in ITEMS)
    parts = []
    for gk, gn, cap, col in (
        ('heresy', '专题一 · 假教师与异端辨识', '四大典型错谬与使徒福音回应', '#ff5a7a'),
        ('gov',    '专题二 · 教会治理与纪律',   '圣职分工与四步挽回流程', '#3ee0a0'),
        ('pray',   '专题三 · 祷告与颂赞集锦',   '狱中代祷范式与三一颂赞', '#ffc44d'),
    ):
        xs = [x for x in ITEMS if x[6] == gk]
        ts = ''.join(tile(h, ic, n, lab, c, n, 'fit', tip) for h, ic, n, lab, tip, c, g in xs)
        parts.append(band(gn, cap, col, f'<div class="icm-g icm-fit">{ts}</div>'))
    story = ''.join(
        band(gn, cap, col, '<div class="icm-g icm-fit">' + ''.join(tile(h, ic, n, lab, c, n, 'fit', tip) for h, ic, n, lab, tip, c, g in ITEMS if g == gk) + '</div>')
        for gk, gn, cap, col in (
            ('heresy', '一、护卫纯正福音', '以基督位格与十字架识破一切假道', '#ff5a7a'),
            ('gov',    '二、建立合神心意教会', '在圣道与纪律中牧养神家', '#3ee0a0'),
            ('pray',   '三、化神学为祷告颂赞', '以感恩与荣耀三一神收束一切', '#a78bfa'),
        )
    )
    heat = ''.join(kw(h, n, lab, c, tip) for h, ic, n, lab, tip, c, g in ITEMS)
    views = [
        ('fit', f'<div class="icm-g icm-fit">{fit}</div>'),
        ('full', f'<div class="icm-g icm-full">{full}</div>'),
        ('parts', f'<div class="mmap-bands">{"".join(parts)}</div>'),
        ('story', f'<div class="mmap-bands mmap-story">{story}</div>'),
        ('heat', f'<div class="mmap-kws">{heat}</div>'),
    ]
    return wrap('topics', '图标记忆地图 · 三大专题深研', keys, names, views)
