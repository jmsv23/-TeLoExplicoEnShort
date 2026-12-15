"""Trivia vertical: tarjetas de concurso con trama Ben-Day, Anton y Archivo."""
import html

CSS = '''
@font-face{font-family:Anton;src:url(assets/fonts/Anton.ttf)}
@font-face{font-family:Archivo;src:url(assets/fonts/Archivo.ttf);font-weight:700 900}
#root{position:absolute;inset:0;overflow:hidden;background:#0E0E12;color:#111;font-family:Archivo,sans-serif;--ink:#0E0E12;--paper:#F4EFE6;--yellow:#FFD400;--red:#E3262E;--green:#1FC46B;--blue:#2D6BFF}
.shot{position:absolute;inset:0;overflow:hidden;opacity:0}.bg{position:absolute;inset:0;background-color:#0E0E12;background-image:radial-gradient(rgba(244,239,230,.34) 1.25px,transparent 1.6px);background-size:12px 12px;background-position:0 0;opacity:1}
.anton{font-family:Anton,sans-serif;text-transform:uppercase;line-height:.94}.archivo{font-family:Archivo,sans-serif;font-weight:800}.card{background:var(--paper);border:7px solid #000;box-shadow:11px 11px 0 #000;border-radius:12px;color:#111}.imgbox{position:absolute;overflow:hidden;border:7px solid #000;background:#222;box-shadow:11px 11px 0 #000;border-radius:12px}.imgbox img{width:100%;height:100%;object-fit:cover}.w{display:inline-block}
.stamp{position:absolute;z-index:24;padding:14px 32px;background:rgba(244,239,230,.94);color:#16864B;border:10px solid currentColor;font:60px Anton,sans-serif;letter-spacing:.05em;transform:rotate(-7deg);box-shadow:8px 8px #000}
'''
JS_HELPERS = '''const tl=gsap.timeline({paused:true}); const E={out:"back.out(1.7)",soft:"power2.out"};
function pop(s,t){tl.fromTo(s,{opacity:0,scale:.72,y:26},{opacity:1,scale:1,y:0,duration:.42,ease:E.out},t)}
function show(s,t){tl.fromTo(s,{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:E.soft},t)}
function countRing(s,t){tl.fromTo(s,{strokeDashoffset:0},{strokeDashoffset:785,duration:5,ease:"none",immediateRender:false},t)}
'''

def esc(s): return html.escape(str(s), quote=True)
def src(i): return AS.img(i)

def r_reto(pid, sh, L):
    """Hook a cuadro cero: l1/l2 (título), img (foto grande), sub («3 preguntas · 5 segundos»)."""
    p=sh['p']; im=src(p['img'])
    l1=str(p.get('l1','¿CUÁNTO SABES DE')); l2=str(p.get('l2','MARVEL?'))
    # Anton is roughly .58em per character; size each line to the 970px title width.
    fs1=min(112,970/(len(l1)*.58)); fs2=min(210,970/(len(l2)*.58))
    title_top=150; image_top=title_top+fs1*.94+fs2*.94+52
    image_height=max(600,1260-image_top)
    h=(f'<div class="bg"></div><div id="{pid}-title" class="anton" style="position:absolute;left:55px;right:55px;top:{title_top}px;text-align:center;color:#F4EFE6;text-shadow:7px 7px #000;line-height:.94">'
       f'<div style="white-space:nowrap;font-size:{fs1:.1f}px">{esc(l1)}</div><div style="white-space:nowrap;color:#FFD400;font-size:{fs2:.1f}px">{esc(l2)}</div></div>'
       f'<div class="imgbox" style="left:60px;top:{image_top:.0f}px;width:960px;height:{image_height:.0f}px"><img id="{pid}-kenburns" src="{im}" style="object-position:{esc(p.get("pos","50% 42%"))};transform:scale(1)"></div>'
       f'<div id="{pid}-sub" class="card archivo" style="position:absolute;left:90px;right:90px;top:1370px;padding:18px 22px;font-size:52px;text-align:center">{esc(p.get("sub","3 preguntas · 5 segundos"))}</div>')
    js=(f'tl.to("#{pid}-kenburns",{{scale:1.13,duration:{L(sh["end"])-L(sh["t"]):.2f},ease:"none",transformOrigin:"50% 50%"}},{L(sh["t"]):.2f});'
        f'pop("#{pid}-sub",{L(sh["t"])+1:.2f});')
    return h,js

def r_intro(pid, sh, L):
    """Intersticial de reglas: img, titulo y sub preparan la pregunta tras el hook."""
    p=sh['p']; im=src(p['img'])
    h=(f'<div class="bg"></div><div class="imgbox" style="left:60px;top:210px;width:960px;height:620px"><img src="{im}" style="object-position:{esc(p.get("pos","50% 42%"))}"></div>'
       f'<div class="anton" style="position:absolute;left:60px;right:60px;top:890px;text-align:center;color:#F4EFE6;font-size:150px;text-shadow:7px 7px #000">{esc(p.get("titulo","UNA PREGUNTA"))}</div>'
       f'<div class="card archivo" style="position:absolute;left:90px;right:90px;top:1100px;padding:22px;font-size:64px;text-align:center">{esc(p.get("sub","5 SEGUNDOS · A / B / C"))}</div>')
    return h,''

def r_pregunta(pid, sh, L):
    """Pregunta completa; n, img (sin respuesta), pos, texto, opciones=[(letra,texto,t)], correcta, cuenta, img_rev/pos_rev, sello, dato/tdato."""
    p=sh['p']; n=int(p.get('n',1)); t0=L(p.get('cuenta',sh['t']+5)); reveal=t0+5
    h='<div class="bg"></div>'
    h+=f'<div style="position:absolute;top:150px;left:60px;display:flex;align-items:center;gap:18px;color:#F4EFE6"><span style="color:#FFD400;font:36px Anton;letter-spacing:5px">'+''.join('●' if i<=n else '○' for i in range(1,4))+'</span><span style="font:800 40px Archivo,sans-serif">'+str(n)+'/3</span></div>'
    im=src(p['img']); pos=esc(p.get('pos','50% 50%'))
    h+=f'<div class="imgbox" style="left:60px;top:210px;width:960px;height:620px"><img src="{im}" style="object-position:{pos}">'
    if p.get('img_rev'):
        h+=f'<img id="{pid}-imgrev" src="{src(p["img_rev"])}" style="position:absolute;inset:0;opacity:0;object-fit:cover;object-position:{esc(p.get("pos_rev","50% 50%"))}">'
    h+='</div>'
    h+=f'<div class="card anton" style="position:absolute;left:60px;right:60px;top:850px;height:170px;padding:14px 22px;font-size:72px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:.94">{esc(p["texto"])}</div>'
    js=''
    for j,(letter,text,tt) in enumerate(p.get('opciones',[])):
        top=1028+j*154; correct=str(letter).upper()==str(p.get('correcta','B')).upper()
        h+=f'<div id="{pid}-o{j}" class="card archivo" style="position:absolute;left:60px;right:60px;top:{top}px;height:130px;padding:14px 24px;font-size:60px;display:flex;align-items:center;gap:24px"><span style="flex:none;background:#2D6BFF;color:white;border-radius:50%;width:96px;height:96px;display:inline-flex;align-items:center;justify-content:center">{esc(letter)}</span>{esc(text)}</div>'
        js+=f'pop("#{pid}-o{j}",{L(tt):.2f});tl.to("#{pid}-o{j}",{{background:"{"#1FC46B" if correct else "#888"}",opacity:{1 if correct else .34},duration:.18}},{reveal:.2f});'
    h+=f'<svg id="{pid}-timer" style="position:absolute;left:390px;top:365px;width:300px;height:300px;opacity:0;transform-origin:center" viewBox="0 0 300 300"><circle cx="150" cy="150" r="126" fill="rgba(14,14,18,.84)" stroke="#F4EFE6" stroke-opacity=".4" stroke-width="22"/><circle id="{pid}-ring" cx="150" cy="150" r="126" fill="none" stroke="#FFD400" stroke-width="24" stroke-linecap="round" stroke-dasharray="785" stroke-dashoffset="0" transform="rotate(-90 150 150)"/></svg>'
    h+=f'<div id="{pid}-num" class="anton" style="position:absolute;left:390px;top:430px;width:300px;text-align:center;font-size:180px;line-height:1;color:#FFD400;opacity:0">5</div>'
    # Aparece únicamente al entrar en la pausa; la animación ocupa el intervalo exacto de cinco segundos.
    js+=f'tl.fromTo("#{pid}-timer",{{opacity:0,scale:.68}},{{opacity:1,scale:1,duration:.38,ease:E.out,immediateRender:false}},{t0:.2f});tl.fromTo("#{pid}-num",{{opacity:0,scale:.68}},{{opacity:1,scale:1,duration:.38,ease:E.out,immediateRender:false}},{t0:.2f});countRing("#{pid}-ring",{t0:.2f});'
    for sec in range(5):
        js+=f'tl.set("#{pid}-num",{{textContent:{5-sec},color:"{"#E3262E" if sec>=3 else "#FFD400"}"}},{t0+sec:.2f});'
        SFX.append((p.get('cuenta',sh['t']+5)+sec,'tick',-16))
    js+=f'tl.to("#{pid}-ring",{{stroke:"#E3262E",duration:.01}},{t0+3:.2f});tl.fromTo("#{pid}",{{x:0}},{{x:3,duration:.04,repeat:9,yoyo:true}},{t0+3:.2f});tl.to("#{pid}",{{x:0,duration:.01}},{t0+4:.2f});'
    js+=f'tl.to("#{pid}-flash",{{opacity:.92,duration:.05}},{reveal:.2f});tl.to("#{pid}-flash",{{opacity:0,duration:.2}},{reveal+.05:.2f});'
    if p.get('img_rev'): js+=f'tl.to("#{pid}-imgrev",{{opacity:1,duration:.18}},{reveal:.2f});'
    js+=f'tl.set("#{pid}-timer",{{opacity:0}},{reveal:.2f});tl.set("#{pid}-num",{{opacity:0}},{reveal:.2f});'
    stamp_positions={"abajo-izquierda":(78,610),"abajo-derecha":(600,610),
                     "arriba-izquierda":(78,230),"arriba-derecha":(600,230)}
    stamp_x,stamp_y=stamp_positions.get(p.get("sello_pos","abajo-izquierda"),stamp_positions["abajo-izquierda"])
    h+=f'<div id="{pid}-stamp" class="stamp" style="left:{stamp_x}px;top:{stamp_y}px;opacity:0">{esc(p.get("sello","CONFIRMADO"))}</div>'
    js+=f'pop("#{pid}-stamp",{reveal:.2f});'
    dato=p.get('dato','')
    if dato:
        h+=f'<div id="{pid}-dato" class="card archivo" style="position:absolute;left:60px;right:60px;top:730px;height:90px;padding:14px 18px;font-size:44px;white-space:nowrap;text-align:center;opacity:0">{esc(dato)}</div>'
        dt=L(p['tdato']) if p.get('tdato') is not None else reveal+.22
        js+=f'show("#{pid}-dato",{dt:.2f});'
    SFX.extend([(p.get('cuenta',sh['t']+5)+5,'golpe',-10),(p.get('cuenta',sh['t']+5)+5,'ding',-12),(reveal,'sello',-13)])
    h+=f'<div id="{pid}-flash" style="position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none"></div>'
    return h,js

def r_calificacion(pid, sh, L):
    """Tabla legible 0/3 a 3/3 centrada en zona segura; frases, tbucle, img, l1, l2."""
    p=sh['p']; h='<div class="bg"></div><div id="'+pid+'-score" style="position:absolute;left:60px;right:60px;top:500px;display:flex;flex-direction:column;gap:16px;text-align:center;color:#F4EFE6">'
    h+='<div class="anton" style="font-size:150px;line-height:1;color:#FFD400">TU PUNTAJE</div>'
    phrases=p.get('frases',{}); defaults=["¿Seguro viste las películas?","Fan casual","Casi experto","Fan de verdad"]
    for i in range(4):
        row_height=148 if i==0 else 120
        h+=f'<div class="card archivo" style="box-sizing:border-box;margin:0 auto;width:100%;height:{row_height}px;padding:8px 18px;font-size:56px;line-height:1.02;white-space:normal;overflow-wrap:anywhere;display:flex;align-items:center;justify-content:center;text-align:center">{i}/3 · {esc(phrases.get(str(i),defaults[i]))}</div>'
    h+='<div class="anton" style="font-size:96px;line-height:1;color:#FFD400">COMENTA TU PUNTAJE</div></div>'
    im=src(p.get('img','doom-doomsday'))
    l1=str(p.get('l1','¿CUÁNTO SABES DE')); l2=str(p.get('l2','MARVEL?'))
    fs1=min(112,970/(len(l1)*.58)); fs2=min(210,970/(len(l2)*.58)); image_top=150+fs1*.94+fs2*.94+52; image_height=max(600,1260-image_top)
    h+=f'<div id="{pid}-loop" style="display:none"><div class="bg"></div><div class="anton" style="position:absolute;left:55px;right:55px;top:150px;text-align:center;color:#F4EFE6;text-shadow:7px 7px #000;line-height:.94"><div style="white-space:nowrap;font-size:{fs1:.1f}px">{esc(l1)}</div><div style="white-space:nowrap;color:#FFD400;font-size:{fs2:.1f}px">{esc(l2)}</div></div><div class="imgbox" style="left:60px;top:{image_top:.0f}px;width:960px;height:{image_height:.0f}px"><img src="{im}" style="object-position:50% 42%;transform:scale(1)"></div><div class="card archivo" style="display:none;position:absolute;left:90px;right:90px;top:1370px;padding:18px 22px;font-size:52px;text-align:center">3 preguntas · 5 segundos</div></div>'
    tb=L(p.get('tbucle',sh['end']-0.3)); return h,f'tl.set("#{pid}-score",{{display:"block"}},{L(sh["t"]):.2f});tl.set("#{pid}-loop",{{display:"none"}},{L(sh["t"]):.2f});tl.set("#{pid}-score",{{display:"none"}},{tb:.2f});tl.set("#{pid}-loop",{{display:"block"}},{tb:.2f});'

def trans_js(pid,prev,kind,t):
    d=TRANS[kind]; js=f'tl.set("#{pid}",{{opacity:1}},{t:.3f});'
    if kind=='fundido': js+=f'tl.fromTo("#{pid}",{{opacity:0}},{{opacity:1,duration:{d}}},{t:.3f});'
    if kind=='latigo': js+=f'tl.fromTo("#{pid}",{{x:500,filter:"blur(12px)"}},{{x:0,filter:"blur(0px)",duration:{d},ease:"expo.out"}},{t:.3f});'
    if kind=='crece': js+=f'tl.fromTo("#{pid}",{{scale:.85,opacity:0}},{{scale:1,opacity:1,duration:{d},ease:"back.out(1.5)"}},{t:.3f});'
    if kind=='flash': js+=f'tl.fromTo("#{pid}",{{opacity:0,filter:"brightness(2)"}},{{opacity:1,filter:"brightness(1)",duration:{d}}},{t:.3f});'
    return js
TRANS={"corte":0.0,"latigo":0.42,"crece":0.55,"flash":0.22,"fundido":0.3}
SFX_GAIN={"tick":-17,"golpe":-12,"ding":-12,"whoosh-rapido":-19,"sello":-13}
PICO_ANTES={"whoosh-rapido":-0.18}
MUSICA_DEFAULT={"tema":"trivia-tension.wav","short":{"tema_desde":"final","gain":-16,"fade_in":0.3,"fade_out":1.5}}
BN_DEFAULT=False
INDEX_BG="#0E0E12"
GRANO_CSS=None

def IMG_VF(bn): return "scale='min(1800,iw)':-2,eq=contrast=1.05:saturation=1.05"
def VID_VF(bn): return None

def sfx_de(sh,primero):
    return [] if primero or sh['entrada']=='corte' else [(sh['t'],'whoosh-rapido',-17)]
