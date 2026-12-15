"""Historia en 1 video: narración cronológica escenificada con papel recortado."""
import html
from pathlib import Path

TEMAS = {
    "arena": {"papel":"#f1e3c8","duna":"#d9a35f","oxido":"#9a4f27","sombra":"#2e1c12","noche":"#0f0c0a","acento":"#ff8a1f","acento2":"#4a86e8","veneno":"#c2ce38","texto":"#f4ead8"},
    "noche": {"papel":"#dce5ed","duna":"#657f9b","oxido":"#435b75","sombra":"#1d2a3a","noche":"#101923","acento":"#9fc7e8","acento2":"#c5d4e2","veneno":"#c8d76b","texto":"#f2f6f8"},
}
T = TEMAS["arena"].copy()
_meta = getattr(VIDEO, "meta", {}) or {}
if isinstance(_meta.get("tema"), dict): T.update(_meta["tema"])
else: T.update(TEMAS.get(_meta.get("tema", "arena"), TEMAS["arena"]))
CSS = f'''
@font-face{{font-family:Marcellus;src:url(assets/fonts/Marcellus-Regular.ttf)}}
@font-face{{font-family:Jost;src:url(assets/fonts/Jost.ttf)}}
@font-face{{font-family:Corm;src:url(assets/fonts/CormorantGaramond-Italic.ttf);font-style:italic}}
#root{{position:absolute;inset:0;overflow:hidden;background:var(--noche);color:var(--texto);font-family:Jost,sans-serif;{''.join('--'+k+':'+v+';' for k,v in T.items())}}}
.shot{{position:absolute;inset:0;overflow:hidden;opacity:0}}
.paper{{position:absolute;inset:0;background:var(--papel);overflow:hidden}}
.paper-texture{{position:absolute;inset:0;z-index:4;pointer-events:none;opacity:.33;mix-blend-mode:multiply;background-image:repeating-linear-gradient(87deg,color-mix(in srgb,var(--sombra) 9%,transparent) 0 .7px,transparent .7px 6px),repeating-linear-gradient(2deg,color-mix(in srgb,var(--oxido) 7%,transparent) 0 .55px,transparent .55px 5px),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 180 180'%3E%3Cfilter id='fiber'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.62' numOctaves='3' seed='19' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23fiber)' opacity='.55'/%3E%3C/svg%3E")}}
.cut{{filter:drop-shadow(0px 16px 11px rgba(46,28,18,.48))}}
.paper-composition{{position:absolute;inset:0;width:100%;height:100%;overflow:visible;z-index:1}}
.paper-svg{{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0px 17px 13px rgba(46,28,18,.38))}}
.vig{{position:absolute;inset:0;box-shadow:inset 0 0 140px 18px rgba(30,18,10,.19);pointer-events:none;z-index:10}}
.act-title{{font:154px Marcellus,serif;letter-spacing:.12em;text-transform:uppercase;color:var(--sombra);line-height:1.08;text-shadow:0 3px 0 rgba(255,255,255,.2)}}
.label{{font:600 42px Jost,sans-serif;letter-spacing:.12em;color:var(--oxido);text-transform:uppercase}}
.clip-callout{{position:absolute;z-index:30;left:2%;right:2%;bottom:24%;text-align:center;font:700 96px Jost,sans-serif;line-height:1.02;letter-spacing:.04em;color:var(--papel);text-shadow:0 5px 18px var(--sombra);text-transform:uppercase}}
.vertical-datum{{position:absolute;z-index:30;left:7%;right:7%;top:40%;transform:translateY(-50%);text-align:center;font:700 116px Marcellus,serif;line-height:1.08;letter-spacing:.1em;color:var(--sombra);text-shadow:0 2px 0 rgba(255,255,255,.4)}}
.title{{font:68px Marcellus,serif;letter-spacing:.12em;color:var(--sombra)}}
.quote{{font:italic 58px Corm,serif;color:var(--sombra)}}
.seal{{position:absolute;right:5%;top:6%;z-index:20;padding:14px 27px;background:var(--papel);color:var(--oxido);font:700 30px Jost,sans-serif;letter-spacing:.08em;transform:rotate(2deg);clip-path:polygon(2% 0,98% 3%,100% 92%,4% 100%,0 8%);filter:drop-shadow(4px 8px 6px rgba(46,28,18,.38))}}
.portrait-paper{{position:absolute;z-index:10;right:6%;bottom:7%;width:45%;height:79%;background:var(--papel);clip-path:polygon(3% 1%,24% 0,48% 2%,71% 0,96% 1%,98% 7%,100% 24%,97% 47%,100% 70%,97% 95%,88% 97%,72% 100%,49% 97%,24% 100%,3% 97%,1% 76%,3% 51%,0 26%);filter:drop-shadow(-12px 16px 12px rgba(46,28,18,.58))}}
.photo-cut{{position:absolute;z-index:11;right:8%;bottom:10%;width:41%;height:73%;object-fit:cover;object-position:50% 35%;clip-path:polygon(3% 0,27% 1%,51% 0,75% 2%,97% 0,98% 21%,100% 47%,98% 70%,100% 95%,75% 97%,52% 100%,25% 98%,3% 100%,1% 77%,0 50%,2% 24%);filter:drop-shadow(-7px 10px 8px rgba(46,28,18,.46))}}
.name-block{{position:absolute;left:8%;top:34%;width:40%;z-index:15}}
.name-block .act-title{{font-size:88px;line-height:1.05;max-width:100%;white-space:nowrap}}
.map-label{{font:700 38px Jost,sans-serif;letter-spacing:.1em;fill:var(--sombra)}}
.map-small{{font:700 32px Jost,sans-serif;letter-spacing:.1em;fill:var(--oxido)}}
.media{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:sepia(.12) saturate(.92) contrast(1.04)}}
.kick{{font:700 34px Jost,sans-serif;letter-spacing:.14em;color:var(--papel);text-shadow:0 3px 8px var(--sombra)}}
.scene-caption{{position:absolute;z-index:15;left:7%;bottom:10%;font:700 34px Jost,sans-serif;letter-spacing:.14em;color:var(--papel);text-shadow:0 4px 12px var(--sombra)}}
.scene-line2{{position:absolute;z-index:15;left:7%;bottom:5%;font:700 46px Marcellus,serif;letter-spacing:.1em;color:var(--papel);text-shadow:0 4px 12px var(--sombra)}}
.telon-paper{{position:absolute;left:0;top:0;width:74px;height:100%;z-index:19;opacity:0;background:var(--duna);clip-path:polygon(0 0,100% 0,78% 9%,100% 18%,76% 28%,100% 39%,75% 50%,100% 61%,76% 72%,100% 82%,78% 91%,100% 100%,0 100%);filter:drop-shadow(8px 0 7px rgba(46,28,18,.55));pointer-events:none}}
'''
JS_HELPERS = '''const tl=gsap.timeline({paused:true}); const E={inn:"expo.out",out:"power3.in"}; function show(s,t){tl.fromTo(s,{opacity:0,y:24},{opacity:1,y:0,duration:.65,ease:E.inn},t)} function parallax(s,t,d,n){document.querySelectorAll(s+' [data-capa]').forEach((el,i)=>tl.fromTo(el,{x:0,y:0},{x:(i+1)*n*.2,y:(i+1)*-2,duration:d,ease:"none"},t))} function draw(s,t,d){tl.fromTo(s,{strokeDashoffset:1200},{strokeDashoffset:0,duration:d,ease:"none"},t)}'''
TRANS={"corte":0,"fundido":.48,"deslizar":.7,"zoom":.7,"telon":.9}
def trans_js(pid,prev,kind,t):
    s=f'#{pid}'; d=TRANS.get(kind,0)
    if kind=="telon":
        start="polygon(0 0,0 0,0 20%,0 24%,0 30%,0 38%,0 46%,0 54%,0 62%,0 70%,0 78%,0 84%,0 92%,0 100%,0 100%)"
        end="polygon(0 0,100% 0,100% 20%,98% 24%,100% 30%,98% 38%,100% 46%,98% 54%,100% 62%,98% 70%,100% 78%,98% 84%,100% 92%,100% 100%,0 100%)"
        return f'tl.set("{s}",{{opacity:1}},{t});tl.fromTo("{s}",{{clipPath:"{start}"}},{{clipPath:"{end}",duration:.9,ease:"expo.out"}},{t});tl.fromTo("{s} .telon-paper",{{opacity:1,x:0}},{{opacity:1,x:{W},duration:.9,ease:"expo.out"}},{t});tl.to("{s} .telon-paper",{{opacity:0,duration:.05}},{t+.9});'
    x=80 if kind=="deslizar" else 0; scale=1.12 if kind=="zoom" else 1
    return f'tl.fromTo("{s}",{{opacity:0,x:{x},scale:{scale}}},{{opacity:1,x:0,scale:1,duration:{max(d,.01)},ease:"expo.out"}},{t});'
def _texture(): return '<div class="paper-texture"></div>'
def _paper_bg(pid,sh,L,sol=True):
    t=L(sh['t']); d=max(1,sh['end']-sh['t']); i=html.escape(pid)
    svg=f'''<svg id="{i}-paper" class="paper-composition" viewBox="0 0 1920 1080" preserveAspectRatio="none" aria-hidden="true">
    {'<g data-capa="0"><circle class="cut" cx="1480" cy="230" r="155" fill="var(--duna)"/></g>' if sol else ''}
    <g data-capa="1"><path class="cut" d="M0 655 Q180 580 360 637 T720 620 T1080 645 T1440 604 T1920 640 L1920 1080 L0 1080Z" fill="var(--oxido)"/></g>
    <g data-capa="2"><path class="cut" d="M0 790 Q190 675 390 760 T760 738 T1160 780 T1510 710 T1920 765 L1920 1080 L0 1080Z" fill="var(--duna)"/></g>
    <g data-capa="3"><path class="cut" d="M0 935 Q200 812 430 905 T860 882 T1290 918 T1650 850 T1920 900 L1920 1080 L0 1080Z" fill="var(--papel)"/></g></svg>'''
    return f'<div class="paper"></div>{svg}{_texture()}', f'parallax("#{i}-paper",{t},{d},14);'
def _seal(p): return f'<div class="seal">{html.escape(str(p["sello"]))}</div>' if p.get('sello') else ''
def r_acto(pid,sh,L):
    """Tarjeta de acto compuesta de papeles recortados. Params: num, titulo, sub."""
    p=sh['p']; bg,js=_paper_bg(pid,sh,L)
    h=bg+f'<div id="{pid}-t" style="position:absolute;left:12%;right:12%;top:29%;text-align:center;z-index:14"><div class="label" style="font-size:42px">ACTO {html.escape(str(p.get("num","I")))}</div><div class="act-title">{html.escape(p.get("titulo",""))}</div><div class="quote">{html.escape(p.get("sub",""))}</div></div><div class="vig"></div>{_texture()}'
    return h,js+f'show("#{pid}-t",{L(sh["t"])+.15});'
def r_escena(pid,sh,L):
    """Ilustración SVG teatral por capas con cámara y revelados sincronizados. Params: svg, cam, revela, kick/l1, sello."""
    p=sh['p']; base=Path(ESTILO_DIR)/'preview/ilustraciones'; f=base/(p['svg']+'.svg'); svg=f.read_text() if f.exists() else '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080"><rect width="1920" height="1080" fill="var(--papel)"/></svg>'
    svg=svg.replace('<svg ', '<svg class="paper-svg" width="100%" height="100%" ')
    h=f'<div id="{pid}-svg" style="position:absolute;inset:0">{svg}</div><div class="telon-paper"></div>{_texture()}<div class="vig"></div>'
    t=L(sh['t']); d=max(.4,sh['end']-sh['t']); js=f'parallax("#{pid}-svg",{t},{d},12);'
    for sel,at in p.get('revela',[]): js+=f"tl.fromTo('#{pid}-svg [data-capa=\"{sel}\"]',{{opacity:0,y:40}},{{opacity:1,y:0,duration:.75,ease:'expo.out'}},{L(at)});"
    if p.get('kick'): h+=f'<div class="scene-caption">{html.escape(p["kick"])}</div>'
    if p.get('l1'): h+=f'<div class="scene-line2">{html.escape(p["l1"])}</div>'
    return h+_seal(p),js
def r_clip(pid,sh,L):
    """Clip oficial a pantalla completa con grade cálido. Params: clip, tag."""
    p=sh['p']; src=AS.vid(p['clip']); d=sh['clip_end']-sh['clip_start']
    if p.get('hook'):
        label=f'<div class="clip-callout">{html.escape(p["hook"])}</div>'
    elif V and p.get('tag'):
        label=f'<div class="clip-callout">{html.escape(p["tag"])}</div>'
    elif p.get('tag'):
        label=f'<div class="label" style="position:absolute;left:6%;bottom:8%;z-index:30">{html.escape(p.get("tag",""))}</div>'
    else:
        label=''
    fx = (f' style="filter:sepia(.12) saturate(.92) contrast(1.04) brightness({float(p["brillo"]):.2f})"' if p.get("brillo") else "")
    return f'<video class="media"{fx} src="{src}" data-start="{L(sh["clip_start"])}" data-duration="{d}" muted playsinline></video>'+label,'' 
def r_foto(pid,sh,L):
    """Fotograma oficial a pantalla completa con Ken Burns. Params: img, pos, kb, l1, l2, sello."""
    p=sh['p']; return f'<img class="media" src="{AS.img(p["img"])}" style="object-position:{p.get("pos","50% 50%")}"><div class="vig"></div>{_texture()}'+_seal(p),f'tl.fromTo("#{pid}",{{scale:1}},{{scale:1.035,duration:{sh["end"]-sh["t"]},ease:"none"}},{L(sh["t"])});'
def r_personaje(pid,sh,L):
    """Ficha de personaje con retrato recortado en papel y nombre separado. Params: img, nombre, rol, casa, pos, t_nombre."""
    p=sh['p']; bg,js=_paper_bg(pid,sh,L,sol=False)
    h=bg+f'<div class="name-block"><div class="label">{html.escape(p.get("rol",""))} · {html.escape(p.get("casa",""))}</div><div class="act-title">{html.escape(p["nombre"])}</div></div><div class="portrait-paper"></div><img class="photo-cut" src="{AS.img(p["img"])}" style="object-position:{p.get("pos","50% 35%")}">{_texture()}{_seal(p)}'
    return h,js+f'show("#{pid} .name-block",{L(p.get("t_nombre",sh["t"]+.25))});'
def r_mapa(pid,sh,L):
    """Mapa de papel con dos planetas, ruta punteada trazada y lugares que aparecen con la voz. Params: lugares[(nombre,x,y,t)], ruta[(desde,hasta,t)], titulo."""
    p=sh['p']; bg,js=_paper_bg(pid,sh,L); places=p.get('lugares',[]); route=p.get('ruta',[])
    caladan=html.escape(places[0][0] if len(places)>0 else "CALADAN")
    arrakeen=html.escape(places[1][0] if len(places)>1 else "ARRAKEEN")
    sietch=html.escape(places[2][0] if len(places)>2 else "SIETCH TABR")
    svg=f'''<svg class="paper-svg map-sheet" viewBox="0 0 1920 1080"><defs><filter id="roughshadow"><feDropShadow dx="0" dy="18" stdDeviation="12" flood-color="var(--sombra)" flood-opacity=".45"/></filter></defs>
    <path d="M110 130 L1795 112 L1810 950 L1710 970 L1700 940 L1550 968 L1400 942 L1200 970 L1040 945 L850 968 L690 942 L520 966 L360 940 L110 960 L124 765 L100 590 L124 420Z" fill="var(--papel)" stroke="var(--duna)" stroke-width="18" filter="url(#roughshadow)"/>
    <text x="190" y="225" class="map-label">{html.escape(p.get("titulo","CALADAN → ARRAKIS"))}</text>
    <circle cx="365" cy="560" r="170" fill="var(--acento2)" stroke="var(--oxido)" stroke-width="16" class="cut"/><path d="M225 550 Q300 470 365 540 T500 530 M240 620 Q330 560 430 630" fill="none" stroke="var(--papel)" stroke-width="26"/>
    <text x="270" y="795" class="map-label">{caladan}</text>
    <circle cx="1325" cy="560" r="260" fill="var(--duna)" stroke="var(--oxido)" stroke-width="18" class="cut"/>
    <path d="M1090 545 Q1190 435 1310 540 T1560 500 M1100 640 Q1230 525 1370 635 T1550 610 M1140 720 Q1260 630 1450 710" fill="none" stroke="var(--papel)" stroke-width="26"/>
    <text x="1210" y="900" class="map-label">ARRAKIS</text>
    <path d="M525 550 C700 360 920 350 1080 505" fill="none" stroke="var(--acento2)" stroke-width="12" stroke-dasharray="1200" stroke-dashoffset="1200" pathLength="1200" class="journey-trace"/>
    <path d="M525 550 C700 360 920 350 1080 505" fill="none" stroke="var(--acento2)" stroke-width="12" stroke-dasharray="20 19" opacity="0" class="journey-dots"/>
    <path d="M1170 520 Q1290 430 1430 500" fill="none" stroke="var(--oxido)" stroke-width="10" stroke-dasharray="1000" stroke-dashoffset="1000" pathLength="1000" class="route-trace"/>
    <path d="M1170 520 Q1290 430 1430 500" fill="none" stroke="var(--oxido)" stroke-width="10" stroke-dasharray="17 15" opacity="0" class="route-dots"/>
    <circle cx="1182" cy="516" r="20" fill="var(--sombra)" opacity="0" class="loc-arrakeen"/><circle cx="1430" cy="500" r="20" fill="var(--sombra)" opacity="0" class="loc-sietch"/>
    <text x="1200" y="390" class="map-small loc-arrakeen" opacity="0">{arrakeen}</text><text x="1380" y="440" class="map-small loc-sietch" opacity="0">{sietch}</text>
    <text x="695" y="430" class="map-small" fill="var(--acento2)">VIAJE</text></svg>'''
    h=bg+svg+_texture()+_seal(p); t=L(sh['t']); d=max(.5,sh['end']-sh['t'])
    if route: journey_at=L(route[0][2]); local_at=L(route[1][2]) if len(route)>1 else journey_at+d*.5
    else: journey_at=t+.2; local_at=t+d*.48
    js+=f'draw("#{pid} .journey-trace",{max(t,journey_at):.3f},{min(1.5,d*.28):.3f});tl.to("#{pid} .journey-dots",{{opacity:1,duration:.12}},{max(t,journey_at)+min(1.5,d*.28):.3f});'
    js+=f'draw("#{pid} .route-trace",{max(t,local_at):.3f},{min(1.5,d*.3):.3f});tl.to("#{pid} .route-dots",{{opacity:1,duration:.12}},{max(t,local_at)+min(1.5,d*.3):.3f});'
    if len(places)>1: js+=f'tl.fromTo("#{pid} .loc-arrakeen",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.42,ease:"expo.out"}},{max(t,L(places[1][3])):.3f});'
    if len(places)>2: js+=f'tl.fromTo("#{pid} .loc-sietch",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.42,ease:"expo.out"}},{max(t,L(places[2][3])):.3f});'
    return h,js
def r_cita(pid,sh,L):
    """Cita destacada sobre escena de papel recortado. Params: texto, autor, sello."""
    p=sh['p']; bg,js=_paper_bg(pid,sh,L); return bg+f'<div class="quote" style="position:absolute;left:12%;top:32%;width:76%;z-index:14">{html.escape(p.get("texto",""))}</div>'+_seal(p)+_texture(),js
def r_dato(pid,sh,L):
    """Dato sellado sobre composición de dunas de papel con sombra. Params: dato, texto, sello."""
    p=sh['p']; bg,js=_paper_bg(pid,sh,L)
    if V:
        h=bg+f'<div class="vertical-datum">{html.escape(str(p.get("dato","")))}</div>'+_seal(p)+_texture()
    else:
        h=bg+f'<div class="dato-copy" style="position:absolute;left:9%;right:9%;top:25%;z-index:30;text-align:center;background:color-mix(in srgb,var(--papel) 84%,transparent);padding:5% 3%;filter:drop-shadow(0 12px 10px rgba(46,28,18,.25));clip-path:polygon(1% 0,99% 2%,100% 97%,2% 100%,0 5%)"><div class="act-title" style="font-size:116px">{html.escape(str(p.get("dato","")))}</div><div class="label" style="font-size:42px;margin-top:24px">{html.escape(p.get("texto",""))}</div></div>'+_seal(p)+_texture()
    return h,js
def r_leccion(pid,sh,L):
    """Pregunta editorial sobre papel recortado y textura de fibra. Params: texto, sello."""
    p=sh['p']; bg,js=_paper_bg(pid,sh,L); return bg+f'<div class="quote" style="position:absolute;left:10%;top:32%;width:80%;z-index:14">{html.escape(p.get("texto",""))}</div>'+_seal(p)+_texture(),js
def r_linea(pid,sh,L):
    """Línea de tiempo sobre papel con hitos legibles. Params: marcas[(texto,t)], titulo."""
    p=sh['p']; bg,js=_paper_bg(pid,sh,L); return bg+f'<div class="title" style="position:absolute;left:8%;top:16%;z-index:14">{html.escape(p.get("titulo","CRONOLOGÍA"))}</div><div class="label" style="position:absolute;left:8%;right:8%;top:53%;border-top:6px dashed var(--oxido);display:flex;justify-content:space-between;z-index:14">'+''.join(f'<span>{html.escape(a)}</span>' for a,t in p.get('marcas',[]))+'</div>'+_texture(),js
TRANSICIONES=TRANS
BN_DEFAULT=False
IMG_VF=lambda bn: "scale='min(2400,iw)':-2,eq=contrast=1.04:saturation=0.96:brightness=0.01"
VID_VF=lambda bn: ("crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920,eq=contrast=1.05:saturation=0.98" if V else "eq=contrast=1.05:saturation=0.98")
INDEX_BG=T['noche']
GRANO_CSS=None
SFX_GAIN={"whoosh":-21,"papel":-18,"viento-arena":-22,"golpe":-14}
PICO_ANTES={"whoosh":-.18}
def sfx_de(sh, primero):
    ev=[]
    if not primero and sh.get('entrada') in ('deslizar','telon','zoom'): ev.append((sh['t'],'papel' if sh.get('entrada')=='telon' else 'whoosh',-16))
    if sh['tipo']=='escena' and sh['p'].get('sello'): ev.append((sh['t']+.25,'papel',-18))
    return ev
