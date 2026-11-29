"""v13: scripture reference parser + wrapper (verse popovers, RCUV 和合本修订版).
wrap(html) wraps every recognised ref in <span class="vr" data-r="BOOK.c.v-c.v"> without changing text."""
import re,os,json,html as _h
HERE=os.path.dirname(os.path.abspath(__file__))
B=[('GEN','创','创世记',''),('EXO','出','出埃及记',''),('LEV','利','利未记',''),('NUM','民','民数记',''),('DEU','申','申命记',''),
('JOS','书','约书亚记',''),('JDG','士','士师记',''),('RUT','得','路得记',''),('1SA','撒上','撒母耳记上',''),('2SA','撒下','撒母耳记下',''),
('1KI','王上','列王纪上','列王记上'),('2KI','王下','列王纪下','列王记下'),('1CH','代上','历代志上',''),('2CH','代下','历代志下',''),
('EZR','拉','以斯拉记',''),('NEH','尼','尼希米记',''),('EST','斯','以斯帖记',''),('JOB','伯','约伯记',''),('PSA','诗','诗篇',''),
('PRO','箴','箴言',''),('ECC','传','传道书',''),('SNG','歌','雅歌',''),('ISA','赛','以赛亚书',''),('JER','耶','耶利米书',''),
('LAM','哀','耶利米哀歌',''),('EZK','结','以西结书',''),('DAN','但','但以理书',''),('HOS','何','何西阿书',''),('JOL','珥','约珥书',''),
('AMO','摩','阿摩司书',''),('OBA','俄','俄巴底亚书',''),('JON','拿','约拿书',''),('MIC','弥','弥迦书',''),('NAM','鸿','那鸿书',''),
('HAB','哈','哈巴谷书',''),('ZEP','番','西番雅书',''),('HAG','该','哈该书',''),('ZEC','亚','撒迦利亚书',''),('MAL','玛','玛拉基书',''),
('MAT','太','马太福音','马太'),('MRK','可','马可福音','马可'),('LUK','路','路加福音','路加'),('JHN','约','约翰福音','约翰'),
('ACT','徒','使徒行传',''),('ROM','罗','罗马书',''),('1CO','林前','哥林多前书',''),('2CO','林后','哥林多后书',''),('GAL','加','加拉太书',''),
('EPH','弗','以弗所书',''),('PHP','腓','腓立比书','腓利比书'),('COL','西','歌罗西书',''),('1TH','帖前','帖撒罗尼迦前书',''),('2TH','帖后','帖撒罗尼迦后书',''),
('1TI','提前','提摩太前书',''),('2TI','提后','提摩太后书',''),('TIT','多','提多书',''),('PHM','门','腓利门书',''),('HEB','来','希伯来书',''),
('JAS','雅','雅各书',''),('1PE','彼前','彼得前书',''),('2PE','彼后','彼得后书',''),('1JN','约壹','约翰一书','约一|约翰壹书'),
('2JN','约贰','约翰二书','约二|约翰贰书'),('3JN','约叁','约翰三书','约三|约翰叁书'),('JUD','犹','犹大书',''),('REV','启','启示录','')]
CODES=[b[0] for b in B]; SHORT={b[0]:b[1] for b in B}; FULL={b[0]:b[2] for b in B}
NAME={}
for c,s,f,a in B:
    for n in [s,f]+[x for x in a.split('|') if x]: NAME[n]=c
FULLN={n:c for n,c in NAME.items() if len(n)>=2 and n not in('撒上','撒下','王上','王下','代上','代下','林前','林后','帖前','帖后','提前','提后','彼前','彼后','约壹','约贰','约叁','约一','约二','约三')}
_CUV={'SOL':'SNG','EZE':'EZK','JOE':'JOL','NAH':'NAM','MAR':'MRK','JOH':'JHN','PHI':'PHP','JAM':'JAS','1JO':'1JN','2JO':'2JN','3JO':'3JN'}
VC={c:{int(k):v for k,v in d.items()} for c,d in json.load(open(os.path.join(HERE,'data','vc.json'))).items()}
def ok(c,ch,v=0):
    return c in VC and ch in VC[c] and (v==0 or 1<=v<=VC[c][ch]+1)
BN='|'.join(sorted(NAME,key=len,reverse=True))
D=r'[-–—~～至]'
N=r'\d{1,3}'
COL=r'\s?[:：]\s?'
# anchor forms
# 单章书卷（用“书名+节”即可）
ONE={c for c,chs in VC.items() if len(chs)==1}
# 章范围：创1–2、罗 12–16（“约 45–49”年份不匹配：约+空格+数字无“章”不收）
RX=re.compile(
 rf'(?P<A>(?P<ab>{BN})\s?(?P<ac>{N}){COL}(?P<av>{N})(?:\s?{D}\s?(?P<ae>{N})(?:{COL}(?P<aev>{N}))?)?)'
 rf'|(?P<B>(?P<bb>{BN})\s?第?\s?(?P<bc>{N})(?:\s?{D}\s?(?P<bce>{N}))?\s?[章篇](?:\s?第?\s?(?P<bv>{N})(?:\s?{D}\s?(?P<bve>{N}))?\s?节)?)'
 rf'|(?P<C>第\s?(?P<cc>{N})\s?章(?:\s?第?\s?(?P<cv>{N})(?:\s?{D}\s?(?P<cve>{N}))?\s?节)?)'
 rf'|(?P<P>(?<=[（(])(?P<pc>{N}){COL}(?P<pv>{N})(?:\s?{D}\s?(?P<pe>{N})(?:{COL}(?P<pev>{N}))?)?(?=[）)；;，,、\s]))'
 rf'|(?P<E>(?P<eb>{BN})\s?(?P<ec>{N})\s?{D}\s?(?P<ec2>{N}){COL}(?P<ev2>{N}))'
 rf'|(?P<CR>(?P<crb>{BN})(?P<crsp>\s?)(?P<crc>{N})\s?{D}\s?(?P<crc2>{N})(?!{COL}|\s?\d|\s?节)(?!\s*世纪))'
 rf'|(?P<G>(?:(?<=[（(；;、，,：:\s])|^)(?P<gb>{BN})(?P<gsp>\s?)(?P<gc>{N})(?=[；;）)」。，,、：:\s]|$)(?!\s*世纪)(?!\s*年))'
 rf'|(?P<OC>(?P<ocb>{BN})\s?(?P<ocv>{N})(?:\s?{D}\s?(?P<oce>{N}))?\s?节)'
 rf'|(?P<Q>(?<![\d:.\w/])(?P<qc>{N})[:：](?P<qv>{N})(?:\s?{D}\s?(?P<qe>{N})(?:[:：](?P<qev>{N}))?)?(?![\d]|[:：]\d))'
 rf'|(?P<R>(?<![\d:：.\w/–\-—第])(?P<rc>{N})(?:\s?{D}\s?(?P<re>{N}))?\s?章(?![\d节]))'
)
CONT=re.compile(rf'(?P<sep>\s?[；;]\s?|\s?[，,、]\s?)(?:(?P<b>{BN})\s?)?(?P<c>{N}){COL}(?P<v>{N})(?:\s?{D}\s?(?P<e>{N})(?:{COL}(?P<ev>{N}))?)?(?![\d:：])')
VLIST=re.compile(rf'(?P<sep>[，,、])(?P<v>{N})(?:\s?{D}\s?(?P<e>{N}))?(?![\d:：章节篇年月日岁个人次条问%])')
CJK=re.compile(r'[\u4e00-\u9fff]')
OKPRE=set('（(、，,；;：:见参读从与和及至到即如在 　　→—·「“《[【/|')
STATS={'refs':0,'pages':{}}
REFS=set()   # (code,c1,v1,c2,v2)
def _key(code,c1,v1,c2,v2): return f'{code}.{c1}.{v1}'+(f'-{c2}.{v2}' if (c2,v2)!=(c1,v1) else '')
def _span(txt,code,c1,v1,c2,v2):
    REFS.add((code,c1,v1,c2,v2)); STATS['refs']+=1
    return f'<span class="vr" data-r="{_key(code,c1,v1,c2,v2)}" tabindex="0" role="button">{txt}</span>'
def _rng(code,c,v,e,ev):
    c=int(c); v=int(v)
    if ev: c2=int(e); v2=int(ev)
    elif e: c2=c; v2=int(e)
    else: c2,v2=c,v
    if not ok(code,c,v) or not ok(code,c2,v2) or (c2,v2)<(c,v): return None
    return c,v,c2,v2
def wrap_text(t,ctx):
    """t: raw text segment (may contain entities); ctx: default book code or None"""
    out=[];i=0;last=None
    for m in RX.finditer(t):
        if m.start()<i: continue
        g=m.groupdict(); seg=None
        if g['A']:
            code=NAME[g['ab']]
            if len(g['ab'])==1 and m.start()>0 and t[m.start()-1] in '新旧立守背盟之圣': continue
            r=_rng(code,g['ac'],g['av'],g['ae'],g['aev'])
            if r: seg=(code,)+r
        elif g['B']:
            code=NAME[g['bb']]; pre=t[m.start()-1] if m.start()>0 else ' '
            if len(g['bb'])==1 and CJK.match(pre) and pre not in OKPRE and not re.match(r'\s\d',t[m.end('bb'):m.end('bb')+2]): continue
            c1=int(g['bc']); c2=int(g['bce'] or c1)
            if g['bv']:
                v1=int(g['bv']); v2=int(g['bve'] or v1)
                if c2==c1 and ok(code,c1,v1) and ok(code,c1,v2) and v2>=v1: seg=(code,c1,v1,c1,v2)
            elif ok(code,c1) and ok(code,c2) and c2>=c1: seg=(code,c1,0,c2,0)
        elif g['C'] and ctx:
            c1=int(g['cc'])
            if g['cv']:
                v1=int(g['cv']); v2=int(g['cve'] or v1)
                if ok(ctx,c1,v1) and ok(ctx,c1,v2) and v2>=v1: seg=(ctx,c1,v1,c1,v2)
            elif ok(ctx,c1): seg=(ctx,c1,0,c1,0)
        elif g['P'] and ctx:
            r=_rng(ctx,g['pc'],g['pv'],g['pe'],g['pev'])
            if r: seg=(ctx,)+r
        elif g['E']:
            code=NAME[g['eb']]; c1=int(g['ec']); c2=int(g['ec2']); v2=int(g['ev2'])
            if c2>c1 and ok(code,c1,1) and ok(code,c2,v2) and v2>=1: seg=(code,c1,1,c2,v2)
        elif g.get('CR'):
            code=NAME[g['crb']]
            if g['crb']=='约' and g.get('crsp'): pass
            else:
                c1,c2=int(g['crc']),int(g['crc2'])
                if c2>=c1 and ok(code,c1) and ok(code,c2): seg=(code,c1,0,c2,0)
                elif code in ONE and ok(code,1,c1) and ok(code,1,c2) and c2>=c1: seg=(code,1,c1,1,c2)
        elif g.get('OC'):
            code=NAME[g['ocb']]
            v1=int(g['ocv']); v2=int(g['oce'] or v1)
            if code in ONE and ok(code,1,v1) and ok(code,1,v2) and v2>=v1: seg=(code,1,v1,1,v2)
        elif g['G']:
            if g['gb']=='约' and g.get('gsp'): pass
            else:
                code=NAME[g['gb']]; c1=int(g['gc'])
                if ok(code,c1): seg=(code,c1,0,c1,0)
                elif code in ONE and ok(code,1,c1): seg=(code,1,c1,1,c1)
        elif g['Q'] and ctx:
            if int(g['qv'])>=1:
                r=_rng(ctx,g['qc'],g['qv'],g['qe'],g['qev'])
                if r: seg=(ctx,)+r
        elif g['R'] and ctx:
            c1=int(g['rc']); c2=int(g['re'] or c1)
            if ok(ctx,c1) and ok(ctx,c2) and c2>=c1: seg=(ctx,c1,0,c2,0)
        if not seg: continue
        out.append(t[i:m.start()]); out.append(_span(m.group(0),*seg)); i=m.end(); code=seg[0]; cc=seg[3]
        if g['B'] or g['C'] or g['G'] or g['R']: continue
        # continuation list
        while True:
            n=CONT.match(t,i)
            if n:
                cd=NAME[n.group('b')] if n.group('b') else code
                r=_rng(cd,n.group('c'),n.group('v'),n.group('e'),n.group('ev'))
                if not r: break
                out.append(t[i:n.start('b') if n.group('b') else n.start('c')]); s0=n.start('b') if n.group('b') else n.start('c')
                out.append(_span(t[s0:n.end()],cd,*r)); i=n.end(); code=cd; cc=r[2]; continue
            n=VLIST.match(t,i)
            if n:
                r=_rng(code,cc,n.group('v'),n.group('e') and cc,n.group('e'))
                if not r: break
                out.append(n.group('sep')); out.append(_span(t[n.start('v'):n.end()],code,*r)); i=n.end(); continue
            break
    out.append(t[i:]); return ''.join(out)
TAGRE=re.compile(r'(<!--.*?-->|<[^>]+>)',re.S)
VOID={'br','img','input','meta','link','hr','wbr','source','col','area'}
SKIPT={'a','svg','script','style','textarea','button','code','pre','title','sup','select','option','label','input','head','nav'}
SKIPC=re.compile(r'class="[^"]*\b(?:mersvg|mer|quiz|vv|toc|toc-l|toc-g|crumb|pnx|fab|tpanel|chips|navtab|vr|leg|legend-em|cci|rbody|srcbox|imm|imm-tab|imm-h|icm-t|icm-fit|mmap-kw|icm-n)\b[^"]*"|id="(?:toc|toc-page|toc-global|tocwrap)"')
def wrap(h):
    s=h.find('<main'); e=h.rfind('</main>')
    if s<0: return h
    body=h[s:e]; out=[]; stack=[]; skip=0
    for part in TAGRE.split(body):
        if not part: continue
        if part.startswith('<'):
            if part.startswith('<!'): out.append(part); continue
            m=re.match(r'</?([a-zA-Z0-9]+)',part)
            if not m: out.append(part); continue
            t=m.group(1).lower()
            if part.startswith('</'):
                while stack:
                    tt,sk,bk=stack.pop()
                    if sk: skip-=1
                    if tt==t: break
            elif t not in VOID and not part.endswith('/>'):
                sk=1 if (t in SKIPT or SKIPC.search(part)) else 0
                bm=re.search(r'data-bk="(\w+)"',part)
                skip+=sk; stack.append((t,sk,bm.group(1) if bm else None))
            out.append(part)
        else:
            if skip or not re.search(r'\d',part): out.append(part); continue
            ctx=next((x[2] for x in reversed(stack) if x[2]),None)
            out.append(wrap_text(part,ctx))
    return h[:s]+''.join(out)+h[e:]
def code_of(name):
    name=re.sub(r'^\d+．','',name)
    for n in sorted(FULLN,key=len,reverse=True):
        if name.startswith(n): return FULLN[n]
    return None
