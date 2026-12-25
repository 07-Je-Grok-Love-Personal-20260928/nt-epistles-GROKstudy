# -*- coding: utf-8 -*-
from common import src,  md, tip
from mapsui import all_maps, letters_map
from imm import map_maps
from visuals import write_send_svg
def build(eps):
    b=['<p class="lead">'+md("地图解决一个问题：**这些书信是在什么世界里写成、送给谁的。** 先看概念图抓住关系，再在真实地图上定位。")+'</p>', map_maps()]+ [src("本馆所有互动地图在瓦片源失败时，可回退到本站打包的 Natural Earth 离线矢量；概念图不依赖网络。")]
    b.append(all_maps())
    b.append(letters_map(eps))
    b.append(write_send_svg())
    b.append('<h2 id="m8">读地图时要抓住的历史</h2>')
    b.append(tip("key","道路与海运是福音的骨架","罗马和平提供的道路、海运与共同语言（希腊文），使书信能在数周内送达并在聚会中宣读（{{西4:16}}；{{罗16:1}}）。"))
    b.append(tip("cov","行省里的圣约群体","外邦教会不是帝国的宗教公会，而是被呼召出黑暗的==圣约子民==（{{彼前2:9}}），分散在行省城市里，却同属一个身体。"))
    b.append(tip("hard","帝王崇拜不是背景装饰","称凯撒为“主、救主”，与认信“耶稣是主”正面冲突。[[以弗所]]、[[帖撒罗尼迦]]、[[罗马]]的逼迫，首先是效忠之争，不是抽象教义之争。"))
    b.append(tip("app","定位是为了应用","知道加拉太在争割礼、哥林多在争恩赐、罗马在争餐桌团契，读经就不会把经文抽成口号。++先进入他们的城，再把话带回你的城。++"))
    b.append(tip("mnemo","五张地图口诀","@@行省是地址，旅行是故事，锁链进罗马，五省是寄居，七灯在亚细亚。@@"))
    return "".join(b)
