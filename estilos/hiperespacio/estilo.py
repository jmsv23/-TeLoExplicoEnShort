"""Estilo «Hiperespacio» — plugin del motor (contrato: estilos/CONTRATO.md).

Variante espacial de «Esmoquin» (estilos/bond): mismo motor de planos y la misma elegancia, con campo de estrellas,
HUD de cabina, salto a hiperespacio y acento ámbar de propulsor. Para ciencia ficción y ópera espacial.
El motor inyecta antes de usarlo: W, H, V (vertical), AS (assets), esc, wspan, norm, HF, A_IMG, A_CUT, PIEZA, SFX,
ESTILO_DIR, VIDEO.
"""
import html, json, random, re, subprocess, sys  # noqa: F401
from pathlib import Path  # noqa: F401

CSS = """
@font-face{font-family:Jost;src:url(assets/fonts/Jost.ttf);font-weight:100 900}
@font-face{font-family:Corm;src:url(assets/fonts/CormorantGaramond.ttf);font-weight:300 700}
@font-face{font-family:Corm;src:url(assets/fonts/CormorantGaramond-Italic.ttf);font-weight:300 700;font-style:italic}
@font-face{font-family:JBMono;src:url(assets/fonts/JetBrainsMono.ttf);font-weight:100 900}
#root{position:absolute;inset:0;overflow:hidden;background:#05060b;color:#ece6da;font-family:Jost,sans-serif;
  --negro:#05060b;--carbon:#0c1019;--linea:#1f2636;--oro:#e8a13a;--oro-claro:#ffd08a;--holo:#6fb6ff;--holo-claro:#bfe0ff;
  --marfil:#ece6da;--gris:#8a93a6;--rojo:#d6333a}
.shot{position:absolute;inset:0;overflow:hidden;opacity:0}
.fill{position:absolute;inset:0}
.world{background:radial-gradient(ellipse at 50% 45%,#0e1422 0%,#05060b 72%)}
.neb{position:absolute;border-radius:50%;filter:blur(40px)}
.stars{position:absolute;left:0;top:0;width:1px;height:1px;border-radius:50%;background:transparent}
.ring{position:absolute;left:50%;top:50%;border-radius:50%}
.kick{font-family:JBMono,monospace;font-size:28px;letter-spacing:.42em;color:var(--holo);text-transform:uppercase}
.tag{font-family:JBMono,monospace;font-size:28px;letter-spacing:.24em;color:var(--gris);text-transform:uppercase}
.rule{height:1px;background:linear-gradient(90deg,transparent,var(--holo),transparent)}
.gold{background:linear-gradient(100deg,#b8641c 0%,#ffcf8a 30%,#b8641c 45%,#fff4e0 50%,#b8641c 55%,#ffcf8a 70%,#b8641c 100%);
  background-size:300% 100%;background-position:100% 0;-webkit-background-clip:text;background-clip:text;color:transparent}
.w{display:inline-block}
.light{font-weight:300}
.ital{font-family:Corm,serif;font-style:italic}
.mono{font-family:JBMono,monospace}
.media{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.kb{position:absolute;inset:-2%}
.shade-b{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,11,.05) 0%,rgba(5,6,11,0) 40%,rgba(5,6,11,.25) 72%,rgba(5,6,11,.55) 100%)}
.shade-l{position:absolute;inset:0;background:linear-gradient(90deg,rgba(5,6,11,.45) 0%,rgba(5,6,11,.15) 40%,rgba(5,6,11,0) 70%)}
.shade-all{position:absolute;inset:0;background:rgba(5,6,11,.45)}
.lb{position:absolute;left:0;right:0;height:64px;background:#000;z-index:5}
.vig{position:absolute;inset:0;box-shadow:inset 0 0 260px 50px rgba(0,0,0,.45);pointer-events:none}
.txt{filter:drop-shadow(0 2px 3px rgba(0,0,0,.5)) drop-shadow(0 4px 20px rgba(0,0,0,.55))}
.txt, .txt *{text-shadow:0 0 3px rgba(0,0,0,.95),0 0 10px rgba(0,0,0,.85),0 0 26px rgba(0,0,0,.6)}
.gold, .gold *, .txt .gold, .txt .gold *{text-shadow:none!important}
.txt .kick{color:var(--holo-claro)}
.frame{position:absolute;--c:rgba(111,182,255,.85);--k:46px;
  background:linear-gradient(var(--c),var(--c)) top left/var(--k) 2px no-repeat,linear-gradient(var(--c),var(--c)) top left/2px var(--k) no-repeat,
  linear-gradient(var(--c),var(--c)) top right/var(--k) 2px no-repeat,linear-gradient(var(--c),var(--c)) top right/2px var(--k) no-repeat,
  linear-gradient(var(--c),var(--c)) bottom left/var(--k) 2px no-repeat,linear-gradient(var(--c),var(--c)) bottom left/2px var(--k) no-repeat,
  linear-gradient(var(--c),var(--c)) bottom right/var(--k) 2px no-repeat,linear-gradient(var(--c),var(--c)) bottom right/2px var(--k) no-repeat;
  border:1px solid rgba(111,182,255,.14)}
.frame.amb{--c:rgba(232,161,58,.9);border-color:rgba(232,161,58,.16)}
.frame.roj{--c:rgba(214,51,58,.9);border-color:rgba(214,51,58,.16)}
.hudlbl{position:absolute;font-family:JBMono,monospace;font-size:28px;letter-spacing:.3em;color:var(--holo);text-transform:uppercase}
.cliptag{position:absolute;left:96px;bottom:104px;font-family:JBMono,monospace;font-size:28px;letter-spacing:.3em;color:var(--holo-claro);
  text-shadow:0 2px 12px #000;z-index:6}
.big{font-weight:600;letter-spacing:.1em;line-height:1}
.card{background:rgba(12,16,25,.55);border:1px solid rgba(111,182,255,.22)}
.flare{position:absolute;left:0;right:0;height:3px;pointer-events:none;z-index:7;
  background:radial-gradient(ellipse at 50% 50%,rgba(255,244,224,1) 0%,rgba(255,207,138,.75) 8%,rgba(111,182,255,.35) 30%,rgba(111,182,255,0) 62%);
  filter:blur(1px)}
.flare-core{position:absolute;width:90px;height:90px;margin:-45px 0 0 -45px;border-radius:50%;left:50%;top:50%;
  background:radial-gradient(circle,rgba(255,244,224,.9) 0%,rgba(255,207,138,.35) 30%,rgba(255,207,138,0) 70%)}
.sello{position:absolute;z-index:8;font-family:JBMono,monospace;font-weight:700;letter-spacing:.3em;padding:12px 24px 12px 20px;
  background:rgba(5,6,11,.7);border:2px solid currentColor;display:flex;align-items:center;gap:16px}
.sello i{display:inline-block;width:14px;height:14px;background:currentColor}
.hx{position:absolute;inset:0;z-index:60;background:radial-gradient(circle at 50% 50%,#0d1830 0%,#03040a 60%);pointer-events:none}
.hx-rays{position:absolute;left:50%;top:50%;width:3000px;height:3000px;margin:-1500px 0 0 -1500px;
  background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(191,224,255,0) 0deg 1.6deg,rgba(191,224,255,.9) 1.6deg 1.8deg,rgba(191,224,255,0) 1.8deg 3.1deg,rgba(255,220,170,.7) 3.1deg 3.2deg);
  -webkit-mask-image:radial-gradient(circle,transparent 0%,transparent 6%,#000 16%,#000 34%,transparent 48%);
  mask-image:radial-gradient(circle,transparent 0%,transparent 6%,#000 16%,#000 34%,transparent 48%)}
.hx-core{position:absolute;left:50%;top:50%;width:700px;height:700px;margin:-350px 0 0 -350px;border-radius:50%;
  background:radial-gradient(circle,rgba(230,244,255,.95) 0%,rgba(111,182,255,.45) 25%,rgba(111,182,255,0) 65%)}
"""


JS_HELPERS = """
const tl = gsap.timeline({ paused: true });
const E = { inn: "expo.out", cam: "power2.inOut", out: "power3.in" };
function words(sel, at, gap) { tl.fromTo(sel, {opacity:0, filter:"blur(8px)"}, {opacity:1, filter:"blur(0px)", duration:0.22, stagger:gap||0.08, ease:"power4.out"}, at); }
function blurIn(sel, at, d) { tl.fromTo(sel, {opacity:0, filter:"blur(10px)"}, {opacity:1, filter:"blur(0px)", duration:d||0.35, ease:"power4.out"}, at); }
function goldIn(sel, at) {
  tl.fromTo(sel, {clipPath:"inset(0 100% 0 0)", x:-18, filter:"blur(6px)"}, {clipPath:"inset(0 0% 0 0)", x:0, filter:"blur(0px)", duration:0.85, ease:"expo.out"}, at);
  tl.fromTo(sel, {backgroundPosition:"100% 0"}, {backgroundPosition:"0% 0", duration:1.2, ease:"power2.inOut"}, at + 0.6);
}
function flare(sel, at) {
  tl.fromTo(sel, {opacity:0, scaleX:0.1}, {opacity:1, scaleX:1, duration:0.5, ease:"expo.out"}, at);
  tl.to(sel, {opacity:0, scaleX:1.2, duration:0.7, ease:"power2.in"}, at + 0.55);
}
function rise(sel, at, d) { tl.fromTo(sel, {opacity:0, y:18}, {opacity:1, y:0, duration:d||0.55, ease:"expo.out"}, at); }
function count(sel, to, at, d) { tl.fromTo(sel, {textContent:0}, {textContent:to, duration:d||0.9, snap:{textContent:1}, ease:"power2.out"}, at); }
function rule(sel, at, origin) { tl.fromTo(sel, {scaleX:0, transformOrigin:origin||"center"}, {scaleX:1, duration:0.8, ease:"expo.out"}, at); }
function kb(sel, at, d, dir) {
  const m = {in:[1.0,1.08,0,0], out:[1.08,1.0,0,0], l:[1.06,1.06,30,-30], r:[1.06,1.06,-30,30], up:[1.05,1.09,0,0]}[dir||"in"];
  tl.fromTo(sel, {scale:m[0], x:m[2]}, {scale:m[1], x:m[3], duration:d, ease:"power1.inOut"}, at);
}
function orbit(sel, at, d, deg) { tl.fromTo(sel, {rotation:0}, {rotation:deg, duration:d, ease:"none"}, at); }
function stamp(sel, at) { tl.fromTo(sel, {opacity:0, scale:1.6, filter:"blur(6px)"}, {opacity:1, scale:1, filter:"blur(0px)", duration:0.32, ease:"power4.out"}, at); }
function hud(sel, at) {
  tl.fromTo(sel, {opacity:0, clipPath:"inset(0 100% 0 0)"}, {opacity:1, clipPath:"inset(0 0% 0 0)", duration:0.45, ease:"expo.out"}, at);
}
"""


# ------------------------------------------------------------------ fondo: estrellas, nebulosa y retícula
def _capa_estrellas(seed, n, tam, alfa):
    rnd = random.Random(seed)
    ancho = W + 600
    pts = []
    for _ in range(n):
        x, y = rnd.randint(0, ancho), rnd.randint(0, H)
        a = alfa * rnd.uniform(0.45, 1.0)
        col = rnd.choice(["236,240,255", "236,240,255", "191,224,255", "255,226,190"])
        pts.append(f"{x}px {y}px 0 {tam / 2:.1f}px rgba({col},{a:.2f})")
    return ",".join(pts)


_CAPAS = None


def _capas():
    global _CAPAS
    if _CAPAS is None:
        k = 1.0 if not V else 1.25
        _CAPAS = [(_capa_estrellas(11, int(260 * k), 1.2, .55), 60), (_capa_estrellas(23, int(110 * k), 2.0, .75), 140),
                  (_capa_estrellas(37, int(28 * k), 3.2, .95), 260)]
    return _CAPAS


def world_bg(pid, L, sh, rings=True):
    """Campo de estrellas en 3 capas con paralaje, nebulosa ámbar/azul que deriva y (opcional) retícula de HUD que gira."""
    d = sh["end"] - sh["t"]
    t0 = L(sh["t"])
    h = '<div class="fill world"></div>'
    h += (f'<div id="{pid}-nb1" class="neb" style="width:{W * .55:.0f}px;height:{H * .6:.0f}px;left:{W * .08:.0f}px;top:{H * .18:.0f}px;'
          f'background:radial-gradient(closest-side,rgba(111,182,255,.13),rgba(111,182,255,0))"></div>'
          f'<div id="{pid}-nb2" class="neb" style="width:{W * .5:.0f}px;height:{H * .55:.0f}px;left:{W * .45:.0f}px;top:{H * .3:.0f}px;'
          f'background:radial-gradient(closest-side,rgba(232,161,58,.10),rgba(232,161,58,0))"></div>')
    js = (f'tl.fromTo("#{pid}-nb1",{{x:-80}},{{x:120,duration:{d:.2f},ease:"power1.inOut"}},{t0:.2f});'
          f'tl.fromTo("#{pid}-nb2",{{x:90}},{{x:-110,duration:{d:.2f},ease:"power1.inOut"}},{t0:.2f});')
    for j, (sombras, vel) in enumerate(_capas()):
        h += f'<div id="{pid}-st{j}" class="stars" style="box-shadow:{sombras}"></div>'
        js += f'tl.fromTo("#{pid}-st{j}",{{x:0}},{{x:{-vel * d / 6:.0f},duration:{d:.2f},ease:"none"}},{t0:.2f});'
    if rings:
        s1, s2 = (0.40, 0.56) if not V else (0.78, 1.05)
        a, b = W * s1, W * s2
        h += (f'<div id="{pid}-r1" class="ring" style="width:{a:.0f}px;height:{a:.0f}px;margin:-{a / 2:.0f}px 0 0 -{a / 2:.0f}px;'
              f'border:1.5px dashed rgba(111,182,255,.28)"></div>'
              f'<div id="{pid}-r2" class="ring" style="width:{b:.0f}px;height:{b:.0f}px;margin:-{b / 2:.0f}px 0 0 -{b / 2:.0f}px;'
              f'border:1px solid rgba(111,182,255,.12)"></div>')
        for ang in (0, 90, 180, 270):
            h += (f'<div class="ring" style="width:2px;height:34px;margin:-{b / 2 + 17:.0f}px 0 0 -1px;background:rgba(111,182,255,.5);'
                  f'transform:rotate({ang}deg);transform-origin:1px {b / 2 + 17:.0f}px"></div>')
        js += f'orbit("#{pid}-r1",{t0:.2f},{d:.2f},{d * 3:.1f});'
    return h, js


def _flare(pid, sufijo, top):
    return (f'<div id="{pid}-fl{sufijo}" class="flare" style="top:{top:.0f}px;opacity:0"><div class="flare-core"></div></div>')


# ------------------------------------------------------------------ planos
def r_clip(pid, sh, L):
    """Escena con sonido a color, pantalla completa, con letterbox; leve empuje de cámara. Params: clip, tag."""
    p = sh["p"]
    src = AS.vid(p["clip"])
    d = sh["clip_end"] - sh["clip_start"]
    h = (f'<div id="{pid}-kb" class="kb" style="inset:0"><video id="{pid}-v" class="clip media" data-start="{L(sh["clip_start"]):.3f}" '
         f'data-duration="{d:.3f}" src="{src}" muted playsinline></video></div>'
         f'<div class="lb" style="top:0"></div><div class="lb" style="bottom:0"></div><div class="vig"></div>')
    js = f'tl.fromTo("#{pid}-kb",{{scale:1.0}},{{scale:1.035,duration:{d:.2f},ease:"none"}},{L(sh["clip_start"]):.2f});'
    if p.get("tag"):
        h += f'<div id="{pid}-tag" class="cliptag">{esc(p["tag"])}</div>'
        js += f'hud("#{pid}-tag",{L(sh["clip_start"]) + 0.4:.2f});tl.to("#{pid}-tag",{{opacity:0,duration:0.3}},{L(sh["clip_start"]) + min(d - 0.4, 3.2):.2f});'
    return h, js


def r_foto(pid, sh, L):
    """Foto o b-roll a color (grade frío) a pantalla completa con Ken Burns. Params: img|video, pos, kb, sombra(b|l|no), kick, l1, l2, sub, hud(texto de esquina), sello."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    if p.get("video"):
        media = (f'<video id="{pid}-v" class="clip media" data-start="{L(sh["t"]):.3f}" data-duration="{d + 0.6:.3f}" '
                 f'src="{AS.vid(p["video"], bn=p.get("bn", False))}" muted playsinline></video>')
    else:
        media = f'<img class="media" src="{AS.img(p["img"], bn=p.get("bn"))}" style="object-position:{p.get("pos", "50% 30%")}">'
    h = f'<div id="{pid}-kb" class="kb">{media}</div>'
    h += '<div class="shade-b"></div>' if p.get("sombra", "b") == "b" else ('<div class="shade-l"></div>' if p.get("sombra") == "l" else "")
    h += '<div class="vig"></div>'
    js = f'kb("#{pid}-kb",{L(sh["t"]):.2f},{d + 0.6:.2f},"{p.get("kb", "in")}");'
    if p.get("hud"):
        m = 70 if not V else 60
        h += (f'<div id="{pid}-hf" class="frame" style="left:{m}px;top:{m}px;right:{m}px;bottom:{m}px;opacity:0"></div>'
              f'<div id="{pid}-hl" class="hudlbl" style="left:{m + 30}px;top:{m + 24}px">{esc(p["hud"])}</div>')
        js += (f'tl.fromTo("#{pid}-hf",{{opacity:0,scale:1.03}},{{opacity:1,scale:1,duration:0.8,ease:E.inn}},{L(sh["t"]) + 0.15:.2f});'
               f'hud("#{pid}-hl",{L(sh["t"]) + 0.35:.2f});')
    x0, yb = (96, 150) if not V else (90, 760)
    if p.get("kick") or p.get("l1") or p.get("l2"):
        h += f'<div class="txt" style="position:absolute;left:{x0}px;bottom:{yb}px;right:{x0 if not V else 190}px">'
        if p.get("kick"):
            h += f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>'
            js += f'hud("#{pid}-k",{L(p.get("tk", sh["t"] + 0.3)):.2f});'
        if p.get("l1"):
            fs = p.get("fs1", 96 if not V else 104)
            h += f'<div id="{pid}-l1" class="light" style="font-size:{fs}px;letter-spacing:.06em;line-height:1.05;margin-top:18px">{wspan(p["l1"])}</div>'
            js += f'words("#{pid}-l1 .w",{L(p.get("t1", sh["t"] + 0.4)):.2f});'
        if p.get("l2"):
            fs = p.get("fs2", 128 if not V else 132)
            h += f'<div id="{pid}-l2" class="gold big" style="font-size:{fs}px;display:inline-block">{esc(p["l2"])}</div>'
            js += f'goldIn("#{pid}-l2",{L(p.get("t2", sh["t"] + 0.6)):.2f});'
        if p.get("sub"):
            h += f'<div id="{pid}-s" class="ital" style="font-size:{56 if not V else 64}px;margin-top:18px">{esc(p["sub"])}</div>'
            js += f'blurIn("#{pid}-s",{L(p.get("ts", sh["t"] + 0.9)):.2f});'
        h += "</div>"
    return h, js


def r_titulo(pid, sh, L):
    """Campo de estrellas con retícula + título cinético; l2 en ámbar con destello anamórfico. Params: kick, l1, l2, sub, fs1, fs2, t1, t2, ts."""
    p = sh["p"]
    bg, js = world_bg(pid, L, sh)
    f1, f2 = (140, 180) if not V else (118, 150)
    h = bg + f'<div class="fill txt" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:{"0 80px" if not V else "0 180px 0 90px"}">'
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>'
        js += f'hud("#{pid}-k",{L(p.get("tk", sh["t"] + 0.15)):.2f});'
    if p.get("l1"):
        h += f'<div id="{pid}-l1" class="light" style="font-size:{p.get("fs1", f1)}px;letter-spacing:.12em;line-height:1.05;margin-top:30px">{wspan(p["l1"])}</div>'
        js += f'words("#{pid}-l1 .w",{L(p.get("t1", sh["t"] + 0.3)):.2f},0.09);'
    if p.get("l2"):
        h += f'<div id="{pid}-l2" class="gold big" style="font-size:{p.get("fs2", f2)}px;letter-spacing:.14em;line-height:1.08">{esc(p["l2"])}</div>'
        js += f'goldIn("#{pid}-l2",{L(p.get("t2", sh["t"] + 0.6)):.2f});'
    if p.get("sub"):
        h += f'<div id="{pid}-r" class="rule" style="width:{min(900, W - 200)}px;margin:38px 0 28px"></div>'
        h += f'<div id="{pid}-s" class="ital" style="font-size:{58 if not V else 66}px">{esc(p["sub"])}</div>'
        js += f'rule("#{pid}-r",{L(p.get("ts", sh["t"] + 1.0)) - 0.1:.2f});blurIn("#{pid}-s",{L(p.get("ts", sh["t"] + 1.0)):.2f});'
    h += "</div>"
    if p.get("l2"):
        h += _flare(pid, "t", H / 2 + (40 if p.get("l1") else 0))
        js += f'flare("#{pid}-flt",{L(p.get("t2", sh["t"] + 0.6)) + 0.35:.2f});'
    h += "<div class='vig'></div>"
    return h, js


def r_ficha(pid, sh, L):
    """Ficha de personaje en marco HUD: foto/b-roll a color, nombre (apellido en ámbar), cifras que cuentan y barra opcional. Params: img|video, kick, nombre, apellido, tn, datos[(etiqueta, valor, t)], recepcion(pct, t), rec_label, rec_izq, rec_der."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    bg, js = world_bg(pid, L, sh, rings=False)
    fx, fy, fw, fh = (140, 150, 640, 780) if not V else (90, 230, 900, 860)
    if p.get("video"):
        media = (f'<video id="{pid}-v" class="clip media" data-start="{L(sh["t"]):.3f}" data-duration="{d + 0.6:.3f}" '
                 f'src="{AS.vid(p["video"], bn=p.get("bn", False))}" muted playsinline></video>')
    else:
        media = f'<img class="media" src="{AS.img(p["img"], bn=p.get("bn"))}" style="object-position:{p.get("pos", "50% 25%")}">'
    h = bg + (f'<div id="{pid}-foto" style="position:absolute;left:{fx}px;top:{fy}px;width:{fw}px;height:{fh}px;overflow:hidden;background:#0c1019">'
              f'<div id="{pid}-kb" class="kb">{media}</div></div>'
              f'<div id="{pid}-marco" class="frame" style="left:{fx - 16}px;top:{fy - 16}px;width:{fw + 32}px;height:{fh + 32}px"></div>'
              f'<div id="{pid}-hl" class="hudlbl" style="left:{fx}px;top:{fy + fh + 34}px">{esc(p.get("hud", "OBJETIVO · IDENTIFICADO"))}</div>')
    t = L(sh["t"])
    js += (f'tl.fromTo("#{pid}-foto",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:0.8,ease:E.inn}},{t + 0.05:.2f});'
           f'tl.fromTo("#{pid}-marco",{{opacity:0,scale:1.06}},{{opacity:1,scale:1,duration:0.9,ease:E.inn}},{t + 0.2:.2f});'
           f'hud("#{pid}-hl",{t + 0.6:.2f});kb("#{pid}-kb",{t:.2f},{d + 0.6:.2f},"up");')
    if not V:
        h += f'<div class="txt" style="position:absolute;left:{fx + fw + 110}px;top:{fy}px;width:{W - fx - fw - 250}px">'
    else:
        h += f'<div class="txt" style="position:absolute;left:90px;top:{fy + fh + 110}px;right:150px">'
    h += f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>'
    js += f'hud("#{pid}-k",{t + 0.25:.2f});'
    h += f'<div id="{pid}-n1" class="light" style="font-size:{p.get("fsn", 112 if not V else 92)}px;letter-spacing:.08em;line-height:1;margin-top:26px">{esc(p["nombre"])}</div>'
    h += f'<div id="{pid}-n2" class="gold big" style="font-size:{p.get("fsa", 150 if not V else 120)}px;display:inline-block">{esc(p["apellido"])}</div>'
    js += f'blurIn("#{pid}-n1",{L(p["tn"]):.2f},0.3);goldIn("#{pid}-n2",{L(p["tn"]) + 0.22:.2f});'
    h += f'<div id="{pid}-r" class="rule" style="margin:36px 0"></div>'
    js += f'rule("#{pid}-r",{L(p["tn"]) + 0.5:.2f},"left center");'
    h += f'<div style="display:grid;grid-template-columns:repeat({len(p.get("datos", [])) or 1},1fr);gap:20px">'
    for j, (lab, val, tv) in enumerate(p.get("datos", [])):
        num = re.match(r"^(\d+)(.*)$", val)
        cuenta = num and not p.get("sin_cuenta", {}).get(j)
        inner = (f'<span id="{pid}-c{j}">{num.group(1)}</span><span style="font-size:32px;color:var(--gris)">{esc(num.group(2))}</span>'
                 if cuenta else esc(val))
        h += f'<div id="{pid}-d{j}"><div class="tag">{esc(lab)}</div><div class="mono" style="font-size:{p.get("fsd", 64)}px;margin-top:6px;color:var(--holo-claro)">{inner}</div></div>'
        js += f'rise("#{pid}-d{j}",{L(tv):.2f});'
        if cuenta:
            js += f'count("#{pid}-c{j}",{num.group(1)},{L(tv):.2f},{0.6 if int(num.group(1)) < 10 else 0.9});'
    h += "</div>"
    if p.get("recepcion") is not None:
        pct, tr = p["recepcion"]
        h += (f'<div id="{pid}-rec" style="margin-top:56px"><div class="tag">{esc(p.get("rec_label", "Recepción"))}</div>'
              f'<div style="height:6px;background:var(--linea);margin-top:16px;position:relative">'
              f'<div id="{pid}-bar" style="position:absolute;left:0;top:0;bottom:0;width:{pct}%;background:{"var(--rojo)" if pct < 50 else "var(--oro)"};'
              f'box-shadow:0 0 14px {"rgba(214,51,58,.7)" if pct < 50 else "rgba(232,161,58,.7)"};transform-origin:left center"></div></div>'
              f'<div style="display:flex;justify-content:space-between;font-family:JBMono,monospace;font-size:28px;color:var(--gris);margin-top:12px">'
              f'<span>{esc(p.get("rec_izq", "RECHAZO"))}</span><span>{esc(p.get("rec_der", "OVACIÓN"))}</span></div></div>')
        js += f'rise("#{pid}-rec",{L(tr):.2f});tl.fromTo("#{pid}-bar",{{scaleX:0}},{{scaleX:1,duration:1.0,ease:E.inn}},{L(tr) + 0.2:.2f});'
    h += "</div><div class='vig'></div>"
    js += f'tl.fromTo("#{pid}-inner",{{x:0}},{{x:-36,duration:{d:.2f},ease:"power1.inOut"}},{t:.2f});'
    return f'<div id="{pid}-inner" class="fill">{h}</div>', js


def r_cita(pid, sh, L):
    """Cita en Cormorant itálica sobre foto oscurecida o estrellas; letterbox. Params: texto, autor, img, pos, fs, tq, ta, gap."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    h, js = "", ""
    if p.get("img"):
        h += f'<div id="{pid}-kb" class="kb"><img class="media" src="{AS.img(p["img"], bn=p.get("bn"))}" style="object-position:{p.get("pos", "50% 30%")}"></div><div class="shade-all"></div>'
        js += f'kb("#{pid}-kb",{L(sh["t"]):.2f},{d + 0.6:.2f},"out");'
    else:
        bg, j2 = world_bg(pid, L, sh, rings=False)
        h += bg
        js += j2
    fs = p.get("fs", 96 if not V else 86)
    h += (f'<div class="fill txt" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:{"0 200px" if not V else "0 180px 0 90px"}">'
          f'<div class="ital" style="color:var(--oro);font-size:240px;line-height:.5;height:100px">“</div>'
          f'<div id="{pid}-q" class="ital" style="font-size:{fs}px;line-height:1.15">{wspan(p["texto"])}</div>'
          f'<div id="{pid}-r" class="rule" style="width:420px;margin:52px 0 26px"></div>'
          f'<div id="{pid}-a" class="kick" style="letter-spacing:.32em">{esc(p["autor"])}</div></div>'
          '<div class="lb" style="top:0"></div><div class="lb" style="bottom:0"></div><div class="vig"></div>')
    js += (f'words("#{pid}-q .w",{L(p.get("tq", sh["t"] + 0.2)):.2f},{p.get("gap", 0.11)});'
           f'rule("#{pid}-r",{L(p.get("ta", sh["t"] + 1.0)):.2f});hud("#{pid}-a",{L(p.get("ta", sh["t"] + 1.0)) + 0.2:.2f});')
    return h, js


def r_dato(pid, sh, L):
    """Cifra grande en ámbar que cuenta + etiqueta, con destello. Opcional: foto de fondo oscurecida. Params: num, pre, suf, kick, label, img, cuenta, tn, tk, tl, fs."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    if p.get("img"):
        h = f'<div id="{pid}-kb" class="kb"><img class="media" src="{AS.img(p["img"], bn=p.get("bn"))}"></div><div class="shade-all"></div>'
        js = f'kb("#{pid}-kb",{L(sh["t"]):.2f},{d + 0.6:.2f},"in");'
    else:
        h, js = world_bg(pid, L, sh)
    pre, num, suf = p.get("pre", ""), p["num"], p.get("suf", "")
    fs = p.get("fs", 300 if not V else 250)
    t = L(p.get("tn", sh["t"] + 0.3))
    h += (f'<div class="fill txt" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:{"0 60px" if not V else "0 180px 0 90px"}">'
          f'<div id="{pid}-k" class="kick">{esc(p.get("kick", ""))}</div>'
          f'<div id="{pid}-n" class="gold" style="font-weight:500;font-size:{fs}px;line-height:1;margin-top:20px;letter-spacing:.02em">'
          f'{esc(pre)}<span id="{pid}-c">{num}</span><span style="font-size:{int(fs * .4)}px">{esc(suf)}</span></div>'
          f'<div id="{pid}-l" class="light" style="font-size:{p.get("fsl", 46 if not V else 52)}px;letter-spacing:.28em;margin-top:28px;text-transform:uppercase">{esc(p.get("label", ""))}</div></div>'
          + _flare(pid, "d", H / 2) + '<div class="vig"></div>')
    js += (f'hud("#{pid}-k",{L(p.get("tk", sh["t"] + 0.25)):.2f});tl.fromTo("#{pid}-n",{{opacity:0,scale:.94}},{{opacity:1,scale:1,duration:0.5,ease:E.inn}},{t:.2f});'
           f'tl.fromTo("#{pid}-n",{{backgroundPosition:"100% 0"}},{{backgroundPosition:"0% 0",duration:1.2,ease:E.cam}},{t + 0.5:.2f});'
           f'flare("#{pid}-fld",{t + 0.15:.2f});blurIn("#{pid}-l",{L(p.get("tl", sh["t"] + 0.9)):.2f});')
    if p.get("cuenta", True) and str(num).isdigit():
        js += f'count("#{pid}-c",{num},{t:.2f},{p.get("dc", 1.0)});'
    return h, js


def r_ranking(pid, sh, L):
    """Ranking de barras horizontales que crecen con su cifra; la destacada en ámbar. Params: kick, titulo, items[(etiqueta, valor, texto_valor, t, destacada)], img (fondo opcional), unidad."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    if p.get("img"):
        h = f'<div id="{pid}-kb" class="kb"><img class="media" src="{AS.img(p["img"], bn=p.get("bn"))}"></div><div class="fill" style="background:rgba(5,6,11,.78)"></div>'
        js = f'kb("#{pid}-kb",{L(sh["t"]):.2f},{d + 0.6:.2f},"in");'
    else:
        h, js = world_bg(pid, L, sh, rings=False)
    items = p["items"]
    mx = max(it[1] for it in items)
    if not V:
        x0, y0, lw, bw, rh = 150, 300, 560, 900, 128
    else:
        x0, y0, lw, bw, rh = 80, 560, 0, 760, 210
    h += '<div class="txt fill">'
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick" style="position:absolute;left:{x0}px;top:{y0 - (190 if not V else 300)}px">{esc(p["kick"])}</div>'
        js += f'hud("#{pid}-k",{L(sh["t"]) + 0.15:.2f});'
    if p.get("titulo"):
        h += (f'<div id="{pid}-ti" class="light" style="position:absolute;left:{x0}px;top:{y0 - (140 if not V else 240)}px;right:{x0}px;'
              f'font-size:{64 if not V else 72}px;letter-spacing:.06em;line-height:1.1">{wspan(p["titulo"])}</div>')
        js += f'words("#{pid}-ti .w",{L(sh["t"]) + 0.3:.2f},0.07);'
    for j, (lab, val, txt, tt, dest) in enumerate(items):
        y = y0 + j * rh
        col = "var(--oro)" if dest else "rgba(111,182,255,.55)"
        glow = "0 0 22px rgba(232,161,58,.75)" if dest else "0 0 10px rgba(111,182,255,.35)"
        w = bw * val / mx
        if not V:
            h += (f'<div id="{pid}-lab{j}" style="position:absolute;left:{x0}px;top:{y}px;width:{lw - 40}px;text-align:right;'
                  f'font-size:{44}px;line-height:{72}px;{"font-weight:600" if dest else "font-weight:300"}">{esc(lab)}</div>')
            bx, by = x0 + lw, y + 18
        else:
            h += (f'<div id="{pid}-lab{j}" style="position:absolute;left:{x0}px;top:{y}px;right:{x0}px;'
                  f'font-size:46px;line-height:1.1;{"font-weight:600" if dest else "font-weight:300"}">{esc(lab)}</div>')
            bx, by = x0, y + 78
        h += (f'<div id="{pid}-bar{j}" style="position:absolute;left:{bx}px;top:{by}px;width:{w:.0f}px;height:36px;background:{col};'
              f'box-shadow:{glow};transform-origin:left center"></div>'
              f'<div id="{pid}-val{j}" class="mono" style="position:absolute;left:{bx + w + 26:.0f}px;top:{by - 14}px;font-size:{52 if dest else 44}px;'
              f'color:{"var(--oro-claro)" if dest else "var(--holo-claro)"}">{esc(txt)}</div>')
        js += (f'blurIn("#{pid}-lab{j}",{L(tt):.2f});'
               f'tl.fromTo("#{pid}-bar{j}",{{scaleX:0}},{{scaleX:1,duration:0.9,ease:E.inn}},{L(tt) + 0.1:.2f});'
               f'tl.fromTo("#{pid}-val{j}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:0.5,ease:E.inn}},{L(tt) + 0.55:.2f});')
    h += "</div><div class='vig'></div>"
    return h, js


def r_linea(pid, sh, L):
    """Línea temporal: la línea se traza y cada marca aparece cuando la voz la nombra; la destacada en ámbar. Params: kick, marcas[(arriba, abajo, t, destacada)], x (posiciones 0-1 opcionales), sub, ts."""
    p = sh["p"]
    bg, js = world_bg(pid, L, sh, rings=False)
    h = bg
    marcas = p["marcas"]
    n = len(marcas)
    xs = p.get("x") or [(j + 0.5) / n for j in range(n)]
    t0 = L(sh["t"])
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick" style="position:absolute;left:0;right:0;top:{150 if not V else 260}px;text-align:center">{esc(p["kick"])}</div>'
        js += f'hud("#{pid}-k",{t0 + 0.1:.2f});'
    if not V:
        y = H // 2 + 20
        h += f'<div id="{pid}-ln" style="position:absolute;left:120px;right:120px;top:{y}px;height:2px;background:linear-gradient(90deg,transparent,var(--holo) 8%,var(--holo) 92%,transparent)"></div>'
        js += f'rule("#{pid}-ln",{t0 + 0.2:.2f},"left center");'
        bw = min(720, (W - 240) / n - 20)  # ancho de cada etiqueta: que no se pisen ni se corten
        for j, (arriba, abajo, tt, dest) in enumerate(marcas):
            x = 120 + (W - 240) * xs[j]
            col = "var(--oro)" if dest else "var(--holo)"
            h += (f'<div id="{pid}-m{j}" style="position:absolute;left:{x - 13:.0f}px;top:{y - 12}px;width:26px;height:26px;border:3px solid {col};'
                  f'background:{"var(--oro)" if dest else "#05060b"};transform:rotate(45deg);box-shadow:0 0 18px {col}"></div>'
                  f'<div id="{pid}-a{j}" class="{"gold big" if dest else "mono"}" style="position:absolute;left:{x - bw / 2:.0f}px;width:{bw:.0f}px;bottom:{H - y + 36}px;line-height:1.1;text-align:center;'
                  f'font-size:{(76 if dest else 56) if n <= 2 else (62 if dest else 48)}px;{"background-position:0 0;" if dest else "color:var(--holo-claro);"}">{esc(arriba)}</div>'
                  f'<div id="{pid}-b{j}" class="txt" style="position:absolute;left:{x - 260:.0f}px;width:520px;top:{y + 52}px;text-align:center;font-size:44px;'
                  f'font-weight:300;line-height:1.2">{esc(abajo)}</div>')
            js += (f'tl.fromTo("#{pid}-m{j}",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.45,ease:E.inn}},{L(tt):.2f});'
                   f'rise("#{pid}-a{j}",{L(tt) + 0.1:.2f});blurIn("#{pid}-b{j}",{L(tt) + 0.3:.2f});')
    else:
        x = 210
        y0, y1 = 470, H - 330
        h += f'<div id="{pid}-ln" style="position:absolute;left:{x}px;top:{y0}px;width:2px;height:{y1 - y0}px;background:linear-gradient(180deg,transparent,var(--holo) 6%,var(--holo) 94%,transparent)"></div>'
        js += f'tl.fromTo("#{pid}-ln",{{scaleY:0,transformOrigin:"center top"}},{{scaleY:1,duration:0.8,ease:E.inn}},{t0 + 0.2:.2f});'
        for j, (arriba, abajo, tt, dest) in enumerate(marcas):
            y = y0 + (y1 - y0) * xs[j]
            col = "var(--oro)" if dest else "var(--holo)"
            h += (f'<div id="{pid}-m{j}" style="position:absolute;left:{x - 13}px;top:{y - 13:.0f}px;width:26px;height:26px;border:3px solid {col};'
                  f'background:{"var(--oro)" if dest else "#05060b"};transform:rotate(45deg);box-shadow:0 0 18px {col}"></div>'
                  f'<div id="{pid}-a{j}" class="{"gold big" if dest else "mono"}" style="position:absolute;left:{x + 60}px;top:{y - 70:.0f}px;'
                  f'font-size:{80 if dest else 60}px;{"background-position:0 0;" if dest else "color:var(--holo-claro);"}">{esc(arriba)}</div>'
                  f'<div id="{pid}-b{j}" class="txt" style="position:absolute;left:{x + 60}px;right:150px;top:{y + 20:.0f}px;font-size:46px;font-weight:300;line-height:1.2">{esc(abajo)}</div>')
            js += (f'tl.fromTo("#{pid}-m{j}",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.45,ease:E.inn}},{L(tt):.2f});'
                   f'rise("#{pid}-a{j}",{L(tt) + 0.1:.2f});blurIn("#{pid}-b{j}",{L(tt) + 0.3:.2f});')
    if p.get("sub"):
        h += f'<div id="{pid}-s" class="ital txt" style="position:absolute;left:0;right:0;bottom:{140 if not V else 170}px;text-align:center;font-size:{56 if not V else 60}px;padding:0 90px">{esc(p["sub"])}</div>'
        js += f'blurIn("#{pid}-s",{L(p.get("ts", sh["t"] + 1.5)):.2f});'
    h += "<div class='vig'></div>"
    return h, js


def r_versus(pid, sh, L):
    """Duelo de fichas HUD: dos fotos con nombre (A en azul, B en ámbar), filas de comparación que aparecen con la voz y VS al centro. Params: a(img, nombre, t), b(img, nombre, t), filas[(etiqueta, valor_a, valor_b, t)], kick, pos_a, pos_b, ganador_t, ganador('a'|'b')."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    bg, js = world_bg(pid, L, sh, rings=False)
    h = bg
    t0 = L(sh["t"])
    if not V:
        pw, ph, py, gap = 620, 470, 110, 200
    else:
        pw, ph, py, gap = 440, 600, 300, 60
    xa = (W - 2 * pw - gap) // 2
    xb = xa + pw + gap
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick" style="position:absolute;left:0;right:0;top:{40 if not V else 170}px;text-align:center">{esc(p["kick"])}</div>'
        js += f'hud("#{pid}-k",{t0 + 0.1:.2f});'
    for j, ((img, nombre, tt), x, cls, kbd) in enumerate([(p["a"], xa, "", "l"), (p["b"], xb, "amb", "r")]):
        pos = p.get("pos_a" if j == 0 else "pos_b", "50% 25%")
        h += (f'<div id="{pid}-f{j}" style="position:absolute;left:{x}px;top:{py}px;width:{pw}px;height:{ph}px;overflow:hidden;background:#0c1019">'
              f'<div id="{pid}-kb{j}" class="kb"><img class="media" src="{AS.img(img, bn=p.get("bn"))}" style="object-position:{pos}"></div>'
              f'<div class="shade-b"></div></div>'
              f'<div id="{pid}-fr{j}" class="frame {cls}" style="left:{x - 14}px;top:{py - 14}px;width:{pw + 28}px;height:{ph + 28}px"></div>'
              f'<div class="txt" style="position:absolute;left:{x}px;width:{pw}px;top:{py + ph - 110}px;text-align:center">'
              f'<div id="{pid}-n{j}" class="big {"gold" if j else ""}" style="display:inline-block;font-size:{p.get("fsn", 76 if not V else 64)}px;'
              f'{"color:var(--holo-claro);" if not j else ""}letter-spacing:.06em">{esc(nombre)}</div></div>')
        clip0 = "inset(0 100% 0 0)" if j == 0 else "inset(0 0 0 100%)"
        js += (f'tl.fromTo("#{pid}-f{j}",{{clipPath:"{clip0}"}},{{clipPath:"inset(0 0% 0 0%)",duration:0.8,ease:E.inn}},{L(tt):.2f});'
               f'tl.fromTo("#{pid}-fr{j}",{{opacity:0,scale:1.05}},{{opacity:1,scale:1,duration:0.8,ease:E.inn}},{L(tt) + 0.15:.2f});'
               f'kb("#{pid}-kb{j}",{t0:.2f},{d + 0.6:.2f},"{kbd}");'
               + (f'goldIn("#{pid}-n{j}",{L(tt) + 0.35:.2f});' if j else f'blurIn("#{pid}-n{j}",{L(tt) + 0.35:.2f});'))
    vy = py + ph // 2 - 70
    h += (f'<div id="{pid}-vs" class="gold big" style="position:absolute;left:0;right:0;top:{vy}px;text-align:center;font-size:{130 if not V else 96}px;'
          f'letter-spacing:.04em;background-position:0 0">VS</div>')
    js += f'tl.fromTo("#{pid}-vs",{{opacity:0,scale:1.5,filter:"blur(8px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.5,ease:E.inn}},{L(p["b"][2]) + 0.5:.2f});'
    fy0 = py + ph + (70 if not V else 90)
    fh = 92 if not V else 150
    for k, (lab, va, vb, tt) in enumerate(p.get("filas", [])):
        y = fy0 + k * fh
        if not V:
            h += (f'<div id="{pid}-r{k}" class="txt" style="position:absolute;left:{xa}px;width:{2 * pw + gap}px;top:{y}px;height:{fh - 14}px;'
                  f'display:grid;grid-template-columns:1fr 340px 1fr;align-items:center;border-top:1px solid rgba(111,182,255,.18)">'
                  f'<div style="font-size:44px;text-align:center;color:var(--holo-claro)">{esc(va)}</div>'
                  f'<div class="tag" style="text-align:center;color:var(--gris)">{esc(lab)}</div>'
                  f'<div style="font-size:44px;text-align:center;color:var(--oro-claro)">{esc(vb)}</div></div>')
        else:
            h += (f'<div id="{pid}-r{k}" class="txt" style="position:absolute;left:{xa}px;width:{2 * pw + gap}px;top:{y}px;height:{fh - 14}px;'
                  f'border-top:1px solid rgba(111,182,255,.18);padding-top:12px">'
                  f'<div class="tag" style="text-align:center">{esc(lab)}</div>'
                  f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:{gap}px;margin-top:8px">'
                  f'<div style="font-size:48px;text-align:center;color:var(--holo-claro)">{esc(va)}</div>'
                  f'<div style="font-size:48px;text-align:center;color:var(--oro-claro)">{esc(vb)}</div></div></div>')
        js += f'tl.fromTo("#{pid}-r{k}",{{opacity:0,y:24,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.5,ease:E.inn}},{L(tt):.2f});'
    if p.get("ganador") in ("a", "b") and p.get("ganador_t"):
        j = 0 if p["ganador"] == "a" else 1
        js += (f'tl.to("#{pid}-f{1 - j}",{{opacity:.35,filter:"grayscale(1)",duration:0.6,ease:E.cam}},{L(p["ganador_t"]):.2f});'
               f'tl.to("#{pid}-fr{j}",{{scale:1.04,duration:0.6,ease:E.inn}},{L(p["ganador_t"]):.2f});')
    h += "<div class='vig'></div>"
    return h, js


def r_procon(pid, sh, L):
    """A favor / en contra con foto a la izquierda; cada punto aparece cuando la voz lo dice. Params: img, pos, bloques[(titulo, 'oro'|'rojo', [(texto, t)])], fs."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    h = (f'<div id="{pid}-kb" class="kb"><img class="media" src="{AS.img(p["img"], bn=p.get("bn"))}" style="object-position:{p.get("pos", "30% 30%")}"></div>'
         f'<div class="fill" style="background:linear-gradient(90deg,rgba(5,6,11,0) 0%,rgba(5,6,11,.45) 46%,rgba(5,6,11,.75) 62%)"></div><div class="vig"></div>')
    js = f'kb("#{pid}-kb",{L(sh["t"]):.2f},{d + 0.6:.2f},"l");'
    x = 1000 if not V else 70
    top = 190 if not V else 980
    h += f'<div class="txt" style="position:absolute;left:{x}px;top:{top}px;right:110px">'
    for j, (titulo, color, items) in enumerate(p["bloques"]):
        if titulo is None:
            continue
        sig = "＋" if color == "oro" else "－"
        h += f'<div id="{pid}-h{j}" class="kick" style="color:var(--{color});margin-top:{0 if j == 0 else 54}px">{sig} {esc(titulo)}</div>'
        js += f'hud("#{pid}-h{j}",{L(items[0][1]) - 0.25:.2f});'
        for k, (txt, tt) in enumerate(items):
            h += f'<div id="{pid}-i{j}{k}" style="font-size:{p.get("fs", 48)}px;font-weight:400;line-height:1.3;margin-top:16px">{esc(txt)}</div>'
            js += f'tl.fromTo("#{pid}-i{j}{k}",{{opacity:0,x:-24,filter:"blur(6px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.45,ease:E.inn}},{L(tt):.2f});'
    h += "</div>"
    return h, js


def r_leccion(pid, sh, L):
    """Etiqueta HUD + frase en itálica sobre estrellas: la conclusión o la pregunta de debate. Params: kick, texto, fs, tq."""
    p = sh["p"]
    bg, js = world_bg(pid, L, sh)
    h = bg + (f'<div class="fill txt" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:{"0 160px" if not V else "0 180px 0 90px"}">'
              f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>'
              f'<div id="{pid}-q" class="ital" style="font-size:{p.get("fs", 92 if not V else 86)}px;line-height:1.15;margin-top:34px">{wspan(p["texto"])}</div></div><div class="vig"></div>')
    js += f'hud("#{pid}-k",{L(sh["t"]) + 0.1:.2f});words("#{pid}-q .w",{L(p.get("tq", sh["t"] + 0.4)):.2f},0.1);'
    return h, js


def r_posters(pid, sh, L):
    """Pósters o fotogramas a color que entran en abanico con paralaje; cada uno con su etiqueta. Params: items[(img, etiqueta, t)], pw, gap."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    bg, js = world_bg(pid, L, sh, rings=False)
    n = len(p["items"])
    pw = p.get("pw", (360 if n > 3 else 420) if not V else 300)
    ph = int(pw * 1.48)
    gap = p.get("gap", 60 if not V else 30)
    total = n * pw + (n - 1) * gap
    x0 = (W - total) / 2
    y = (H - ph) / 2 - 30
    h = bg + f'<div id="{pid}-row" class="fill">'
    for j, (img, label, tt) in enumerate(p["items"]):
        rot = (j - (n - 1) / 2) * 2.2
        h += (f'<div id="{pid}-p{j}" style="position:absolute;left:{x0 + j * (pw + gap):.0f}px;top:{y:.0f}px;width:{pw}px;height:{ph}px;'
              f'box-shadow:0 30px 60px rgba(0,0,0,.6),0 0 0 1px rgba(111,182,255,.25);background:#0c1019"><img class="media" src="{AS.img(img, bn=False)}"></div>'
              f'<div id="{pid}-y{j}" class="tag" style="position:absolute;left:{x0 + j * (pw + gap):.0f}px;width:{pw}px;top:{y + ph + 26:.0f}px;text-align:center;color:var(--holo-claro)">{esc(label)}</div>')
        js += (f'tl.fromTo("#{pid}-p{j}",{{opacity:0,y:80,rotation:{rot * 3:.1f},filter:"blur(8px)"}},'
               f'{{opacity:1,y:0,rotation:{rot:.1f},filter:"blur(0px)",duration:0.8,ease:E.inn}},{L(tt):.2f});'
               f'blurIn("#{pid}-y{j}",{L(tt) + 0.35:.2f});')
    h += "</div><div class='vig'></div>"
    js += f'tl.fromTo("#{pid}-row",{{x:40,scale:1}},{{x:-40,scale:1.04,duration:{d:.2f},ease:"power1.inOut"}},{L(sh["t"]):.2f});'
    return h, js


def r_comentarios(pid, sh, L):
    """Comunidad dividida: tarjetas a favor (ámbar) y en contra (rojo) que aparecen escalonadas sobre una foto. Params: img, items[(texto, '+'|'-', t, x, y)], mw, fs, centro, tc."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    h = (f'<div id="{pid}-kb" class="kb"><img class="media" src="{AS.img(p["img"], bn=p.get("bn"))}" style="object-position:50% 25%"></div>'
         f'<div class="shade-all"></div><div class="vig"></div>')
    js = f'kb("#{pid}-kb",{L(sh["t"]):.2f},{d + 0.6:.2f},"in");'
    for j, (txt, lado, tt, x, y) in enumerate(p["items"]):
        col = "var(--oro)" if lado == "+" else "var(--rojo)"
        h += (f'<div id="{pid}-c{j}" class="card txt" style="position:absolute;left:{x}px;top:{y}px;max-width:{p.get("mw", 720)}px;padding:26px 34px;border-left:4px solid {col}">'
              f'<div class="mono" style="font-size:28px;color:{col};letter-spacing:.2em">{esc(p.get("lbl_mas", "A FAVOR")) if lado == "+" else esc(p.get("lbl_menos", "EN CONTRA"))}</div>'
              f'<div style="font-size:{p.get("fs", 44)}px;margin-top:10px;line-height:1.25">{esc(txt)}</div></div>')
        js += f'tl.fromTo("#{pid}-c{j}",{{opacity:0,y:30,scale:.96}},{{opacity:1,y:0,scale:1,duration:0.5,ease:E.inn}},{L(tt):.2f});'
    if p.get("centro"):
        h += f'<div id="{pid}-cen" class="gold big" style="position:absolute;left:0;right:0;top:{H // 2 - 70}px;text-align:center;font-size:{p.get("fsc", 130)}px">{esc(p["centro"])}</div>'
        js += f'goldIn("#{pid}-cen",{L(p["tc"]):.2f});'
    return h, js


def r_podio(pid, sh, L):
    """Tarjetas HUD en fila (o columna en vertical): cada una con foto, medida y ganador. Params: kick, items[(medida, ganador, detalle, img, t)]."""
    p = sh["p"]
    bg, js = world_bg(pid, L, sh, rings=False)
    n = len(p["items"])
    if not V:
        cw, chh, gap = 500, 700, 50
        x0, y0 = (W - (n * cw + (n - 1) * gap)) / 2, 200
    else:
        cw, chh, gap = 900, 420, 40
        x0, y0 = (W - cw) / 2, 380
    h = bg + f'<div id="{pid}-k" class="kick" style="position:absolute;left:0;right:0;top:{90 if not V else 220}px;text-align:center">{esc(p["kick"])}</div>'
    js += f'hud("#{pid}-k",{L(sh["t"]) + 0.2:.2f});'
    for j, (medida, ganador, detalle, img, tt) in enumerate(p["items"]):
        x, y = (x0 + j * (cw + gap), y0) if not V else (x0, y0 + j * (chh + gap))
        ih = int(chh * .55) if not V else chh
        iw = cw if not V else int(cw * .42)
        tx = 0 if not V else iw + 36
        ty = ih + 28 if not V else 50
        h += (f'<div id="{pid}-c{j}" class="card" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{cw}px;height:{chh}px;overflow:hidden">'
              f'<div style="position:absolute;left:0;top:0;width:{iw}px;height:{ih}px;overflow:hidden"><img class="media" src="{AS.img(img, bn=p.get("bn"))}" style="object-position:50% 25%"></div>'
              f'<div style="position:absolute;left:{tx + 34}px;top:{ty}px;right:30px">'
              f'<div class="tag" style="color:var(--holo)">{esc(medida)}</div>'
              f'<div class="gold big" style="font-size:{72 if not V else 76}px;margin-top:14px;display:inline-block;background-position:0 0">{esc(ganador)}</div>'
              f'<div class="ital" style="font-size:{40 if not V else 44}px;margin-top:12px;color:var(--marfil)">{esc(detalle)}</div></div></div>')
        js += f'tl.fromTo("#{pid}-c{j}",{{opacity:0,y:50,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.7,ease:E.inn}},{L(tt):.2f});'
    h += "<div class='vig'></div>"
    return h, js


def r_escala(pid, sh, L):
    """Cierre: pregunta en itálica y escala del 1 al 10 que se enciende; foto a color al fondo. Params: img, pos, pregunta, tq, tn, cta, tcta."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    h = (f'<div id="{pid}-kb" class="kb"><img class="media" src="{AS.img(p["img"], bn=False)}" style="object-position:{p.get("pos", "60% 30%")}"></div>'
         f'<div class="shade-all"></div><div class="vig"></div>')
    js = f'kb("#{pid}-kb",{L(sh["t"]):.2f},{d + 0.6:.2f},"in");'
    cy = H // 2 - 160 if not V else 640
    h += f'<div class="fill txt" style="display:flex;flex-direction:column;align-items:center;padding-top:{cy}px;text-align:center">'
    h += f'<div id="{pid}-q" class="ital" style="font-size:{p.get("fs", 84 if not V else 80)}px;line-height:1.1;padding:{"0 80px" if not V else "0 180px 0 90px"}">{wspan(p["pregunta"])}</div>'
    js += f'words("#{pid}-q .w",{L(p.get("tq", sh["t"] + 0.2)):.2f},0.09);'
    sw = 120 if not V else 70
    h += f'<div style="display:flex;gap:{18 if not V else 7}px;margin-top:64px;{"" if not V else "padding:0 100px 0 10px"}">'
    for k in range(1, 11):
        h += (f'<div id="{pid}-n{k}" class="mono" style="width:{sw}px;height:{sw}px;border:1.5px solid var(--holo);display:flex;align-items:center;'
              f'justify-content:center;font-size:{48 if not V else 40}px;color:var(--holo-claro)">{k}</div>')
        js += f'tl.fromTo("#{pid}-n{k}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35,ease:E.inn}},{L(p["tn"]) + k * 0.06:.2f});'
    h += "</div>"
    if p.get("cta"):
        h += f'<div id="{pid}-cta" class="kick" style="margin-top:60px">{esc(p["cta"])}</div>'
        js += f'hud("#{pid}-cta",{L(p["tcta"]):.2f});'
    h += "</div>"
    return h, js


def r_poster(pid, sh, L):
    """Póster o fotograma enmarcado en HUD a la derecha (a color) + título a la izquierda, sobre estrellas. Params: img, kick, l2, sub, fs2."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    bg, js = world_bg(pid, L, sh, rings=False)
    pw, ph = (560, 830) if not V else (620, 920)
    x, y = (W - pw - 190, (H - ph) // 2) if not V else ((W - pw) // 2, 300)
    t = L(sh["t"])
    h = bg + (f'<div id="{pid}-p" style="position:absolute;left:{x}px;top:{y}px;width:{pw}px;height:{ph}px;overflow:hidden;'
              f'box-shadow:0 40px 90px rgba(0,0,0,.7);background:#0c1019"><div id="{pid}-kb" class="kb"><img class="media" src="{AS.img(p["img"], bn=False)}"></div></div>'
              f'<div class="frame" id="{pid}-f" style="left:{x - 18}px;top:{y - 18}px;width:{pw + 36}px;height:{ph + 36}px"></div>')
    js += (f'tl.fromTo("#{pid}-p",{{opacity:0,y:70,rotation:3,filter:"blur(10px)"}},{{opacity:1,y:0,rotation:0,filter:"blur(0px)",duration:0.9,ease:E.inn}},{t + 0.05:.2f});'
           f'tl.fromTo("#{pid}-f",{{opacity:0,scale:1.06}},{{opacity:1,scale:1,duration:1.0,ease:E.inn}},{t + 0.25:.2f});'
           f'kb("#{pid}-kb",{t:.2f},{d + 0.6:.2f},"in");'
           f'tl.fromTo("#{pid}-p",{{x:0}},{{x:-24,duration:{d:.2f},ease:"power1.inOut"}},{t:.2f});')
    tx, ty = (150, H // 2 - 150) if not V else (70, y + ph + 90)
    h += f'<div class="txt" style="position:absolute;left:{tx}px;top:{ty}px;width:{(x - tx - 80) if not V else W - 140}px">'
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>'
        js += f'hud("#{pid}-k",{L(p.get("tk", sh["t"] + 0.3)):.2f});'
    if p.get("l2"):
        h += f'<div id="{pid}-l2" class="gold big" style="font-size:{p.get("fs2", 120)}px;margin-top:22px;display:inline-block;line-height:1.05">{esc(p["l2"])}</div>'
        js += f'goldIn("#{pid}-l2",{L(p.get("t2", sh["t"] + 0.5)):.2f});'
    if p.get("sub"):
        h += f'<div id="{pid}-s" class="ital" style="font-size:56px;margin-top:22px">{esc(p["sub"])}</div>'
        js += f'blurIn("#{pid}-s",{L(p.get("ts", sh["t"] + 1.0)):.2f});'
    h += "</div><div class='vig'></div>"
    return h, js


# ------------------------------------------------------------------ sello (cualquier plano con sello=) y salto a hiperespacio
SELLO_COL = {"CONFIRMADO": "var(--holo)", "FILTRACIÓN": "var(--rojo)", "TEORÍA": "var(--oro)", "LECTURA": "var(--marfil)"}


def post_shot(pid, sh, L, i):
    p = sh["p"]
    h, js = "", ""
    if p.get("sello"):
        s = p["sello"].upper()
        col = SELLO_COL.get(s, "var(--rojo)")
        top = p.get("ysello", 110 if not V else 330)
        h += (f'<div id="{pid}-sello" class="sello" style="right:{110 if not V else 160}px;top:{top}px;color:{col};font-size:{p.get("fsello", 36)}px">'
              f'<i></i>{esc(s)}</div>')
        js += f'hud("#{pid}-sello",{L(p.get("tsello", sh["t"] + 0.5)):.2f});'
    if sh["entrada"] == "salto":
        t = L(sh["t"])
        h += f'<div id="{pid}-hx" class="hx"><div id="{pid}-hxr" class="hx-rays"></div><div id="{pid}-hxc" class="hx-core"></div></div>'
        js += (f'tl.fromTo("#{pid}-hxr",{{scale:0.9,opacity:1}},{{scale:2.6,opacity:1,duration:0.55,ease:"power2.in"}},{t:.3f});'
               f'tl.fromTo("#{pid}-hxc",{{scale:0.7,opacity:.8}},{{scale:1.7,opacity:1,duration:0.5,ease:"power2.in"}},{t:.3f});'
               f'tl.to("#{pid}-hx",{{opacity:0,duration:0.35,ease:"power1.out"}},{t + 0.5:.3f});')
    return h, js


TRANS = {"corte": 0.0, "fundido": 0.45, "iris": 0.7, "barrido": 0.6, "latigo": 0.42, "zoom": 0.6, "negro": 0.5, "salto": 0.85}


def trans_js(pid, prev, kind, t):
    """Entrada del plano pid a tiempo local t (y salida del anterior)."""
    d = TRANS[kind]
    s = f'#{pid}'
    js = f'tl.set("{s}",{{opacity:1}},{t:.3f});'
    if kind == "fundido":
        js = f'tl.fromTo("{s}",{{opacity:0}},{{opacity:1,duration:{d},ease:"power1.inOut"}},{t:.3f});'
    elif kind == "iris":
        js += f'tl.fromTo("{s}",{{clipPath:"circle(0% at 50% 50%)"}},{{clipPath:"circle(75% at 50% 50%)",duration:{d},ease:"power3.inOut"}},{t:.3f});'
    elif kind == "barrido":
        js += f'tl.fromTo("{s}",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:{d},ease:"power3.inOut"}},{t:.3f});'
    elif kind == "latigo":
        js += f'tl.fromTo("{s}",{{x:{W * 0.6:.0f},filter:"blur(18px)"}},{{x:0,filter:"blur(0px)",duration:{d},ease:"expo.out"}},{t:.3f});'
        if prev:
            js += f'tl.to("#{prev}",{{x:{-W * 0.6:.0f},filter:"blur(18px)",duration:{d * 0.7:.2f},ease:"power3.in"}},{t - 0.05:.3f});'
    elif kind == "zoom":
        js += f'tl.fromTo("{s}",{{opacity:0,scale:1.18,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:{d},ease:"expo.out"}},{t:.3f});'
        if prev:
            js += f'tl.to("#{prev}",{{scale:0.92,duration:{d},ease:"power3.in"}},{t:.3f});'
    elif kind == "negro":
        js = f'tl.fromTo("{s}",{{opacity:0}},{{opacity:1,duration:{d},ease:"power1.out"}},{t + 0.15:.3f});'
        if prev:
            js += f'tl.to("#{prev}",{{opacity:0,duration:0.2,ease:"power1.in"}},{t - 0.05:.3f});'
    elif kind == "salto":
        # el plano anterior acelera hacia el centro; el nuevo aparece tras el túnel de estrellas (post_shot) y se asienta
        js += f'tl.fromTo("{s}",{{scale:1.22,filter:"blur(5px)"}},{{scale:1,filter:"blur(0px)",duration:0.75,ease:"expo.out"}},{t + 0.4:.3f});'
        if prev:
            js += f'tl.to("#{prev}",{{scale:1.18,filter:"blur(10px)",duration:0.35,ease:"power3.in"}},{max(0.0, t - 0.35):.3f});'
    return js


SFX_ENTRADA = {"iris": ("whoosh", -14), "zoom": ("whoosh", -16), "barrido": ("whoosh", -16), "latigo": ("whoosh-rapido", -12)}


def sfx_de(sh, primero):
    p, ev = sh["p"], []
    if not primero and sh["entrada"] in SFX_ENTRADA and sh["tipo"] != "clip":
        ev.append((sh["t"], *SFX_ENTRADA[sh["entrada"]]))
    if not primero and sh["entrada"] == "salto":
        ev += [(sh["t"] + 0.3, "riser", -16), (sh["t"] + 0.45, "golpe", -14)]
    if p.get("tsello"):
        ev.append((p["tsello"], "sello", -10))
    if sh["tipo"] == "dato" and p.get("tn"):
        ev.append((p["tn"], "golpe", -10))
    if sh["tipo"] == "titulo" and p.get("t2"):
        ev.append((p["t2"], "golpe", -13))
    if sh["tipo"] == "ficha":
        ev += [(t, "tick", -18) for _, _, t in p.get("datos", [])]
    if sh["tipo"] == "ranking":
        ev += [(it[3] + 0.1, "tick", -16) for it in p["items"]]
    if sh["tipo"] == "linea":
        ev += [(m[2], "tick", -16) for m in p["marcas"]]
    if sh["tipo"] == "versus":
        ev.append((p["b"][2] + 0.5, "golpe", -12))
        ev += [(f[3], "tick", -18) for f in p.get("filas", [])]
    return ev


# ------------------------------------------------------------------ tratamiento de assets e index
BN_DEFAULT = False
_GRADE = "eq=contrast=1.07:saturation=0.9,colorbalance=rs=-0.05:bs=0.07:rh=0.05:gh=0.01:bh=-0.05"


def IMG_VF(bn):
    return "scale='min(2400,iw)':-2," + ("format=gray,eq=contrast=1.12:brightness=-0.02" if bn else _GRADE)


def VID_VF(bn):
    return "hue=s=0,eq=contrast=1.12:brightness=-0.02" if bn else _GRADE


INDEX_BG = "#05060b"
GRANO_CSS = 'position:absolute;inset:0;z-index:900;pointer-events:none;opacity:.06;background-image:url("data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'240\' height=\'240\'><filter id=\'n\'><feTurbulence baseFrequency=\'.85\' numOctaves=\'2\' seed=\'7\'/></filter><rect width=\'100%\' height=\'100%\' filter=\'url(%23n)\'/></svg>")'

# ------------------------------------------------------------------ mezcla (ganancia por efecto y adelanto del pico)
SFX_GAIN = {"whoosh": -21, "whoosh-rapido": -18, "golpe": -14, "sello": -15, "tick": -24, "teclas": -21, "riser": -20}
PICO_ANTES = {"whoosh": -0.18, "whoosh-rapido": -0.12, "riser": -2.0}
