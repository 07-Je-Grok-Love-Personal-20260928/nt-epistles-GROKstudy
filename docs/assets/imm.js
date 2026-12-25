/* 新约书信深读 v5.0.1 · 图标记忆地图：看法切换、入场动画（≤250ms，进入视口后）、图块说明浮层 */
(function(){
  'use strict';
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');
  function panesOf(root){return root.querySelectorAll('.imm-pane')}
  function showPane(root,key,animate){
    panesOf(root).forEach(function(p){
      var on=p.getAttribute('data-pane')===key;
      if(on){p.removeAttribute('hidden');if(animate&&!reduce){p.classList.remove('is-enter');void p.offsetWidth;p.classList.add('is-enter')}}
      else {p.setAttribute('hidden','');p.classList.remove('is-enter')}
    });
  }
  document.querySelectorAll('.imm').forEach(function(root){
    var on=root.querySelector('.imm-tab.on, .imm-tab[aria-selected="true"]');
    showPane(root, on&&on.getAttribute('data-pane')||'fit', false);
  });
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.imm-tab');
    if(!b) return;
    var root=b.closest('.imm'); if(!root) return;
    var pane=b.getAttribute('data-pane');
    root.querySelectorAll('.imm-tab').forEach(function(x){
      var on=x===b; x.classList.toggle('on',on); x.setAttribute('aria-selected',on?'true':'false');
    });
    showPane(root,pane,true);
  });
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(ents){
      ents.forEach(function(en){
        if(!en.isIntersecting) return;
        en.target.classList.add('is-in');
        if(!reduce && !document.documentElement.classList.contains('is-scrolling')){
          en.target.classList.add('is-anim');
          setTimeout(function(){ en.target.classList.remove('is-anim'); }, 260);
        }
        io.unobserve(en.target);
      });
    },{rootMargin:'80px 0px',threshold:0.05});
    document.querySelectorAll('.imm').forEach(function(el){ io.observe(el); });
  } else {
    document.querySelectorAll('.imm').forEach(function(el){ el.classList.add('is-in'); });
  }

  var pop=null,cur=null;
  function ensure(){
    if(pop) return pop;
    pop=document.createElement('div'); pop.id='immpop'; pop.hidden=true; pop.setAttribute('role','dialog');
    pop.innerHTML='<div class="ip-h"><b class="ip-t"></b><button type="button" class="ip-x" aria-label="关闭">✕</button></div><p class="ip-b"></p><button type="button" class="ip-go">查看本节</button>';
    document.body.appendChild(pop);
    pop.querySelector('.ip-x').addEventListener('click',close);
    pop.querySelector('.ip-go').addEventListener('click',function(){ if(cur) go(cur.getAttribute('href')); close(); });
    return pop;
  }
  function place(el){
    var r=el.getBoundingClientRect(),vw=document.documentElement.clientWidth,vh=innerHeight,sheet=vw<600;
    pop.classList.toggle('sheet',sheet);
    if(sheet){pop.style.left='';pop.style.top='';return}
    var w=pop.offsetWidth||280,h=pop.offsetHeight||120;
    var x=Math.min(Math.max(8,r.left+r.width/2-w/2),vw-w-8);
    var up=r.bottom+h+12>vh && r.top>h+12;
    var y=up?r.top-h-8:r.bottom+8;
    pop.style.left=x+'px'; pop.style.top=Math.max(62,Math.min(y,vh-h-8))+'px';
  }
  function open(el){
    var p=ensure(); cur=el;
    p.querySelector('.ip-t').textContent=el.getAttribute('title')||el.textContent.trim();
    p.querySelector('.ip-b').textContent=el.getAttribute('data-tip')||'';
    var href=el.getAttribute('href')||'';
    p.querySelector('.ip-go').hidden=!href;
    p.hidden=false; place(el);
  }
  function close(){ if(pop) pop.hidden=true; cur=null; }
  function go(href){
    if(!href) return;
    if(href.charAt(0)==='#'){
      var t=document.getElementById(href.slice(1));
      if(t){ t.scrollIntoView({block:'start',behavior:reduce?'auto':'smooth'}); return; }
    }
    location.href=href;
  }
  document.addEventListener('click',function(e){
    var el=e.target.closest&&e.target.closest('.imm a.icm-t, .imm a.mmap-kw');
    if(el){
      e.preventDefault();
      if(el===cur && pop && !pop.hidden){ close(); return; }
      open(el);
      return;
    }
    if(pop&&!pop.hidden&&!pop.contains(e.target)) close();
  },true);
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'&&pop&&!pop.hidden){ close(); return; }
    var el=e.target.closest&&e.target.closest('.imm a.icm-t, .imm a.mmap-kw');
    if(el&&(e.key==='Enter'||e.key===' ')){ e.preventDefault(); open(el); }
  });
  addEventListener('resize',function(){ if(cur&&pop&&!pop.hidden) place(cur); },{passive:true});
  addEventListener('scroll',function(){ if(cur&&pop&&!pop.hidden&&!pop.classList.contains('sheet')) place(cur); },{passive:true});

  document.addEventListener('click',function(e){
    var cb=e.target.closest&&e.target.closest('.cr-btn');
    if(!cb) return;
    var pane=cb.closest('.imm-pane'); if(!pane) return;
    var v=cb.getAttribute('data-cr');
    pane.querySelectorAll('.cr-btn').forEach(function(x){x.classList.toggle('on',x===cb)});
    pane.querySelectorAll('.cr-blk').forEach(function(b){
      var show=(v==='all'||b.getAttribute('data-cr')===v);
      if(show) b.removeAttribute('hidden'); else b.setAttribute('hidden','');
    });
  });
})();
