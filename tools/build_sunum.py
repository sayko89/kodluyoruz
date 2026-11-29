"""Sunumu tek sayfalık, animasyonlu bir web sunumuna çevirir.
Kullanım: python tools/build_sunum.py  ->  site/sunum/index.html
"""
import html, json, os, re, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(R, 'sunum')
OUT = os.path.join(R, 'site', 'sunum')
BLOB = {
    'c6acaf28a0eaba86175aa1a03cadeba0': 'ships', 'dab95ad1aeb02db09a479cd432f164fc': 'sat',
    '10f32a5dc293307de1a8dca2afd2d65b': 'truth', 'e26eac69ee74d8c810118f6cae5dac00': 'g6',
    'be28f794f444615a291f3772f423a060': 'shipcard', '2f9539788924b3f16ca0356571373c7c': 'fisherrole', '4e9390c1bcec38988111dc84747478c6': 'qr-demo',
}
deck = json.load(open(os.path.join(S, 'deck.json'), encoding='utf-8'))
css = open(os.path.join(S, 'deck.css'), encoding='utf-8').read()
fonts = '&'.join(f['href'].split('?', 1)[1].replace('&display=swap', '') for f in deck['faces'].values())
slides = []
for sid in deck['order']:
    s = open(os.path.join(S, 'slides', sid + '.html'), encoding='utf-8').read()
    for k, v in BLOB.items():
        s = s.replace('/_blob/' + k, 'img/' + v + '.png')
    s = re.sub(r'<x-embed style="([^"]*)">(.*?)</x-embed>',
               lambda m: '<iframe class="emb" title="Canlı simülasyon" style="border:0;' + m.group(1) +
               '" srcdoc="' + html.escape(m.group(2)) + '"></iframe>', s, flags=re.S)
    slides.append(s)
tpl = '<template id="T">' + '\n'.join(slides) + '</template>'
page = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(deck['title'])}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>
html,body{{margin:0;height:100%;background:#050d14;overflow:hidden;font-family:'Inter',Arial,sans-serif}}
*{{box-sizing:border-box}}
#stage{{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:0 0;overflow:hidden}}
#stage section{{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden;margin:0}}
#stage aside{{display:none}}
h1,h2,h3,p{{margin:0}}
{css}
#bar{{position:fixed;left:0;right:0;bottom:0;display:flex;align-items:center;gap:10px;padding:10px 16px;color:#B7CCD3;font-size:14px;
 background:linear-gradient(0deg,rgba(5,13,20,.9),rgba(5,13,20,0));opacity:0;transition:opacity .3s}}
body:hover #bar,#bar.on{{opacity:1}}
#bar button,#bar a{{background:#13324A;color:#F3F0E8;border:0;border-radius:8px;padding:8px 12px;font:600 14px Inter,Arial;cursor:pointer;text-decoration:none}}
#bar .sp{{flex:1}}
#prog{{position:fixed;left:0;top:0;height:4px;background:#3CC6B4;transition:width .3s}}
#notes{{position:fixed;left:16px;right:16px;bottom:60px;max-height:35vh;overflow:auto;background:rgba(5,13,20,.92);color:#F3F0E8;
 font-size:18px;line-height:1.5;padding:16px 20px;border-radius:12px;display:none}}
#notes.on{{display:block}}
</style></head><body>
<div id="prog"></div><div id="stage"></div>
<div id="notes"></div>
<div id="bar"><button id="prev" aria-label="Önceki">◀</button><span id="cnt"></span><button id="next" aria-label="Sonraki">▶</button>
<span class="sp"></span><button id="nb">Notlar (N)</button><button id="fs">Tam ekran (F)</button>
<a href="../" target="_blank" rel="noopener">Canlı demo ↗</a></div>
{tpl}
<script>
const T=document.getElementById('T').content,N=T.querySelectorAll('section').length,st=document.getElementById('stage');
let i=Math.max(0,Math.min(N-1,(parseInt(location.hash.slice(1))||1)-1));
function fit(){{const k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform=`scale(${{k}}) translate(-50%,-50%)`}}
function count(el){{const t=el.textContent.trim();if(!/^\\d+$/.test(t))return;const n=+t,t0=performance.now();
 (function f(now){{const p=Math.min(1,(now-t0)/1400),e=1-Math.pow(1-p,3);el.textContent=Math.round(n*e);if(p<1)requestAnimationFrame(f)}})(t0)}}
function show(){{const s=T.querySelectorAll('section')[i].cloneNode(true);st.replaceChildren(s);
 s.querySelectorAll('.n').forEach(count);
 const a=s.querySelector('aside');document.getElementById('notes').textContent=a?a.textContent:'';
 document.getElementById('cnt').textContent=(i+1)+' / '+N;document.getElementById('prog').style.width=((i+1)/N*100)+'%';
 history.replaceState(null,'','#'+(i+1))}}
function go(d){{const j=Math.max(0,Math.min(N-1,i+d));if(j!==i){{i=j;show()}}}}
addEventListener('keydown',e=>{{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){{e.preventDefault();go(1)}}
 else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){{e.preventDefault();go(-1)}}
 else if(e.key==='Home'){{i=0;show()}}else if(e.key==='End'){{i=N-1;show()}}
 else if(e.key==='f'||e.key==='F')fsT();else if(e.key==='n'||e.key==='N')document.getElementById('notes').classList.toggle('on')}});
function fsT(){{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>{{}})}}
st.addEventListener('click',e=>{{if(e.target.closest('a'))return;go(e.clientX>innerWidth/3?1:-1)}});
let x0=null;addEventListener('touchstart',e=>x0=e.touches[0].clientX,{{passive:true}});
addEventListener('touchend',e=>{{if(x0==null)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)go(dx<0?1:-1);x0=null}});
document.getElementById('prev').onclick=()=>go(-1);document.getElementById('next').onclick=()=>go(1);
document.getElementById('nb').onclick=()=>document.getElementById('notes').classList.toggle('on');
document.getElementById('fs').onclick=fsT;
addEventListener('resize',fit);fit();show();
</script></body></html>'''
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
for f in os.listdir(os.path.join(S, 'img')):
    shutil.copy(os.path.join(S, 'img', f), os.path.join(OUT, 'img', f))
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
print('site/sunum/index.html', len(page.encode()) // 1024, 'KB,', len(slides), 'slayt')
