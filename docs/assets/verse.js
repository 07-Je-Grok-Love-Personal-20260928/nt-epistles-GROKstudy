/* 新约书信深读 v4.0.0 · 经文弹出：点按 .vr 弹出和合本修订版（RCUV 2010），再点 / 点外面 / Esc 关闭。数据按卷懒加载。
   数据：assets/data/rcuv/<BOOK>.json，按卷懒加载（悬停 / 按下时预取）；桌面为锚定浮层，窄屏为底部抽屉（可下滑关闭）。 */
(function(){'use strict';
var BN={GEN:'创世记',EXO:'出埃及记',LEV:'利未记',NUM:'民数记',DEU:'申命记',JOS:'约书亚记',JDG:'士师记',RUT:'路得记','1SA':'撒母耳记上','2SA':'撒母耳记下','1KI':'列王纪上','2KI':'列王纪下','1CH':'历代志上','2CH':'历代志下',EZR:'以斯拉记',NEH:'尼希米记',EST:'以斯帖记',JOB:'约伯记',PSA:'诗篇',PRO:'箴言',ECC:'传道书',SNG:'雅歌',ISA:'以赛亚书',JER:'耶利米书',LAM:'耶利米哀歌',EZK:'以西结书',DAN:'但以理书',HOS:'何西阿书',JOL:'约珥书',AMO:'阿摩司书',OBA:'俄巴底亚书',JON:'约拿书',MIC:'弥迦书',NAM:'那鸿书',HAB:'哈巴谷书',ZEP:'西番雅书',HAG:'哈该书',ZEC:'撒迦利亚书',MAL:'玛拉基书',MAT:'马太福音',MRK:'马可福音',LUK:'路加福音',JHN:'约翰福音',ACT:'使徒行传',ROM:'罗马书','1CO':'哥林多前书','2CO':'哥林多后书',GAL:'加拉太书',EPH:'以弗所书',PHP:'腓立比书',COL:'歌罗西书','1TH':'帖撒罗尼迦前书','2TH':'帖撒罗尼迦后书','1TI':'提摩太前书','2TI':'提摩太后书',TIT:'提多书',PHM:'腓利门书',HEB:'希伯来书',JAS:'雅各书','1PE':'彼得前书','2PE':'彼得后书','1JN':'约翰一书','2JN':'约翰二书','3JN':'约翰三书',JUD:'犹大书',REV:'启示录'};
var me=document.querySelector('script[src*="verse.js"]'),ver=((me&&me.src||'').match(/[?&]v=([^&]+)/)||[])[1]||'';
var cache={},pop=null,cur=null,raf=0,lastY=0;
function load(b){if(!cache[b])cache[b]=fetch('assets/data/rcuv/'+b+'.json?v='+ver).then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(){delete cache[b];return null});return cache[b]}
function parse(s){var m=s.match(/^(\w+)\.(\d+)\.(\d+)(?:-(\d+)\.(\d+))?$/);if(!m)return null;var c1=+m[2],v1=+m[3];return{b:m[1],c1:c1,v1:v1,c2:m[4]?+m[4]:c1,v2:m[5]?+m[5]:v1}}
function unit(r){return r.b==='PSA'?' 篇':' 章'}
function title(r){var n=BN[r.b]||r.b;if(!r.v1)return n+' '+r.c1+(r.c2!==r.c1?'–'+r.c2:'')+unit(r);return n+' '+r.c1+':'+r.v1+(r.c2!==r.c1?'–'+r.c2+':'+r.v2:(r.v2!==r.v1?'–'+r.v2:''))}
function url(r){return'https://www.bible.com/bible/140/'+r.b+'.'+r.c1+'.RCUVSS'}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(t){return esc(t).replace(/\{([^{}]*)\}/g,'<u>$1</u>').replace(/\n/g,'<br>')}
function plain(t){return t.replace(/[{}]/g,'').replace(/\n/g,'')}
var CAP=40;
function body(r,d){
  if(!d)return{h:'<p class="vpx">⚠️ 经文数据暂时无法载入（可能离线）。请稍后再点，或点下方链接在线阅读。</p>',t:''};
  if(!r.v1){r={b:r.b,c1:r.c1,c2:r.c2,v1:1,v2:((d.m||{})[r.c2]||176)};}
  var o='',tx='',n=0,tot=0,notes=[];
  for(var c=r.c1;c<=r.c2;c++){var ch=(d.v||{})[c]||{},nn=(d.n||{})[c]||{},a=c===r.c1?r.v1:1,b=c===r.c2?r.v2:((d.m||{})[c]||176);
    for(var v=a;v<=b;v++){var t=ch[v];if(t===undefined){if(d.m&&d.m[c]&&v>d.m[c])continue;tot++;continue}tot++;if(n>=CAP)continue;n++;
      var lab=(r.c2!==r.c1?c+':':'')+v;
      if(t==='')o+='<span class="vpv vpe"><sup>'+lab+'</sup>〔修订版此节并入上下文或仅见于部分古卷〕</span>';
      else{o+='<span class="vpv"><sup>'+lab+'</sup>'+fmt(t)+'</span>';tx+=plain(t)}
      if(nn[v])nn[v].forEach(function(x){notes.push('<li><i>'+lab+'</i>'+esc(x)+'</li>')})}}
  if(!n)return{h:'<p class="vpx">本处经文尚未离线收录，请点下方链接在线阅读。</p>',t:''};
  if(tot>n)o+='<p class="vpx">… 共 '+tot+' 节，此处显示前 '+n+' 节；余下请点「读全章」。</p>';
  if(notes.length)o+='<details class="vpn"><summary>📝 修订版小注（'+notes.length+'）</summary><ol>'+notes.join('')+'</ol></details>';
  return{h:o,t:tx}}
function ensure(){if(pop)return pop;pop=document.createElement('div');pop.id='vpop';pop.className='vpop';pop.setAttribute('role','dialog');pop.setAttribute('aria-modal','false');pop.hidden=true;
  pop.innerHTML='<div class="vpa" aria-hidden="true"></div><header><span class="vpi" aria-hidden="true">📖</span><b class="vpt"></b><span class="vpb">和合本修订版</span><button type="button" class="vpk" aria-label="复制经文" title="复制经文">📋</button><button type="button" class="vpc" aria-label="关闭经文" title="关闭（Esc）">✕</button></header><div class="vpbd" tabindex="-1"></div><footer><span class="vpf">RCUV 2010 · 离线打包</span><a class="vpl" target="_blank" rel="noopener">读全章 ↗</a></footer>';
  document.body.appendChild(pop);
  pop.querySelector('.vpc').addEventListener('click',function(){close(true)});
  pop.querySelector('.vpk').addEventListener('click',function(){var b=this,t=pop._txt?pop._txt+'（'+pop.querySelector('.vpt').textContent+'，和合本修订版）':'';if(!t)return;
    (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent='✓';setTimeout(function(){b.textContent='📋'},1200)},function(){b.textContent='✗';setTimeout(function(){b.textContent='📋'},1200)})});
  /* 底部抽屉：下滑关闭 */
  var sy=null;pop.addEventListener('touchstart',function(e){if(!pop.classList.contains('sheet'))return;var bd=pop.querySelector('.vpbd');if(e.target.closest('.vpbd')&&bd.scrollTop>0)return;sy=e.touches[0].clientY},{passive:true});
  pop.addEventListener('touchmove',function(e){if(sy==null)return;var dy=e.touches[0].clientY-sy;if(dy>0)pop.style.transform='translateY('+dy+'px)'},{passive:true});
  pop.addEventListener('touchend',function(e){if(sy==null)return;var dy=(e.changedTouches[0]||{}).clientY-sy;sy=null;pop.style.transform='';if(dy>70)close()},{passive:true});
  return pop}
function place(adj){if(!cur||!pop||pop.hidden)return;var rs=cur.getClientRects(),vw=document.documentElement.clientWidth,vh=innerHeight;
  var r=rs[0]||cur.getBoundingClientRect();if(cur._px!=null){for(var i=0;i<rs.length;i++){var x=rs[i];if(cur._px>=x.left-2&&cur._px<=x.right+2&&cur._py>=x.top-2&&cur._py<=x.bottom+2){r=x;break}}}
  var sheet=vw<600;pop.classList.toggle('sheet',sheet);
  if(sheet){pop.style.left='';pop.style.top='';pop.style.maxHeight='';return}
  if(r.width<1&&r.height<1){var d=cur.closest('details');while(d){d.open=true;d=d.parentElement&&d.parentElement.closest('details')}cur.scrollIntoView({block:'center'});rs=cur.getClientRects();r=rs[0]||cur.getBoundingClientRect()}
  var w=pop.offsetWidth,x0=Math.min(Math.max(8,r.left+r.width/2-w/2),vw-w-8),below=vh-r.bottom-14,above=r.top-14-60;
  var mh=Math.max(170,Math.min(440,Math.max(below,above)));pop.style.maxHeight=mh+'px';var h=pop.offsetHeight;
  var up=below<h&&above>below,y=up?r.top-h-10:r.bottom+10;
  pop.classList.toggle('up',up);pop.style.left=x0+'px';pop.style.top=Math.max(62,Math.min(y,vh-h-6))+'px';
  pop.querySelector('.vpa').style.left=Math.min(w-22,Math.max(12,r.left+r.width/2-x0-7))+'px'}
function open(el){var r=parse(el.dataset.r||'');if(!r)return;var d=el.closest('details');while(d){d.open=true;d=d.parentElement&&d.parentElement.closest('details')}var p=ensure();
  if(cur){cur.classList.remove('on');cur.setAttribute('aria-expanded','false')}
  cur=el;el.classList.add('on');el.setAttribute('aria-expanded','true');el.setAttribute('aria-controls','vpop');
  var tt=title(r);p.setAttribute('aria-label',tt+'（和合本修订版）');p.querySelector('.vpt').textContent=tt;p.querySelector('.vpl').href=url(r);p._txt='';
  var bd=p.querySelector('.vpbd');bd.innerHTML='<p class="vpx vpld">载入经文…</p>';p.classList.remove('in');p.hidden=false;lastY=scrollY;
  place();requestAnimationFrame(function(){p.classList.add('in')});
  load(r.b).then(function(d){if(cur!==el)return;var o=body(r,d);bd.innerHTML=o.h;p._txt=o.t;p.querySelector('.vpk').hidden=!o.t;bd.scrollTop=0;place(true)})}
function close(focus){if(!pop||pop.hidden)return;pop.classList.remove('in');pop.hidden=true;pop.style.transform='';if(cur){cur.classList.remove('on');cur.setAttribute('aria-expanded','false');if(focus)try{cur.focus({preventScroll:true})}catch(e){}}cur=null}
function act(el,e){e.preventDefault();e.stopPropagation();if(el===cur){close();return}el._px=e.clientX!=null&&e.detail?e.clientX:null;el._py=e.clientY;open(el)}
document.addEventListener('click',function(e){var el=e.target.closest&&e.target.closest('.vr[data-r]');if(el){act(el,e);return}if(pop&&!pop.hidden&&!pop.contains(e.target))close()},true);
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&cur){close(true);return}var el=e.target.closest&&e.target.closest('.vr[data-r]');if(el&&(e.key==='Enter'||e.key===' '))act(el,e)});
/* 预取：悬停 / 按下 / 聚焦时先载入该卷 */
function pre(e){var el=e.target.closest&&e.target.closest('.vr[data-r]');if(el){var b=(el.dataset.r||'').split('.')[0];if(b)load(b)}}
document.addEventListener('pointerover',pre,{passive:true});document.addEventListener('pointerdown',pre,{passive:true});document.addEventListener('focusin',pre);
addEventListener('scroll',function(){if(!cur||raf)return;raf=requestAnimationFrame(function(){raf=0;if(pop.classList.contains('sheet')){if(Math.abs(scrollY-lastY)>innerHeight*0.9)close();return}place()})},{passive:true});
addEventListener('resize',function(){if(cur)place()},{passive:true});
window.__verse={open:open,close:function(){close()},get cur(){return cur}};
})();
