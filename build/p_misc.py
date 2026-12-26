# -*- coding: utf-8 -*-
from common import md, esc, cq, verse_card, VER, DATE, CREEDS, src
from epi import GN, mindtree
from p_mem import PG
from imm import map_books, map_sources

def index(eps):
    b = []
    b.append(
        '<div class="intro2 glass reveal"><p>'
        + md("新约书信共 **21 卷**（罗马书至犹大书），是复活升天的基督藉使徒写给教会的圣约话语，围绕==罪—救赎—感恩==展开福音真义与教会生活。")
        + '</p></div>'
    )
    b.append(
        '<h2 id="i1">📚 21 卷书信一览</h2>'
        + map_books(eps)
        + '<div class="bgrid">'
        + "".join(
            f'<a class="bk glass reveal" href="{PG[e["g"]]}#{e["id"]}" style="--gc:{GN[e["g"]][1]}">'
            f'<span class="bi">{e["ic"]}</span><b>{e["n"]}</b><small>{e["kw"]} · {e["ch"]} 章</small></a>'
            for e in eps
        )
        + '</div>'
    )
    b.append('<div class="glegend">' + "".join(f'<span style="--gc:{c}">{n}</span>' for n, c in GN.values()) + '</div>')
    b.append(
        '<h2 id="i2">🔎 专题与全景入口</h2>'
        '<div class="qlinks">'
        '<a class="qlink glass" href="bible.html#theme-matrix">🔥 21 卷 × 八大主题热力矩阵 →</a>'
        '<a class="qlink glass" href="maps.html#write-send">✉️ 写作地 → 收信地关系图 →</a>'
        '<a class="qlink glass" href="doctrine.html#glossary">🏛️ 希腊文与改革宗核心术语表 →</a>'
        '<a class="qlink glass" href="topics.html">🛡️ 专题深研：异端辨识 · 教会治理 · 祷告颂赞 →</a>'
        '</div>'
    )
    b.append('<h2 id="i3">🌳 书信总思维导图</h2>' + mindtree("📨 新约书信 21 卷", eps, cross_page=True))
    b.append(
        '<h2 id="i4">✨ 一节总纲</h2>'
        + verse_card("罗11:36")
        + src('书信的神学从神开始，也以颂赞结束：罗马书 1–11 章的教义在罗11:36的颂赞中收尾，12 章起转入感恩生活。全站学习路线与笔记标记图例见「指南、来源与校验」页。')
    )
    return "".join(b)

def sources(stats):
    S = [
        ("信经与信条（逐字引用来源）", [
            ("CCI 使徒信经", CREEDS["apostles"]["url"]),
            ("CCI 尼西亚信经", CREEDS["nicene"]["url"]),
            ("CCI 亚他那修信经", CREEDS["athanasian"]["url"]),
            ("CCI 海德堡要理问答", "https://ccifellowship.org/books/book-of-praise/confessions/heidelberg-catechism"),
            ("CCI 比利时信条", "https://ccifellowship.org/books/book-of-praise/confessions/the-belgic-confession"),
            ("CCI 多特信经", "https://ccifellowship.org/books/book-of-praise/confessions/canons-of-dort"),
        ]),
        ("CCI 相关讲道（延伸阅读）", [
            ("林前系列（讲道 105–112）", "https://ccifellowship.org/sermons/text/105"),
            ("彼前系列 2：重生的人专心盼望基督的再来", "https://ccifellowship.org/sermons/text/104"),
            ("要结出信实的果子", "https://ccifellowship.org/sermons/text/92"),
            ("海德堡要理问答第 46 主日讲道", "https://ccifellowship.org/sermons/heidelberg-catechism/lord-day-46"),
        ]),
        ("经文与地图", [
            ("和合本修订版（RCUV 2010）经文：信望爱 bible.fhl.net（version=rcuv），本站离线打包", "https://bible.fhl.net/"),
            ("和合本（CUV）正文摘句：getBible API", "https://api.getbible.net/v2/cus/45/1.json"),
            ("Natural Earth 地图数据（公有领域）", "https://www.naturalearthdata.com/"),
            ("Leaflet 1.9.4（本地打包，无 CDN）", "https://leafletjs.com/"),
            ("DARE 罗马帝国底图瓦片", "https://dh.gu.se/dare/"),
            ("OpenStreetMap / CARTO / Esri / OpenTopoMap 底图", "https://www.openstreetmap.org/copyright"),
        ]),
        ("改革宗参考（未直接引用原文，仅供延伸）", [
            ("ccreformed.org", "https://www.ccreformed.org/"),
            ("reformedbeginner.net", "https://reformedbeginner.net/"),
            ("加拿大改革宗教会 CanRC", "https://canrc.org/"),
            ("北美联合改革宗教会 URCNA", "https://www.urcna.org/"),
            ("传承改革宗教会 HRC", "https://heritagereformed.com/"),
            ("基督教改革宗教会 PRCA", "https://prca.org/"),
            ("正统长老会 OPC", "https://opc.org/"),
            ("Mid-America Reformed Seminary", "https://www.midamerica.edu/"),
            ("Canadian Reformed Theological Seminary", "https://crts.ca/"),
            ("Puritan Reformed Theological Seminary", "https://prts.edu/"),
        ]),
        ("威斯敏斯特标准（比较用）", [
            ("RTF-USA 简体中文译本（贾少彬 译），本站引文取自其数据", "https://rtf-usa.org/"),
        ]),
    ]
    b = [
        '<h2 id="s0">🧭 学习路线与笔记图例</h2>'
        + map_sources()
        + '<h3 id="s0-1">推荐阅读顺序</h3>'
        '<div class="flow">'
        + "".join(
            f'<a class="fstep" href="{h}"><span class="n">{k+1}</span>{t}</a>' + ('<i class="farr">➜</i>' if k < 7 else '')
            for k, (h, t) in enumerate([
                ("bible.html", "圣经与圣约：救赎历史全景"),
                ("history.html", "时间线、故事线与文化"),
                ("maps.html", "地图馆：行省、行程与航海"),
                ("paul-major.html", "逐卷深读（四组 21 卷）"),
                ("doctrine.html", "十一大教义主题与术语表"),
                ("topics.html", "专题深研：护教、治理、祷告"),
                ("creeds.html", "三大普世信经背诵与对比"),
                ("memory.html", "口诀、记忆卡与自测小考"),
            ])
        )
        + '</div>'
        '<h3 id="s0-2">全站笔记标记图例</h3>'
        '<div class="tbl"><table><thead><tr><th>标记</th><th>样式</th><th>用途</th></tr></thead><tbody>'
        '<tr><td><b class="key">重点</b></td><td>金色加粗 + 实线下划线 + 浅金底纹</td><td>核心命题、钥句</td></tr>'
        '<tr><td><span class="hard">难点</span></td><td>珊瑚红底纹 + 波浪下划线</td><td>易误解或有争议之处</td></tr>'
        '<tr><td><span class="cov">圣约</span></td><td>紫色虚线下划线 + 浅紫底</td><td>恩典之约、应许、记号与印证</td></tr>'
        '<tr><td><span class="term">术语</span></td><td>青色点线下划线</td><td>需要准确定义的神学词汇</td></tr>'
        '<tr><td><span class="app">应用</span></td><td>绿色实线下划线</td><td>生活、教会与祷告落实</td></tr>'
        '<tr><td><span class="mnemo">记忆</span></td><td>橙色底纹 + 双下划线</td><td>口诀、记忆钩与结构提纲</td></tr>'
        '<tr><td><span class="vr" data-r="ROM.1.17" tabindex="0" role="button">罗1:17</span></td><td>蓝色虚线下划线出处</td><td>点按弹出和合本修订版（RCUV 2010），再次点按关闭</td></tr>'
        '<tr><td>✦⚠🤝◈🌱🧠 色块</td><td>左侧色条呼出框</td><td>重点 / 难点 / 圣约 / 术语 / 应用 / 记忆</td></tr>'
        '<tr><td>📘📗📕</td><td>左侧色条引文</td><td>海德堡 · 比利时 · 多特（CCI 逐字）</td></tr>'
        '</tbody></table></div>'
    ]
    b.append('<h2 id="s1">🔖 引用来源</h2>')
    for k, (t, L) in enumerate(S):
        b.append(f'<h3 id="s1-{k}">{t}</h3><ul class="src">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in L) + '</ul>')
    b.append('<h2 id="s2">✅ 校验结果</h2><div class="tbl"><table><tbody>' + "".join(f'<tr><td><b>{k}</b></td><td>{v}</td></tr>' for k, v in stats) + '</tbody></table></div>')
    b.append('<h2 id="s3">⚠️ 说明与局限</h2><ul class="src"><li>信条引文逐字取自 ccifellowship.org 的中文译本；其他译本措辞可能不同。</li><li>年代、写作地点、作者问题（如希伯来书）列出改革宗与保守福音派常见观点，学界有其他看法。</li><li>地图路线为依据使徒行传地名连成的示意线，不代表精确的古代道路。</li><li>讲解、口诀与图表为本站学习整理，不是任何教会的正式文件；权威在圣经，其次在教会公认的信条。</li></ul>')
    b.append(
        '<h2 id="s4">🗂️ 版本记录</h2><div class="tbl"><table><thead><tr><th>版本</th><th>日期（北京时间）</th><th>说明</th></tr></thead><tbody>'
        '<tr><td>v7.0.0</td><td>2026-12-26</td><td>结构导航重构（五组编号下拉顶栏、三级可折叠目录 + 1级/2级/3级/全部展开控制、三色标题序号同步）；首页直入「新约书信」核心内容，学习路线与图例移至末页；全面清理正文冗余括号与打断阅读的说明杂讯；整体排版与暗亮双模式高对比度深度美化；新增「专题深研」页（异端辨识、教会治理与纪律、祷告与颂赞）及第 34 张五模式图标记忆地图；移除卡片重模糊实现 60fps 丝滑原生滚动。</td></tr>'
        '<tr><td>v6.0.0</td><td>2026-12-25</td><td>修复首页思维导图 21 个跨页锚点；宽表手机卡片化与放大触控热区；亮色模式优化；21 卷讨论题与答案分析、希腊文关键词与全站术语表；加厚约贰/约叁/门/帖后；罗/林前/来逐章深读；教牧与以弗所作者争议短卡；教义页「圣灵与恩赐」专节；自测小考解析；罗/来/加论证流程图、21 卷主题热力矩阵、写作地→收信地关系图；信经记忆地图手机一屏选择器；手机地图加高与全屏切换。</td></tr>'
        '<tr><td>v5.0.1</td><td>2026-11-29</td><td>手机记忆地图与下方卡片铺满全宽（总内边距约 10px）；说明文字下沉到页脚来源与说明；入场动画总时长 ≤250ms；图块字号略增。</td></tr>'
        '<tr><td>v5.0.0</td><td>2026-11-29</td><td>各模块新增五种看法的图标记忆地图（一屏图块可点按跳转）；入场与切换动画；沿用 v4 全部功能。</td></tr>'
        '<tr><td>v4.0.0</td><td>2026-11-29</td><td>来源说明移至各页底部；全站经文出处可点按弹出和合本修订版（RCUV 2010）；新增各卷核心模块；继续顺滑优化。</td></tr>'
        '<tr><td>v3.0.0</td><td>2026-11-14</td><td>三级可折叠可横向拖宽目录（全站 + 本页、滚动高亮自动展开、宽度记忆）；原生滚动取代 Lenis；滚动时暂停云层与重阴影；地图/历史结构分组。</td></tr>'
        '<tr><td>v2.0.0</td><td>2026-11-14</td><td>地图馆：概念图 + 可切换多源互动地图（失败自动回退至 Natural Earth 离线矢量）；笔记标记六色体系；滚动与毛玻璃性能优化；配色刷新。</td></tr>'
        '<tr><td>v1.0.0</td><td>2026-10-23</td><td>首次发布：21 卷深读、整本圣经与圣约、时间线、教义主题、三大信经、记忆自测。</td></tr>'
        '</tbody></table></div>'
    )
    return "".join(b)
