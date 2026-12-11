# -*- coding: utf-8 -*-
import sys, os, datetime
sys.path.insert(0, sys.argv[1])
import g_core
import g_zones
import g_plan
import g_sec1, g_sec2, g_sec3, g_sec4
import g_tips

probs, _ = g_plan.validate()
assert not probs, probs

CSS = r"""
:root{--page:#f9f9f9;--surface:#fff;--ink:#191919;--ink2:#666;--line:#e7e7e7;--base:#c2c2c2;--acc:#257de0;--onacc:#fff;
--mut:#cfcfcf;--gmark:#8f8f8f;--old:#5a5a5a;--chip:#f4f4f4;--tint:#f3f7fd;--good:#0aac23;--warn:#fbb315;--crit:#dc3c3d}
@media (prefers-color-scheme:dark){:root{--page:#0b0b0b;--surface:#191919;--ink:#efefef;--ink2:#9c9c9c;--line:#303030;--base:#474747;
--acc:#338ced;--onacc:#0b0b0b;--mut:#3d3d3d;--gmark:#707070;--old:#b9b9b9;--chip:#242424;--tint:#141c26}}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{margin:0;background:var(--page);color:var(--ink);font:15px/1.7 system-ui,"Segoe UI","Microsoft YaHei UI","PingFang SC",sans-serif;-webkit-text-size-adjust:100%}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
a{color:var(--acc)}
header.top{background:var(--surface);border-bottom:1px solid var(--line);padding:28px 0 18px}
.eyebrow{color:var(--ink2);font-size:13px;letter-spacing:.04em}
h1{font-size:30px;line-height:1.25;margin:6px 0 6px;text-wrap:balance}
h1 .en{font-weight:400;color:var(--ink2);font-size:.62em}
.sub{color:var(--ink2);margin:0 0 14px}
.tools{display:flex;gap:18px;flex-wrap:wrap;align-items:center;font-size:13px;color:var(--ink2)}
.seg{display:inline-flex;border:1px solid var(--base);border-radius:8px;overflow:hidden;margin-left:6px}
.seg button{border:0;background:var(--surface);color:var(--ink);padding:4px 12px;font:inherit;cursor:pointer}
.seg button+button{border-left:1px solid var(--base)}
.seg button[aria-pressed=true]{background:var(--ink);color:var(--surface)}
select{font:inherit;color:var(--ink);background:var(--surface);border:1px solid var(--base);border-radius:8px;padding:3px 8px;margin-left:6px}
nav.toc{position:sticky;top:0;z-index:5;background:var(--surface);border-bottom:1px solid var(--line)}
nav.toc .wrap{display:flex;gap:1px;overflow-x:auto;padding-top:8px;padding-bottom:8px}
nav.toc a{flex:none;color:var(--ink);text-decoration:none;font-size:12.5px;padding:4px 6px;border-radius:999px;border:1px solid transparent}
nav.toc a:hover{border-color:var(--base)}
main{padding:8px 0 60px}
section{background:var(--surface);border:1px solid var(--line);border-radius:14px;margin:22px 0;padding:8px 26px 24px}
section>h2{font-size:22px;margin:18px 0 6px;display:flex;gap:10px;align-items:baseline}
section>h2 .n{color:var(--ink2);font-weight:400;font-size:.7em}
h3{font-size:17px;margin:28px 0 8px}
h4{font-size:15px;margin:22px 0 6px}
h5{margin:12px 0 4px;font-size:12.5px;letter-spacing:.04em;color:var(--ink2);font-weight:600}
p{margin:10px 0}
p.lead{font-size:16px}
p.fine{color:var(--ink2);font-size:13px}
ul,ol{margin:6px 0;padding-left:22px}
li{margin:4px 0}
ol.steps>li{margin:8px 0}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:14px 0}
@media(max-width:860px){.grid2{grid-template-columns:1fr}section{padding:6px 14px 18px}h1{font-size:24px}}
.panel{border:1px solid var(--line);border-radius:12px;padding:4px 18px 12px;background:var(--surface)}
.panel h4{margin-top:14px}
.chip{display:inline-flex;align-items:center;gap:5px;padding:1px 8px 1px 3px;margin:1px 1px;border:1px solid var(--line);border-radius:7px;background:var(--chip);white-space:nowrap;vertical-align:middle;line-height:1.5;font-size:.94em}
.chip .ic{width:22px;height:22px;border-radius:4px;object-fit:contain;background:#1d1d1d;flex:none}
.chip .zh{font-weight:600}
.chip .en{color:var(--ink2);font-size:.86em}
.chip .nick{color:var(--ink2);font-size:.82em}
.chip.sm{padding:0 6px 0 2px;font-size:.88em}
.chip.sm .ic{width:18px;height:18px}
.chip.k-attr,.chip.k-small,.chip.k-jewel{background:transparent}
.zc::before{content:"／";color:var(--ink2);font-weight:400}
body.n-intl .zc,body.n-intl .zsep{display:none}
body.n-cn .zi,body.n-cn .zsep{display:none}
body.n-cn .zc::before{content:""}
.zone,.boss{white-space:nowrap}
.zen{font-weight:600}
.zone .zh,.boss .bzh{color:var(--ink2);margin-left:6px;font-size:.92em}
.alv{margin-left:6px;font-size:.78em;color:var(--ink2);border:1px solid var(--line);border-radius:5px;padding:0 5px}
.arrow{color:var(--ink2)}
.co{--c:var(--acc);display:flex;gap:10px;border:1px solid var(--line);border-left:4px solid var(--c);border-radius:8px;padding:10px 14px;margin:14px 0;background:var(--surface)}
.co-i{flex:none;width:20px;height:20px;border-radius:50%;background:var(--c);color:#fff;font-weight:700;font-size:12px;display:grid;place-items:center;margin-top:3px}
.co-tip{--c:var(--good)}.co-warn{--c:var(--warn)}.co-crit{--c:var(--crit)}
.co-warn .co-i{color:#191919}
.co-l{margin-right:4px}
table.es td:first-child{white-space:nowrap;font-weight:600}
.gcard{border:1px solid var(--line);border-radius:12px;margin:14px 0;padding:10px 16px 12px;background:var(--surface)}
.gc-h{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px}
.gc-role{font-weight:600}
.ph{display:inline-block;font-size:12px;font-weight:700;border:1px solid var(--base);border-radius:999px;padding:0 9px;white-space:nowrap;line-height:1.6}
.ph-wall{border-color:var(--acc);box-shadow:inset 0 0 0 1px var(--acc)}.ph-all{border-style:dashed}
.gc-l{color:var(--ink2);font-size:.9em;margin:4px 0 2px}
ol.gc-p{list-style:none;margin:8px 0 4px;padding:0}
ol.gc-p>li{padding:5px 0;border-top:1px dashed var(--line)}
.slot{display:inline-block;min-width:26px;text-align:center;font-size:11.5px;font-weight:700;border-radius:5px;border:1px solid var(--base);margin-right:8px;font-variant-numeric:tabular-nums}
.slot-alt{border-style:dotted;font-weight:600}
.req{color:var(--ink2);font-size:12.5px;margin-left:8px;white-space:nowrap}
.srcb{display:inline-block;font-size:11.5px;border-radius:5px;padding:0 6px;margin-left:8px;border:1px solid var(--base);color:var(--ink2);white-space:nowrap;line-height:1.55}
.srcb.s-data{border-style:dashed}
.gc-n{display:block;color:var(--ink2);font-size:.9em;margin:2px 0 0 36px}
.gc-m{font-size:.92em;margin:6px 0 2px;padding-top:6px;border-top:1px dashed var(--line)}
.gc-rec{border-top:1px solid var(--line);margin-top:8px;padding-top:7px;line-height:2}
.gc-rec .lab{display:block;color:var(--ink2);font-size:12.5px;line-height:1.5;margin-bottom:2px}
.gc-rec .chip{background:transparent;padding:0 6px}
.chip.used{border-color:var(--ink2)}.chip.used::before{content:'✓';font-weight:700;font-size:.85em}
.co ul.dl{margin:6px 0;padding-left:20px}.co ul.dl li{margin:3px 0}a.dl{font-weight:600;overflow-wrap:anywhere}
.setup{border:1px solid var(--line);border-radius:12px;margin:14px 0;padding:2px 16px 10px}
.setup-t{font-weight:700;padding:10px 0 8px;border-bottom:1px solid var(--line)}
.setup-r{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:4px 18px;padding:7px 0;border-bottom:1px dashed var(--line);align-items:center}
.setup-s{display:flex;flex-wrap:wrap;align-items:center;gap:2px}
.setup-n{color:var(--ink2);font-size:.9em}
.lk{color:var(--ink2);margin:0 2px}
.setup-f{color:var(--ink2);font-size:.9em;padding-top:8px}
@media(max-width:860px){.setup-r{grid-template-columns:1fr}}
.tw{overflow-x:auto;margin:10px 0}
table{border-collapse:collapse;width:100%;font-size:14px}
th{text-align:left;font-weight:600;color:var(--ink2);font-size:12.5px;border-bottom:1px solid var(--base);padding:6px 10px;white-space:nowrap}
td{border-bottom:1px solid var(--line);padding:7px 10px;vertical-align:top}
table.num td:not(:first-child){font-variant-numeric:tabular-nums}
table.gl td:first-child{white-space:nowrap}
table.gl .ic{width:22px;height:22px;vertical-align:-6px;border-radius:4px;background:#1d1d1d;margin-right:4px}
table.lvt{table-layout:fixed;min-width:900px}
table.lvt td{padding:9px 10px}
.zl{margin-bottom:6px}
.zsub{display:block;color:var(--ink2);font-size:12.5px;line-height:1.4}
.act{line-height:1.9}
.note{color:var(--ink2);font-size:13px;margin-top:3px}
.lvn{font-size:18px;font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.key>td{background:var(--tint)}
tr.key>td.lvn{box-shadow:inset 4px 0 0 var(--acc)}
tr.actrow>td{background:var(--page);font-weight:700;border-bottom:1px solid var(--base)}
.ptl{margin:3px 0}
.ptl.refund{opacity:.85}
.pt{display:inline-block;min-width:30px;text-align:center;font-size:11.5px;font-weight:700;border-radius:5px;padding:0 6px;margin-right:6px;border:1px solid var(--base);font-variant-numeric:tabular-nums}
.pt-b{border-style:dashed}
.pt-r{border-style:dotted}
.attr{font-size:12.5px;font-weight:600;margin-left:4px;white-space:nowrap}
.eff{font-size:12.5px;color:var(--ink2);margin-left:4px}
ul.pts{list-style:none;padding:0;margin:4px 0}
ul.pts li{margin:3px 0}
.zc-card{border:1px solid var(--line);border-radius:12px;margin:16px 0;overflow:hidden}
.zc-h{display:flex;justify-content:space-between;gap:10px 16px;flex-wrap:wrap;align-items:baseline;padding:11px 16px;border-bottom:1px solid var(--line);background:var(--tint)}
.zc-t{font-size:15.5px;display:flex;flex-wrap:wrap;gap:4px 8px;align-items:baseline}
.zc-m{display:flex;gap:10px;align-items:center;font-size:12.5px;color:var(--ink2)}
.lvb{border:1px solid var(--base);border-radius:999px;padding:1px 10px;color:var(--ink);font-weight:600;background:var(--surface);white-space:nowrap}
.ts{white-space:nowrap}
.zc-b{display:grid;grid-template-columns:1fr 1fr;gap:0 30px;padding:4px 16px 14px}
@media(max-width:860px){.zc-b{grid-template-columns:1fr}}
.figure{margin:16px 0}
figcaption{color:var(--ink2);font-size:13px;margin-top:8px;max-width:820px}
.fig{border:1px solid var(--line);border-radius:12px;padding:14px 16px;overflow-x:auto}
svg.chart{width:100%;max-width:820px;height:auto;display:block;min-width:560px}
svg.chart.tl{max-width:1000px;min-width:760px}
.bar.b-acc{fill:var(--acc)}.bar.b-mut{fill:var(--gmark)}
.blab{fill:var(--ink);font-size:13px;font-weight:600}
.bsub{fill:var(--ink2);font-size:11px}
.bval{fill:var(--ink);font-size:13px;font-variant-numeric:tabular-nums}
.bbase,.tick,.actl{stroke:var(--base);stroke-width:1}
.bhit{fill:transparent}
.brow:hover .bar{opacity:.8}
.legend{display:flex;gap:6px 18px;flex-wrap:wrap;font-size:12.5px;color:var(--ink2);margin:0 0 8px}
.sw{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.sw.b-acc{background:var(--acc)}.sw.b-mut{background:var(--gmark)}
.sw.nd-new{background:var(--acc);border-radius:50%}.sw.nd-old{background:var(--old);border-radius:50%}
.sw.nd-ref{border:1.5px dashed var(--old);border-radius:50%}.sw.nd-ctx{background:var(--mut);border-radius:50%}
.tleg{margin:12px 0}
details.twin{margin-top:8px;font-size:13px}
details.twin summary{cursor:pointer;color:var(--ink2)}
.treebox{border:1px solid var(--line);border-radius:12px;overflow-x:auto}
svg.tree{display:block;width:100%;min-width:780px;height:auto}
.t-ce{fill:none;stroke:var(--line);stroke-width:1.6}
.t-ole{fill:none;stroke:var(--old);stroke-width:3}
.t-ne{fill:none;stroke:var(--acc);stroke-width:3.5}
.t-re,.t-oe{fill:none;stroke:var(--old);stroke-width:2;stroke-dasharray:5 4}
.t-cn{fill:var(--mut)}
.t-on{fill:var(--old);stroke:var(--surface);stroke-width:2}
.t-nn{fill:var(--acc);stroke:var(--surface);stroke-width:2}
.t-rn{fill:var(--surface);stroke:var(--old);stroke-width:2;stroke-dasharray:4 3}
.t-opn{fill:var(--surface);stroke:var(--acc);stroke-width:2}
.t-tag{fill:var(--onacc);font-size:10px;font-weight:700;pointer-events:none}
.t-rtag{fill:var(--ink);font-size:10px;pointer-events:none}
.t-lab{fill:var(--ink);font-size:12.5px;font-weight:600;paint-order:stroke;stroke:var(--surface);stroke-width:3.5px;stroke-linejoin:round}
.t-len{fill:var(--ink2);font-size:10.5px;paint-order:stroke;stroke:var(--surface);stroke-width:3px;stroke-linejoin:round}
.t-start{fill:var(--surface);stroke:var(--ink);stroke-width:2.5}
.rx{border:1px solid var(--line);border-radius:12px;padding:6px 16px}
.rx>div{display:flex;gap:14px;align-items:baseline;padding:8px 0;border-bottom:1px dashed var(--line);flex-wrap:wrap}
.rx>div:last-child{border-bottom:0}
.rxl{flex:none;width:86px;color:var(--ink2);font-size:13px}
code{font:13px/1.5 ui-monospace,Consolas,monospace;background:var(--chip);border:1px solid var(--line);border-radius:6px;padding:2px 8px;word-break:break-all;user-select:all}
ul.srcs li{margin:6px 0}
#tip{position:fixed;z-index:20;max-width:360px;background:var(--ink);color:var(--surface);font-size:12.5px;line-height:1.5;padding:6px 10px;border-radius:8px;pointer-events:none}
#tip .tn{font-weight:700;font-size:13.5px}
#tip .te{font-weight:400;opacity:.78;margin-left:7px}
#tip .tm{opacity:.78;margin:1px 0 5px}
#tip .td{line-height:1.6}
#tip .zc::before{color:inherit;opacity:.6}
[data-g],[data-tip]{cursor:help}
footer{color:var(--ink2);font-size:12.5px;padding:0 0 40px}
@media print{nav.toc,.tools{display:none}section{break-inside:auto;border:0}body{background:#fff}}
"""

JS = r"""
(function(){
  var b=document.body, btns=document.querySelectorAll('.seg button');
  function set(m){b.classList.remove('n-both','n-intl','n-cn');b.classList.add('n-'+m);
    btns.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.m===m?'true':'false')});
    try{localStorage.setItem('poe2names',m)}catch(e){}}
  btns.forEach(function(x){x.addEventListener('click',function(){set(x.dataset.m)})});
  var saved=null;try{saved=localStorage.getItem('poe2names')}catch(e){}
  set(saved||'both');
  var j=document.getElementById('jump');
  j.addEventListener('change',function(){var el=document.getElementById('lv'+j.value);if(el){el.scrollIntoView({block:'center'});}});
  var tip=document.getElementById('tip'),GT=window.GT||{},pin=null;
  function fill(t){var g=t.getAttribute('data-g'),d=g&&GT[g];
    if(d){tip.innerHTML='<div class="tn">'+d[0]+'</div><div class="tm">'+d[1]+'</div><div class="td">'+d[2]+'</div>'}
    else{tip.textContent=t.getAttribute('data-tip')||''}}
  function place(x,y){tip.hidden=false;var w=tip.offsetWidth,h=tip.offsetHeight;
    var nx=Math.max(8,Math.min(x+14,window.innerWidth-w-8)),ny=y+18;
    if(ny+h>window.innerHeight-8){ny=Math.max(8,y-h-14)}
    tip.style.left=nx+'px';tip.style.top=ny+'px'}
  function hit(e){return e.target.closest?e.target.closest('[data-g],[data-tip]'):null}
  document.addEventListener('mousemove',function(e){if(pin){return}var t=hit(e);
    if(!t){tip.hidden=true;return}fill(t);place(e.clientX,e.clientY)});
  document.addEventListener('pointerdown',function(e){if(e.pointerType==='mouse'){return}var t=hit(e);
    if(t&&t!==pin){pin=t;fill(t);var r=t.getBoundingClientRect();place(r.left-14,r.bottom-12)}
    else{pin=null;tip.hidden=true}});
  window.addEventListener('scroll',function(){if(pin){pin=null;tip.hidden=true}},{passive:true});
  var hg=(location.hash.match(/^#tip=(.+)$/)||[])[1];
  if(hg){var el=document.querySelector('[data-g="'+decodeURIComponent(hg)+'"]');
    if(el){el.scrollIntoView({block:'center',behavior:'instant'});setTimeout(function(){pin=el;fill(el);var r0=el.getBoundingClientRect();place(r0.left-14,r0.bottom-12)},400)}}
})();
"""

SECTIONS = [
    ('s0', '速览', g_sec1.sec_overview),
    ('s1', '核心机制', g_sec1.sec_mech),
    ('s2', '为什么 28 级才转', g_sec1.sec_2228),
    ('s15', '全期技能与辅助', g_sec4.sec_allgems),
    ('s3', '逐级总表', g_sec1.sec_levels),
    ('s4', '第一章', g_sec2.sec_act1),
    ('s5', '第二章前半', g_sec2.sec_act2),
    ('s6', '第二章后半', g_sec2.sec_act2b),
    ('s7', '28 级转型与技能搭配', g_sec2.sec_switch),
    ('s8', '第三章', g_sec3.sec_act3),
    ('s9', '第四章与间章', g_sec3.sec_act4),
    ('s10', '天赋树', g_sec3.sec_tree),
    ('s11', '装备与做盾', g_sec3.sec_gear),
    ('s12', 'Boss 速查', g_sec3.sec_boss),
    ('s13', '名词对照', g_sec3.sec_glossary),
    ('s14', '校验与来源', g_sec3.sec_verify),
]

body = []
for i, (sid, title, fn) in enumerate(SECTIONS):
    inner = fn()
    body.append('<section id="%s"><h2><span class="n">%02d</span>%s</h2>%s</section>' % (sid, i, title, inner))
html_body = ''.join(body).replace('<svg class="tree"', '<div class="treebox"><svg class="tree"').replace('</svg></figure>', '</svg></figure>')
# close treebox wrappers: tree svgs are the only svgs directly followed by <figcaption>
html_body = html_body.replace('</svg><figcaption>', '</svg></div><figcaption>')
# charts are wrapped in .fig (which ends with </div> before <figcaption>), so only tree svgs matched above

TOC_SHORT = {'s7': '28 级转型与搭配'}
toc = ''.join('<a href="#%s">%s</a>' % (sid, TOC_SHORT.get(sid, t)) for sid, t, _ in SECTIONS)
opts = ''.join('<option value="%d">%d 级</option>' % (i, i) for i in range(1, 55))
today = datetime.date(2026, 12, 12).isoformat()   # date of the 1.0.0 rework; first written 2026-12-06
doc = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       '<meta name="referrer" content="no-referrer"><title>武圣开荒：冰川之刺 28 级转盾墙（PoE2 1.0）</title><style>' + CSS + '</style></head>'
       '<body class="n-both"><header class="top"><div class="wrap"><div class="eyebrow">Path of Exile 2 · 版本 1.0.0 · 整理于 ' + today + '</div>'
       '<h1>武圣开荒：冰川之刺起手，28 级转盾墙 <span class="en">Martial Artist · Glacial Cascade → Shield Wall</span></h1>'
       '<p class="sub">逐级加点、逐图要点、技能连法，名词中英对照；数据经 poe2brain 核对。</p>'
       '<div class="tools"><span>中文名显示<span class="seg" role="group" aria-label="中文名显示">'
       '<button data-m="both" aria-pressed="true">两服都显示</button><button data-m="intl">只看国际服</button><button data-m="cn">只看国服</button></span></span>'
       '<label>跳到等级<select id="jump"><option value="">选择</option>' + opts + '</select></label></div></div></header>'
       '<nav class="toc" aria-label="目录"><div class="wrap">' + toc + '</div></nav>'
       '<main><div class="wrap">' + html_body + '</div></main>'
       '<footer><div class="wrap">非官方整理稿。游戏内容版权归 Grinding Gear Games；思路来自 大K 与 阿良良木夕。</div></footer>'
       '<div id="tip" hidden></div><script>window.GT=' + g_tips.tips_json() + ';</script><script>' + JS + '</script></body></html>')

assert not g_core.MISSING, g_core.MISSING
QA = os.environ.get('QA_DIR')
if QA:
    import re
    head = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="referrer" content="no-referrer"><style>' + CSS +
            '</style></head><body class="n-both"><main><div class="wrap">')
    QA_JS = "(function(){var h=decodeURIComponent(location.hash.slice(1)),m;if((m=h.match(/rows=([0-9]+)-([0-9]+)/))){var r=document.querySelectorAll('tbody tr');for(var i=0;i<r.length;i++){if(i<+m[1]||i>+m[2]){r[i].style.display='none'}}}if((m=h.match(/hover=(.+)$/))){var q=m[1].split('@'),el=document.querySelectorAll(q[0])[+(q[1]||0)];if(el){setTimeout(function(){var c=el.firstElementChild||el,b=el.getBoundingClientRect();c.dispatchEvent(new MouseEvent('mousemove',{bubbles:true,clientX:b.left+b.width/2,clientY:b.top+b.height/2}))},300)}}})();"
    tail = ('</div></main><select id="jump" hidden></select><div id="tip" hidden></div><script>window.GT=' + g_tips.tips_json() +
            ';</script><script>' + JS + '</script><script>' + QA_JS + '</script></body></html>')
    parts = re.split(r'(?=<section id=")', html_body)
    for part in parts:
        m = re.match(r'<section id="(s\d+)"', part)
        if not m:
            continue
        with open(os.path.join(QA, m.group(1) + '.html'), 'w', encoding='utf-8') as f:
            f.write(head + part + tail)
        subs = re.split(r'(?=<h3 id=")', part)
        for j, sp in enumerate(subs[1:]):
            with open(os.path.join(QA, '%s_%d.html' % (m.group(1), j + 1)), 'w', encoding='utf-8') as f:
                f.write(head + '<section>' + sp + ('' if sp.rstrip().endswith('</section>') else '</section>') + tail)
        if m.group(1) == 's10' and '<h4>武器组天赋点' in part:
            with open(os.path.join(QA, 'tree_tail.html'), 'w', encoding='utf-8') as f:
                f.write(head + '<section><h4>武器组天赋点' + part.split('<h4>武器组天赋点', 1)[1] + tail)
        if m.group(1) == 's10':
            for j, tp in enumerate(re.split(r'(?=<h4 id="t\d")', part)[1:]):
                with open(os.path.join(QA, 'tree%d.html' % (j + 1)), 'w', encoding='utf-8') as f:
                    f.write(head + '<section>' + tp.split('<h4>武器组天赋点')[0] + '</section>' + tail)
    sys.exit(0)
IMG = os.environ.get('IMG_DIR')
if IMG:
    # ---- picture edition: one page per section, cut into screenshots by img_run.py (no hover, so the hover texts become an appendix)
    import re
    import json as _json
    IMG_CSS = ('html{overflow:hidden}body{background:var(--surface)}main{padding:0}section{border:0;border-radius:0;margin:0;padding:0 6px 30px}'
               'section>h2{margin-top:14px}'
               '.runhead{display:flex;justify-content:space-between;gap:16px;color:var(--ink2);font-size:12.5px;'
               'border-bottom:1px solid var(--line);padding:14px 6px 8px}'
               '.ititle{padding:16px 6px 2px;border-bottom:1px solid var(--line)}.ititle h1{margin-top:4px}'
               '.part{color:var(--ink2);font-weight:400;font-size:.7em}[data-g],[data-tip]{cursor:auto}details.twin{display:none}'
               'table.ap td:first-child{white-space:nowrap}table.ap td:nth-child(2){color:var(--ink2);font-size:13px;width:270px}'
               # phone edition (narrow window): one column, the level table and the appendix as stacked cards, diagrams scale to the width
               '@media(max-width:860px){.wrap{padding:0 14px}section{padding:0 2px 26px}.runhead{font-size:11.5px;padding:12px 2px 7px}'
               '.ititle{padding:14px 2px 2px}.ititle h1{font-size:23px}'
               'svg.chart,svg.chart.tl,svg.tree{min-width:0}.fig{padding:10px 8px}figcaption{max-width:none}'
               'svg.chart.tl .blab{font-size:21px;transform:translateY(-10px)}svg.chart.tl .bsub{font-size:17.5px}'
               'svg.chart.tl text[text-anchor=middle]{transform:translateY(5px)}'
               'table.lvt{min-width:0}table.lvt,table.lvt tbody,table.lvt tr,table.lvt td,table.ap,table.ap tbody,table.ap tr,table.ap td{display:block}'
               'table.lvt colgroup,table.lvt thead,table.ap thead{display:none}'
               'table.lvt tr{border-bottom:1px solid var(--base);padding:8px 0 10px}table.lvt td{border:0;padding:2px 6px}'
               'table.lvt td.lvn::after{content:" 级";font-size:13px;font-weight:600}table.lvt tr.actrow{padding:0}'
               'table.lvt tr:not(.actrow) td:nth-child(3)::before{content:"加点"}table.lvt tr:not(.actrow) td:nth-child(4)::before{content:"这一级要做的事"}'
               'table.lvt tr:not(.actrow) td:nth-child(n+3)::before{display:block;font-size:12px;letter-spacing:.04em;color:var(--ink2);font-weight:600;margin:4px 0 1px}'
               'table.ap tr{border-bottom:1px solid var(--line);padding:7px 0 8px}table.ap td{border:0;padding:1px 4px}'
               'table.ap td:first-child{white-space:normal}table.ap td:nth-child(2){width:auto}'
               'table.cards,table.cards tbody,table.cards tr,table.cards td{display:block}table.cards thead,table.cards colgroup{display:none}'
               'table.cards tr{border-bottom:1px solid var(--base);padding:8px 0 10px}table.cards td{border:0;padding:2px 6px}'
               'table.cards td:first-child{font-weight:600}'
               'table.cards td[data-h]::before{content:attr(data-h);display:block;font-size:12px;letter-spacing:.04em;color:var(--ink2);font-weight:600;margin:4px 0 1px}'
               '.zoomcap{font-size:12px;color:var(--ink2);font-weight:600;padding:7px 10px 3px;border-top:1px dashed var(--base)}}')
    IMG_JS = r"""
window.addEventListener('load',function(){
  var root=document.documentElement,sec=document.querySelector('main section'),all=[].slice.call(sec.children),h2=all[0],kids=all.slice(1);
  var tb=document.querySelector('.ititle'),units=[];
  function isHead(e){return /^H[2-5]$/.test(e.tagName)||e.classList.contains('actrow')}
  function boxes(){return document.querySelectorAll('.tw,.fig,.treebox')}
  function fit(){
    [].forEach.call(boxes(),function(w){
      if(w.scrollWidth>w.clientWidth+1){var z=w.clientWidth/w.scrollWidth;[].forEach.call(w.children,function(k){k.style.zoom=z})}});
    var left=0;[].forEach.call(boxes(),function(w){if(w.scrollWidth>w.clientWidth+1){left++}});
    return left+(root.scrollWidth>window.innerWidth+1?1:0);
  }
  function split(MAXH){
    units=[];
    kids.forEach(function(k){
      var rows=k.classList.contains('tw')?k.querySelectorAll('tbody>tr'):[];
      if(rows.length>1&&k.getBoundingClientRect().height>MAXH){[].forEach.call(rows,function(r){units.push({el:r,par:k})})}
      else{units.push({el:k,par:null})}
    });
  }
  function show(a,b,idx,n){
    var seen=[];
    units.forEach(function(u,i){var on=(i>=a&&i<b);u.el.style.display=on?'':'none';
      if(u.par){var j=seen.indexOf(u.par);if(j<0){seen.push(u.par);u.par.__on=false}if(on){u.par.__on=true}}});
    seen.forEach(function(k){k.style.display=k.__on?'':'none'});
    if(tb){tb.style.display=idx>0?'none':''}
    var s=h2.querySelector('.part');if(!s){s=document.createElement('span');s.className='part';h2.appendChild(s)}
    s.textContent=n>1?'（'+(idx+1)+' / '+n+'）':'';
  }
  function height(){return Math.ceil(document.querySelector('main').getBoundingClientRect().bottom+window.pageYOffset)}
  function narrow(){
    [].forEach.call(document.querySelectorAll('.tw>table.wide'),function(tb){
      var hs=[].map.call(tb.querySelectorAll('thead th'),function(th){return th.textContent});
      tb.classList.add('cards');
      [].forEach.call(tb.querySelectorAll('tbody>tr'),function(tr){[].forEach.call(tr.children,function(td,i){if(i>0&&hs[i]){td.setAttribute('data-h',hs[i])}})});
    });
    [].forEach.call(document.querySelectorAll('.treebox'),function(box){
      var svg=box.querySelector('svg.tree');if(!svg){return}
      var vb=svg.getAttribute('viewBox').split(/\s+/).map(Number),W=vb[2],H=vb[3],w=Math.round(W*0.6);
      [['左半边放大',0],['右半边放大',W-w]].forEach(function(p){
        var cap=document.createElement('div');cap.className='zoomcap';cap.textContent=p[0];
        var c=svg.cloneNode(true);c.setAttribute('viewBox',p[1]+' 0 '+w+' '+H);c.removeAttribute('aria-label');c.setAttribute('aria-hidden','true');
        box.appendChild(cap);box.appendChild(c);
      });
    });
  }
  if(window.innerWidth<=860){narrow()}
  var over=fit(),q=decodeURIComponent(location.hash.slice(1)),m;
  if((m=q.match(/^measure=([0-9]+),([0-9]+)$/))){
    var MAXH=+m[1],HARD=+m[2],MINH=Math.min(1200,MAXH/4);
    split(MAXH);
    var tops=units.map(function(u){return u.el.getBoundingClientRect().top}),end=sec.getBoundingClientRect().bottom,groups=[],s=0;
    for(var i=1;i<units.length;i++){
      var e2=(i+1<units.length)?tops[i+1]:end;
      if(e2-tops[s]>MAXH){var cut=i;while(cut-1>s&&isHead(units[cut-1].el)){cut--}
        if(cut>s&&!((tops[cut]-tops[s])<MINH&&(e2-tops[s])<=HARD)){groups.push([s,cut]);s=cut}}
    }
    groups.push([s,units.length]);
    var L=groups.length;
    if(L>1&&end-tops[groups[L-1][0]]<MINH&&end-tops[groups[L-2][0]]<=HARD){groups[L-2][1]=groups[L-1][1];groups.pop()}
    var out=[];
    for(var g=0;g<groups.length;g++){show(groups[g][0],groups[g][1],g,groups.length);out.push(groups[g][0]+'-'+groups[g][1]+':'+height())}
    var bad=0,n=0;[].forEach.call(document.images,function(im){n++;if(im.style.display==='none'||!im.naturalWidth){bad++}});
    root.setAttribute('data-bad',bad+'/'+n);
    root.setAttribute('data-over',over);
    root.setAttribute('data-groups',out.join(';'));
  }else if((m=q.match(/^kids=([0-9]+)-([0-9]+)&i=([0-9]+)&n=([0-9]+)&maxh=([0-9]+)$/))){
    split(+m[5]);show(+m[1],+m[2],+m[3],+m[4]);
  }
});
"""
    head_i = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="referrer" content="no-referrer"><style>' + CSS + IMG_CSS +
              '</style></head><body class="n-both"><main><div class="wrap">')
    tail_i = ('</div></main><span class="seg" hidden></span><select id="jump" hidden></select><div id="tip" hidden></div><script>window.GT=' + g_tips.tips_json() +
              ';</script><script>' + JS + '</script><script>' + IMG_JS + '</script></body></html>')

    def appendix():
        tp = g_tips.tips()
        h = ['<section id="s15"><h2><span class="n">15</span>附录：技能与辅助宝石说明</h2>',
             '<p>网页版里把鼠标悬停在技能或辅助宝石上会出现一段介绍。图片版没有悬停，所以全部列在这里。'
             '类型、颜色、需求取自 poe2brain 的数据（版本 1.0.0）；说明文字是按技能说明写的中文概括，不是游戏内原文。</p>']
        for kind, label in (('skill', '主动技能'), ('spirit', '精魂技能'), ('support', '辅助宝石')):
            rows = [(g_core.chip(en), tp[en][1], tp[en][2]) for en, e in g_core.REG.items() if e['kind'] == kind and en in tp]
            if not rows:
                continue
            h.append('<h3>%s（%d 个）</h3>' % (label, len(rows)))
            h.append('<div class="tw"><table class="ap"><thead><tr><th>名称</th><th>类型与需求</th><th>说明</th></tr></thead><tbody>'
                     + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows) + '</tbody></table></div>')
        rows = [(g_core.chip(en), g_core.esc(g_core.asc_tip(en))) for en in g_core._ASC_TEXT if g_core.asc_tip(en) and en in g_core.REG]
        if rows:
            h.append('<h3>武圣升华（%d 个）</h3>' % len(rows))
            h.append('<div class="tw"><table class="ap"><thead><tr><th>名称</th><th>说明</th></tr></thead><tbody>'
                     + ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in rows) + '</tbody></table></div>')
        h.append('</section>')
        return ''.join(h)

    secs = {}
    for part in re.split(r'(?=<section id=")', html_body):
        m = re.match(r'<section id="(s\d+)"', part)
        if m:
            secs[m.group(1)] = part
    # sentences that only make sense on the web page (hover, page controls) are reworded for the pictures
    WEB_ONLY = (('点文件名就能下载：', '在网页版攻略（semkilljaeden.github.io/POE2）里点文件名就能下载：'),
                ('页面顶部可以切换只看其中一种。鼠标停在技能、辅助宝石和升华天赋的名字上会显示介绍。', '技能、辅助宝石和升华天赋的介绍见最后的附录。'),
                ('鼠标悬停在技能和辅助宝石上出现的介绍：', '附录里技能和辅助宝石的介绍：'),
                ('离线打开本页时图标不显示，文字不受影响', '网页版离线打开时图标不显示，文字不受影响'))
    body_i = html_body
    for a, b in WEB_ONLY:
        assert body_i.count(a) == 1, a
        body_i = body_i.replace(a, b)
    secs = {}
    for part in re.split(r'(?=<section id=")', body_i):
        m = re.match(r'<section id="(s\d+)"', part)
        if m:
            secs[m.group(1)] = part
    pages = [(title, secs[sid]) for sid, title, _ in SECTIONS] + [('附录_技能与辅助宝石说明', appendix())]
    title_block = ('<div class="ititle"><div class="eyebrow">Path of Exile 2 · 版本 1.0.0 · 整理于 ' + today + '</div>'
                   '<h1>武圣开荒：冰川之刺起手，28 级转盾墙 <span class="en">Martial Artist · Glacial Cascade → Shield Wall</span></h1>'
                   '<p class="sub">逐级加点、逐图要点、技能连法，名词中英对照；数据经 poe2brain 核对。'
                   '图片版按章节分成 %d 部分；网页版里鼠标悬停才出现的技能和辅助宝石说明，汇总在最后的附录里。</p></div>' % len(pages))
    manifest = []
    for i, (title, part) in enumerate(pages):
        run = ('<div class="runhead"><span>武圣开荒：冰川之刺起手，28 级转盾墙 · Path of Exile 2 版本 1.0.0</span>'
               '<span>第 %d / %d 部分</span></div>' % (i + 1, len(pages)))
        fn = 'p%02d.html' % i
        with open(os.path.join(IMG, fn), 'w', encoding='utf-8', newline='\n') as f:
            f.write((head_i + run + (title_block if i == 0 else '') + part + tail_i).replace(' loading="lazy"', ''))
        manifest.append({'file': fn, 'no': i, 'title': title})
    with open(os.path.join(IMG, 'manifest.json'), 'w', encoding='utf-8') as f:
        _json.dump(manifest, f, ensure_ascii=False)
    print('picture pages:', len(pages), '->', IMG)
    sys.exit(0)
for out in sys.argv[2:]:
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write(doc)
    print('wrote', out, len(doc))
print('chips ok; imgs:', doc.count('<img '), 'svgs:', doc.count('<svg '))
