"""Estilo «Ranking» — plugin del motor (contrato: estilos/CONTRATO.md). Sección «Ranking de poder».

Catálogo sobre papel claro: recortes de personajes sin fondo (assets/img/<id>-recorte.png, skill remove-background,
`./tl assets recortar`), tablero de tiers S/A/B/C/D, ficha con barras de poder y sellos estampados.
Base de código: estilos/portada/estilo.py. El motor inyecta: W, H, V, AS, esc, wspan, norm, HF, A_IMG, A_CUT, PIEZA,
SFX, ESTILO_DIR, VIDEO.

Imágenes: un id que termina en «-recorte» se usa como PNG con transparencia (AS.img(id, alfa=True));
cualquier otro id es un fotograma normal y va dentro de una tarjeta.
"""
import html, json, re, subprocess, sys  # noqa: F401
from pathlib import Path  # noqa: F401

TIER = {"S": "#E5383B", "A": "#F28C28", "B": "#F2C230", "C": "#3FA34D", "D": "#3A7BD5"}
TIER_TXT = {"S": "#FFFFFF", "A": "#FFFFFF", "B": "#121212", "C": "#FFFFFF", "D": "#FFFFFF"}
SELLO = {"CONFIRMADO": "#1F8A4C", "TEORÍA": "#C2410C", "FILTRACIÓN": "#B91C1C", "LECTURA": "#1E40AF",
         "EN LOS CÓMICS": "#121212", "EN PANTALLA": "#121212"}

CSS = """
@font-face{font-family:Anton;src:url(assets/fonts/Anton.ttf)}
@font-face{font-family:Jost;src:url(assets/fonts/Jost.ttf);font-weight:100 900}
#root{position:absolute;inset:0;overflow:hidden;background:#F6F4EF;color:#121212;font-family:Jost,sans-serif;
  --papel:#F6F4EF;--papel2:#E9E5DC;--tinta:#121212;--gris:#6B6760;--S:#E5383B;--A:#F28C28;--B:#F2C230;--C:#3FA34D;--D:#3A7BD5}
.shot{position:absolute;inset:0;overflow:hidden;opacity:0}
.fill{position:absolute;inset:0}
.paper{background:radial-gradient(ellipse at 35% 25%,#FBFAF6 0%,#F6F4EF 50%,#ECE8DF 100%)}
.light-sweep{position:absolute;top:-20%;bottom:-20%;width:40%;left:-45%;transform:skewX(-14deg);
  background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.6),rgba(255,255,255,0))}
.anton{font-family:Anton,sans-serif;font-weight:400;line-height:.95;letter-spacing:.005em;text-transform:uppercase}
.kick{font-family:Jost,sans-serif;font-weight:700;font-size:30px;letter-spacing:.24em;text-transform:uppercase;color:var(--tinta)}
.tag{font-family:Jost,sans-serif;font-weight:600;font-size:28px;letter-spacing:.18em;text-transform:uppercase;color:var(--gris)}
.txt{font-family:Jost,sans-serif;font-weight:500;line-height:1.2}
.u{text-decoration:underline;text-decoration-thickness:.08em;text-underline-offset:.12em}
.w{display:inline-block}
.media{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.rec{position:absolute;object-fit:contain;filter:drop-shadow(0 18px 22px rgba(30,24,16,.28))}
.card{position:absolute;background:#FFFFFF;padding:14px;box-shadow:0 2px 4px rgba(30,24,16,.14),0 24px 56px rgba(30,24,16,.24)}
.card .win{position:relative;width:100%;height:100%;overflow:hidden;background:#222}
.kb{position:absolute;inset:-2%}
.filete{position:absolute;width:5px;background:var(--tinta)}
.etq{position:absolute;z-index:20;font-family:Anton,sans-serif;font-size:40px;letter-spacing:.02em;text-transform:uppercase;
  padding:8px 22px;background:var(--tinta);color:#F6F4EF}
.tierb{display:flex;align-items:center;justify-content:center;font-family:Anton,sans-serif;border:6px solid var(--tinta);
  box-shadow:8px 8px 0 var(--tinta)}
.sello{position:absolute;z-index:30;font-family:Jost,sans-serif;font-weight:800;letter-spacing:.16em;text-transform:uppercase;
  border:7px solid currentColor;padding:8px 24px;background:rgba(246,244,239,.92);transform:rotate(-6deg)}
.barra{position:relative;height:30px;background:#E3DED3;border:4px solid var(--tinta)}
.barra i{position:absolute;left:0;top:0;bottom:0;width:100%;transform-origin:left center;display:block}
.xroja{position:absolute;z-index:25;pointer-events:none}
"""

JS_HELPERS_T = """
const tl = gsap.timeline({ paused: true });
const E = { inn: "expo.out", cam: "power2.inOut", out: "power3.in" };
function words(sel, at, gap) { tl.fromTo(sel, {opacity:0, y:18}, {opacity:1, y:0, duration:0.3, stagger:gap||0.07, ease:"power3.out"}, at); }
function rise(sel, at, d) { tl.fromTo(sel, {opacity:0, y:26}, {opacity:1, y:0, duration:d||0.55, ease:"expo.out"}, at); }
function maskUp(sel, at) { tl.fromTo(sel, {clipPath:"inset(100% 0 -12% 0)", y:36}, {clipPath:"inset(-35% 0 -12% 0)", y:0, duration:0.7, ease:"expo.out"}, at); }
function track(sel, at) { tl.fromTo(sel, {opacity:0, x:-24}, {opacity:1, x:0, duration:0.6, ease:"expo.out"}, at); }
function drop(sel, at, rot) { tl.fromTo(sel, {opacity:0, y:-70, rotation:(rot||0)*2.5, scale:1.04}, {opacity:1, y:0, rotation:rot||0, scale:1, duration:0.75, ease:"expo.out"}, at); }
function slideIn(sel, at, dx) { tl.fromTo(sel, {opacity:0, x:dx||120}, {opacity:1, x:0, duration:0.8, ease:"expo.out"}, at); }
function stamp(sel, at) { tl.fromTo(sel, {opacity:0, scale:1.6}, {opacity:1, scale:1, duration:0.28, ease:"power4.in"}, at); }
function fillBar(sel, v, at) { tl.fromTo(sel, {scaleX:0}, {scaleX:v, duration:0.9, ease:"power3.out"}, at); }
function count(sel, to, at, d) { tl.fromTo(sel, {textContent:0}, {textContent:to, duration:d||0.9, snap:{textContent:1}, ease:"power2.out"}, at); }
function drift(sel, at, d, s) { tl.fromTo(sel, {scale:1.0}, {scale:s||1.035, duration:d, ease:"none"}, at); }
function kb(sel, at, d) { tl.fromTo(sel, {scale:1.0}, {scale:1.06, duration:d, ease:"power1.inOut"}, at); }
function sweep(sel, at, d) { tl.fromTo(sel, {x:0}, {x:__SW__, duration:d, ease:"power1.inOut"}, at); }
function drawX(sel, at) { tl.fromTo(sel, {strokeDashoffset:1}, {strokeDashoffset:0, duration:0.22, stagger:0.12, ease:"power2.in"}, at); }
"""
JS_HELPERS = JS_HELPERS_T.replace("__SW__", str(int(W * 1.7)))


# ------------------------------------------------------------------ piezas comunes
def img_src(name):
    return AS.img(name, alfa=True) if str(name).endswith("-recorte") else AS.img(name)


def es_rec(name):
    return str(name).endswith("-recorte")


def paper_bg(pid, L, sh):
    """Papel con una luz que lo cruza despacio: el fondo nunca está quieto."""
    d = sh["end"] - sh["t"]
    return (f'<div class="fill paper"></div><div id="{pid}-sw" class="light-sweep"></div>',
            f'sweep("#{pid}-sw",{L(sh["t"]):.2f},{max(d, 2.5):.2f});')


def figura(pid, sufijo, name, x, y, w, h, d, L, sh, pos="50% 20%", rot=0, video=None, llenar=False):
    """Un recorte (PNG sin fondo, contain anclado abajo; llenar=True: cover anclado arriba, para bustos en columnas) o un fotograma/clip en tarjeta blanca."""
    fid = f"{pid}-{sufijo}"
    if video:
        inner = (f'<video id="{fid}-v" class="clip media" data-start="{L(sh["t"]):.3f}" data-duration="{d + 0.6:.3f}" '
                 f'src="{AS.vid(video)}" muted playsinline></video>')
        return (f'<div id="{fid}" class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
                f'<div class="win"><div id="{fid}-kb" class="kb">{inner}</div></div></div>', fid, True)
    if es_rec(name):
        return (f'<div id="{fid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
                f'<img id="{fid}-kb" class="rec" src="{img_src(name)}" style="left:0;top:0;width:100%;height:100%;' + ("object-fit:cover;object-position:50% 0%" if llenar else "object-position:50% 100%") + '"></div>',
                fid, False)
    return (f'<div id="{fid}" class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<div class="win"><div id="{fid}-kb" class="kb"><img class="media" src="{img_src(name)}" style="object-position:{pos}"></div></div></div>',
            fid, True)


def etiqueta(pid, p, L, sh):
    """Etiqueta fija arriba a la derecha («Nº 07 · THOR»): orienta a quien entra a mitad del segmento."""
    if not p.get("etq"):
        return "", ""
    n, nombre = p["etq"]
    top = 40 if not V else 150
    h = f'<div id="{pid}-etq" class="etq" style="right:{48 if not V else 40}px;top:{top}px">Nº {esc(str(n))} · {esc(nombre)}</div>'
    return h, f'track("#{pid}-etq",{L(sh["t"]) + 0.1:.2f});'


def sello(pid, p, L, sh, x=None, y=None):
    """Sello estampado (sello=, tsello=): LECTURA, EN LOS CÓMICS, EN PANTALLA, CONFIRMADO, TEORÍA, FILTRACIÓN."""
    if not p.get("sello"):
        return "", ""
    s = p["sello"].upper()
    col = SELLO.get(s, "#121212")
    if x is None:
        x, y = (W - 620, H - 190) if not V else (W - 600, 1660)
    fs = p.get("fsello", 44 if not V else 48)
    t = L(p.get("tsello", sh["t"] + 0.8))
    SFX.append((p.get("tsello", sh["t"] + 0.8), "sello", -13))
    return (f'<div id="{pid}-se" class="sello" style="left:{x}px;top:{y}px;color:{col};font-size:{fs}px">{esc(s)}</div>',
            f'stamp("#{pid}-se",{t:.2f});')


def tier_badge(pid, letra, x, y, size):
    c, tc = TIER[letra], TIER_TXT[letra]
    return (f'<div id="{pid}-tb" class="tierb" style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;'
            f'background:{c};color:{tc};font-size:{int(size * .74)}px">{letra}</div>')


def nombre_html(nombre, u=None):
    """Nombre en Anton; `u` es la palabra que va subrayada (como en la miniatura)."""
    s = esc(nombre)
    if u and u.lower() in nombre.lower():
        i = nombre.lower().index(u.lower())
        s = esc(nombre[:i]) + f'<span class="u">{esc(nombre[i:i + len(u)])}</span>' + esc(nombre[i + len(u):])
    return s


def xroja(pid, x, y, w, h, t):
    """X roja de «esto no cuenta» sobre un área."""
    SFX.append((t, "lapiz", -12))
    return (f'<svg class="xroja" style="left:{x}px;top:{y}px" width="{w}" height="{h}" viewBox="0 0 100 100" preserveAspectRatio="none">'
            f'<path class="{pid}-xl" d="M12 12 L88 88" stroke="#E5383B" stroke-width="9" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" fill="none"/>'
            f'<path class="{pid}-xl" d="M88 12 L12 88" stroke="#E5383B" stroke-width="9" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" fill="none"/></svg>')


# ------------------------------------------------------------------ planos
def r_titulo(pid, sh, L):
    """Portada de sección: kick, l1 (Anton tinta), l2 (Anton con subrayado de color), sub; fila de recortes abajo. Params: kick, l1, l2, u (palabra subrayada de l2), col (tier del subrayado), sub, recs=[(id, t)]."""
    p = sh["p"]
    bg, js = paper_bg(pid, L, sh)
    h = bg
    recs = p.get("recs", [])
    n = len(recs)
    if n:
        rw = min(300, (W - 120) // max(n, 1)) if not V else min(260, (W - 60) // max(n, 1))
        rh = int(rw * 1.6)
        if not V and n == 1:  # largo: un solo recorte, grande abajo al centro
            rw, rh = 620, 520
        if V and n <= 2:  # short: uno o dos recortes grandes que llenan la mitad de abajo
            rw, rh = (W - 80) // n, 1150
        rw, rh = p.get("rw", rw), p.get("rh", rh)
        x0 = (W - n * rw) / 2
        yb = H - rh - (10 if not V else (40 if n <= 2 else 260))
        for j, (rid, tt) in enumerate(recs):
            fh, fid, _ = figura(pid, f"r{j}", rid, int(x0 + j * rw), yb, rw, rh, 0, L, sh)
            h += fh
            js += f'drop("#{fid}",{L(tt):.2f},0);'
    top = 150 if not V else 380
    h += f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center;padding:0 80px">'
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>'
        js += f'track("#{pid}-k",{L(p.get("tk", sh["t"] + 0.1)):.2f});'
    if p.get("l1"):
        h += f'<div id="{pid}-l1" class="anton" style="font-size:{p.get("fs1", 110 if not V else 124)}px;margin-top:22px">{esc(p["l1"])}</div>'
        js += f'maskUp("#{pid}-l1",{L(p.get("t1", sh["t"] + 0.3)):.2f});'
    if p.get("l2"):
        col = TIER.get(p.get("col", "S"), "#E5383B")
        h += (f'<div id="{pid}-l2" class="anton" style="font-size:{p.get("fs2", 170 if not V else 170)}px;margin-top:8px;'
              f'text-decoration-color:{col}">{nombre_html(p["l2"], p.get("u"))}</div>')
        js += f'maskUp("#{pid}-l2",{L(p.get("t2", sh["t"] + 0.6)):.2f});'
    if p.get("sub"):
        h += f'<div id="{pid}-s" class="txt" style="font-size:{p.get("fss", 46)}px;margin-top:26px;color:var(--gris)">{esc(p["sub"])}</div>'
        js += f'rise("#{pid}-s",{L(p.get("ts", sh["t"] + 1.0)):.2f});'
    h += "</div>"
    h2, j2 = sello(pid, p, L, sh)
    return h + h2, js + j2


def r_columnas(pid, sh, L):
    """El catálogo de la miniatura: 3-6 columnas con recorte de cuerpo completo y nombre arriba (palabra subrayada), filetes negros. Params: items=[(id, nombre, u, t)], q (texto de la última columna, p. ej. «¿?»), tq, kick, llenar (True: el recorte llena la columna desde arriba; False: cuerpo completo entero, anclado abajo)."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    bg, js = paper_bg(pid, L, sh)
    items = p["items"]
    n = len(items) + (1 if p.get("q") else 0)
    h = bg
    if not V:
        cw = W // n
        top_txt, ytop, ch = 36, 230, H - 230
    else:
        cw = W // min(n, 3)
        top_txt, ytop, ch = 230, 380, 700
    for j, it in enumerate(items):
        rid, nombre, u, tt = it[0], it[1], it[2], it[3]
        col_i = j if not V else j % 3
        fila = 0 if not V else j // 3
        x = col_i * cw
        y0 = fila * (ch + 220)
        fs = p.get("fsn", 84 if n <= 4 else 68) if not V else 56
        h += (f'<div id="{pid}-n{j}" class="anton" style="position:absolute;left:{x + 16}px;width:{cw - 32}px;top:{top_txt + y0}px;'
              f'text-align:center;font-size:{fs}px;line-height:1.02">{nombre_html(nombre, u)}</div>')
        fh, fid, _ = figura(pid, f"c{j}", rid, x + 6, ytop + y0, cw - 12, ch - (0 if not V else 0), d, L, sh, llenar=p.get("llenar", True))
        h += fh
        js += f'rise("#{pid}-n{j}",{L(tt):.2f},0.45);drop("#{fid}",{L(tt) + 0.05:.2f},0);drift("#{fid}-kb",{L(tt):.2f},{max(d, 2):.2f});'
        if j and (not V or col_i):
            h += f'<div id="{pid}-f{j}" class="filete" style="left:{x - 2}px;top:{24 + y0}px;height:{(H - 48) if not V else ch + 180}px"></div>'
            js += f'tl.fromTo("#{pid}-f{j}",{{scaleY:0,transformOrigin:"top"}},{{scaleY:1,duration:0.5,ease:E.inn}},{L(tt) - 0.1:.2f});'
    if p.get("q"):
        j = len(items)
        x = j * cw if not V else (j % 3) * cw
        y0 = 0 if not V else (j // 3) * (ch + 220)
        h += f'<div class="filete" style="left:{x - 2}px;top:{24 + y0}px;height:{(H - 48) if not V else ch + 180}px"></div>'
        h += (f'<div id="{pid}-q" class="anton" style="position:absolute;left:{x}px;width:{cw}px;top:{ytop + y0}px;height:{ch - 60}px;'
              f'display:flex;align-items:center;justify-content:center;font-size:{int(cw * .55)}px;color:var(--S)">{esc(p["q"])}</div>')
        js += f'stamp("#{pid}-q",{L(p.get("tq", sh["t"] + 1.2)):.2f});'
    h2, j2 = sello(pid, p, L, sh)
    return h + h2, js + j2


def r_ficha(pid, sh, L):
    """Ficha de personaje: recorte grande, nombre (Anton, palabra subrayada), letra de tier, barras de poder que se llenan, dato y sello. Params: img, nombre, u, alias, tier, ttier, barras=[(etiqueta, 0-10, t)], dato, tdato, etq=(n, nombre), sello, tsello."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    t = L(sh["t"])
    bg, js = paper_bg(pid, L, sh)
    h = bg
    if not V:
        fx, fy, fw, fh_ = 60, 90, 720, H - 90
        tx, ty, tw = 860, 150, W - 860 - 90
    else:
        fx, fy, fw, fh_ = 120, 250, W - 240, 820
        tx, ty, tw = 80, 1110, W - 160
    fhtml, fid, _ = figura(pid, "f", p["img"], fx, fy, fw, fh_, d, L, sh,
                           pos=p.get("pos", "50% 20%"), rot=0 if es_rec(p["img"]) else -2, video=p.get("video"))
    h += fhtml
    js += f'slideIn("#{fid}",{t + 0.05:.2f},-110);drift("#{fid}-kb",{t:.2f},{d + 0.5:.2f},1.04);'
    h += f'<div style="position:absolute;left:{tx}px;top:{ty}px;width:{tw}px">'
    if p.get("alias"):
        h += f'<div id="{pid}-al" class="kick" style="color:var(--gris)">{esc(p["alias"])}</div>'
        js += f'track("#{pid}-al",{t + 0.25:.2f});'
    h += (f'<div id="{pid}-nm" class="anton" style="font-size:{p.get("fsn", 150 if not V else 130)}px;margin-top:10px;'
          f'text-decoration-color:{TIER.get(p.get("tier", "S"), "#121212")}">{nombre_html(p["nombre"], p.get("u"))}</div>')
    js += f'maskUp("#{pid}-nm",{L(p.get("tn", sh["t"] + 0.35)):.2f});'
    for j, (etq, val, tt) in enumerate(p.get("barras", [])):
        col = TIER.get(p.get("tier", "S"), "#121212")
        h += (f'<div id="{pid}-b{j}" style="display:flex;align-items:center;gap:24px;margin-top:{40 if j == 0 else 20}px">'
              f'<div class="tag" style="width:{270 if not V else 300}px;color:var(--tinta)">{esc(etq)}</div>'
              f'<div class="barra" style="flex:1"><i id="{pid}-bi{j}" style="background:{col}"></i></div>'
              f'<div class="anton" style="font-size:44px;width:70px;text-align:right"><span id="{pid}-bn{j}">{int(val)}</span></div></div>')
        js += (f'rise("#{pid}-b{j}",{L(tt):.2f},0.35);fillBar("#{pid}-bi{j}",{max(0, min(10, val)) / 10:.2f},{L(tt) + 0.1:.2f});'
               f'count("#{pid}-bn{j}",{int(val)},{L(tt) + 0.1:.2f},0.9);')
        SFX.append((tt + 0.15, "tick", -16))
    if p.get("dato"):
        h += f'<div id="{pid}-dt" class="txt" style="font-size:{p.get("fsd", 44 if not V else 46)}px;margin-top:34px">{wspan(p["dato"])}</div>'
        js += f'words("#{pid}-dt .w",{L(p.get("tdato", sh["t"] + 1.5)):.2f},0.05);'
    h += "</div>"
    if p.get("tier"):
        size = 190 if not V else 200
        bx, by = (W - size - 90, H - size - 80) if not V else (W - size - 80, 930)
        h += tier_badge(pid, p["tier"], bx, by, size)
        tt = p.get("ttier", sh["t"] + 1.0)
        js += f'stamp("#{pid}-tb",{L(tt):.2f});'
        SFX.append((tt, "golpe", -12))
    e1, e2 = etiqueta(pid, p, L, sh)
    s1, s2 = sello(pid, p, L, sh, *(((860, H - 170) if not V else (80, 1720)) if p.get("sello") else (None, None)))
    return h + e1 + s1, js + e2 + s2


def r_tablero(pid, sh, L):
    """Tablero de tiers S/A/B/C/D: filas de color con chips (recortes) ya colocados (ya=[(id, tier)]) y nuevos que caen en su fila (items=[(id, tier, t)]). foco=letra resalta una fila."""
    p = sh["p"]
    bg, js = paper_bg(pid, L, sh)
    h = bg
    letras = ["S", "A", "B", "C", "D"]
    if not V:
        x0, y0, lw, rowh, gap = 90, 70, 150, 172, 14
        aw = W - 2 * x0 - lw
    else:
        x0, y0, lw, rowh, gap = 40, 300, 150, 250, 14
        aw = W - 2 * x0 - lw
    chip = rowh - 22
    llenas = {k: 0 for k in letras}
    for r, k in enumerate(letras):
        y = y0 + r * (rowh + gap)
        dim = p.get("foco") and p["foco"] != k
        h += (f'<div id="{pid}-row{r}" style="position:absolute;left:{x0}px;top:{y}px;width:{lw + aw}px;height:{rowh}px;'
              f'background:#FFFFFF;border:5px solid var(--tinta);{"opacity:.45;" if dim else ""}"></div>'
              f'<div style="position:absolute;left:{x0}px;top:{y}px;width:{lw}px;height:{rowh}px;background:{TIER[k]};'
              f'border:5px solid var(--tinta);display:flex;align-items:center;justify-content:center;font-family:Anton;'
              f'font-size:{int(rowh * .62)}px;color:{TIER_TXT[k]};{"opacity:.45;" if dim else ""}">{k}</div>')
        js += f'tl.fromTo("#{pid}-row{r}",{{scaleX:0,transformOrigin:"left center"}},{{scaleX:1,duration:0.5,ease:E.inn}},{L(sh["t"]) + r * 0.06:.2f});'

    total = {k: 0 for k in letras}
    for it in list(p.get("ya", [])) + list(p.get("items", [])):
        total[it[1]] += 1

    def chip_html(cid, rid, k):
        r = letras.index(k)
        i = llenas[k]
        llenas[k] += 1
        c = min(chip, int((aw - 28) / max(total[k], 1)) - 10)  # filas llenas (tier C): chips más chicos
        x = x0 + lw + 14 + i * (c + 10)
        y = y0 + r * (rowh + gap) + 11 + (chip - c) // 2
        if es_rec(rid):
            inner = f'<img src="{img_src(rid)}" style="position:absolute;left:0;bottom:0;width:100%;height:118%;object-fit:cover;object-position:50% 0%">'
        else:
            inner = f'<img class="media" src="{img_src(rid)}" style="object-position:50% 20%">'
        return (f'<div id="{cid}" style="position:absolute;left:{x}px;top:{y}px;width:{c}px;height:{c}px;overflow:hidden;'
                f'background:{TIER[k]}33;border:4px solid var(--tinta)">{inner}</div>')

    for j, (rid, k) in enumerate(p.get("ya", [])):
        h += chip_html(f"{pid}-y{j}", rid, k)
    for j, (rid, k, tt) in enumerate(p.get("items", [])):
        h += chip_html(f"{pid}-i{j}", rid, k)
        js += f'tl.fromTo("#{pid}-i{j}",{{opacity:0,y:-260,scale:1.5}},{{opacity:1,y:0,scale:1,duration:0.6,ease:"power3.out"}},{L(tt):.2f});'
        SFX.append((tt + 0.5, "golpe", -15))
    h2, j2 = sello(pid, p, L, sh)
    return h + h2, js + j2


def r_hazana(pid, sh, L):
    """Hazaña: fotograma, clip mudo o página de cómic en tarjeta sobre papel + texto al lado (kick, titulo Anton, sub); x=True tacha la imagen con una X roja (tx). Params: img|video, pos, pagina (bool, tarjeta vertical), lado, kick, titulo, u, sub, etq, sello, tsello, x, tx."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    t = L(sh["t"])
    bg, js = paper_bg(pid, L, sh)
    lado = p.get("lado", "der")
    vert = p.get("pagina", False)
    if not V:
        pw, ph = (620, 860) if vert else (1000, 640)
        px = W - pw - 110 if lado == "der" else 110
        py = (H - ph) // 2 + 20
        tx = 110 if lado == "der" else px + pw + 90
        tw = (px - 90 - tx) if lado == "der" else (W - tx - 110)
        tpos = f"left:{tx}px;width:{tw}px;top:50%;transform:translateY(-50%);"
    else:
        pw, ph = (760, 1040) if vert else (W - 140, 640)
        px, py = (W - pw) // 2, 260
        tpos = f"left:80px;width:{W - 160}px;top:{py + ph + 90}px;"
    rot = p.get("rot", 1.6 if lado == "der" else -1.6)
    fh, fid, _ = figura(pid, "h", p.get("img"), px, py, pw, ph, d, L, sh, pos=p.get("pos", "50% 30%"), rot=rot, video=p.get("video"))
    h = bg + fh
    js += f'drop("#{fid}",{t + 0.05:.2f},{rot});kb("#{fid}-kb",{t:.2f},{d + 0.6:.2f});'
    if p.get("x"):
        h += xroja(pid, px + 40, py + 40, pw - 80, ph - 80, p.get("tx", sh["t"] + 1.2))
        js += f'drawX(".{pid}-xl",{L(p.get("tx", sh["t"] + 1.2)):.2f});'
    h += f'<div style="position:absolute;{tpos}">'
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>'
        js += f'track("#{pid}-k",{L(p.get("tk", sh["t"] + 0.3)):.2f});'
    if p.get("titulo"):
        h += f'<div id="{pid}-t" class="anton" style="font-size:{p.get("fst", 96 if not V else 124)}px;margin-top:18px;text-decoration-color:var(--S)">{nombre_html(p["titulo"], p.get("u"))}</div>'
        js += f'maskUp("#{pid}-t",{L(p.get("tt", sh["t"] + 0.5)):.2f});'
    if p.get("sub"):
        h += f'<div id="{pid}-s" class="txt" style="font-size:{p.get("fss", 46 if not V else 58)}px;margin-top:22px">{wspan(p["sub"])}</div>'
        js += f'words("#{pid}-s .w",{L(p.get("ts", sh["t"] + 1.0)):.2f},0.05);'
    h += "</div>"
    e1, e2 = etiqueta(pid, p, L, sh)
    s1, s2 = sello(pid, p, L, sh, *((px + 30, py - 40) if p.get("sello") else (None, None)))
    return h + e1 + s1, js + e2 + s2


def r_clip(pid, sh, L):
    """Escena con sonido: la tarjeta crece desde el papel hasta llenar la pantalla (en short, banda 16:9 con kick/titulo arriba); etiqueta fija opcional (etq)."""
    p = sh["p"]
    src = AS.vid(p["clip"])
    d = sh["clip_end"] - sh["clip_start"]
    dv = max(d, sh["end"] - sh["clip_start"])  # el último fotograma se queda congelado hasta el siguiente plano (sin papel en blanco)
    t = L(sh["clip_start"])
    bg, js = paper_bg(pid, L, sh)
    caja = "inset:0" if not V else f"left:0;right:0;top:{(H - W * 9 // 16) // 2}px;height:{W * 9 // 16}px"  # short: el clip 16:9 entero, sin recortar
    h = bg + (f'<div id="{pid}-pr" style="position:absolute;{caja};box-shadow:0 30px 80px rgba(30,24,16,.35)">'
              f'<div id="{pid}-kb" style="position:absolute;inset:0;overflow:hidden;background:#121212"><video id="{pid}-v" class="clip media" '
              f'data-start="{t:.3f}" data-duration="{dv:.3f}" src="{src}" muted playsinline></video></div>'
              f'<div id="{pid}-mb" style="position:absolute;inset:0;border:26px solid #FFFFFF"></div></div>')
    js += (f'tl.fromTo("#{pid}-pr",{{scale:.6,rotation:-1.5}},{{scale:1,rotation:0,duration:0.75,ease:"expo.inOut"}},{t - 0.25:.2f});'
           f'tl.to("#{pid}-mb",{{opacity:0,duration:0.35}},{t + 0.3:.2f});'
           f'tl.fromTo("#{pid}-kb",{{scale:1.0}},{{scale:1.04,duration:{d:.2f},ease:"none"}},{t:.2f});')
    if V and p.get("titulo"):  # short: título arriba de la banda del clip
        y = (H - W * 9 // 16) // 2 - 330
        h += (f'<div style="position:absolute;left:60px;right:60px;top:{y}px;text-align:center">'
              + (f'<div id="{pid}-k" class="kick">{esc(p["kick"])}</div>' if p.get("kick") else "")
              + f'<div id="{pid}-t" class="anton" style="font-size:{p.get("fst", 130)}px;margin-top:16px;text-decoration-color:var(--S)">'
              f'{nombre_html(p["titulo"], p.get("u"))}</div></div>')
        js += (f'track("#{pid}-k",{t - 0.1:.2f});' if p.get("kick") else "") + f'maskUp("#{pid}-t",{t + 0.1:.2f});'
    e1, e2 = etiqueta(pid, p, L, sh)
    return h + e1, js + e2


def r_compara(pid, sh, L):
    """Dos personajes cara a cara con barras enfrentadas por atributo. Params: a=(img, nombre, tier), b=(img, nombre, tier), filas=[(etiqueta, va, vb, t)], kick, sello."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    t = L(sh["t"])
    bg, js = paper_bg(pid, L, sh)
    h = bg
    (ia, na, ta), (ib, nb, tb) = p["a"], p["b"]
    if not V:
        fw, fh_ = 520, H - 150
        fa = figura(pid, "a", ia, 30, 150, fw, fh_, d, L, sh)
        fb = figura(pid, "b", ib, W - fw - 30, 150, fw, fh_, d, L, sh)
        cx, cw, cy = 600, W - 1200, 330
    else:
        fw, fh_ = 500, 720
        fa = figura(pid, "a", ia, 20, 240, fw, fh_, d, L, sh)
        fb = figura(pid, "b", ib, W - fw - 20, 240, fw, fh_, d, L, sh)
        cx, cw, cy = 60, W - 120, 1050
    h += fa[0] + fb[0]
    js += f'slideIn("#{fa[1]}",{t:.2f},-120);slideIn("#{fb[1]}",{t + 0.1:.2f},120);'
    js += f'drift("#{fa[1]}-kb",{t:.2f},{d:.2f});drift("#{fb[1]}-kb",{t:.2f},{d:.2f});'
    ny = 40 if not V else 110
    h += (f'<div id="{pid}-na" class="anton" style="position:absolute;left:40px;top:{ny}px;font-size:{80 if not V else 70}px;color:{TIER.get(ta, "#121212")};-webkit-text-stroke:2px #121212">{esc(na)}</div>'
          f'<div id="{pid}-nb" class="anton" style="position:absolute;right:40px;top:{ny}px;font-size:{80 if not V else 70}px;text-align:right;color:{TIER.get(tb, "#121212")};-webkit-text-stroke:2px #121212">{esc(nb)}</div>')
    js += f'maskUp("#{pid}-na",{t + 0.2:.2f});maskUp("#{pid}-nb",{t + 0.3:.2f});'
    if p.get("kick"):
        h += f'<div id="{pid}-k" class="kick" style="position:absolute;left:{cx}px;width:{cw}px;top:{cy - 110}px;text-align:center">{esc(p["kick"])}</div>'
        js += f'track("#{pid}-k",{t + 0.2:.2f});'
    for j, (etq, va, vb, tt) in enumerate(p.get("filas", [])):
        y = cy + j * 120
        half = (cw - 40) / 2
        h += (f'<div id="{pid}-r{j}" style="position:absolute;left:{cx}px;width:{cw}px;top:{y}px">'
              f'<div class="tag" style="text-align:center;color:var(--tinta)">{esc(etq)}</div>'
              f'<div style="display:flex;gap:40px;margin-top:10px">'
              f'<div class="barra" style="width:{half:.0f}px"><i id="{pid}-ba{j}" style="background:{TIER.get(ta, "#121212")};transform-origin:right center"></i></div>'
              f'<div class="barra" style="width:{half:.0f}px"><i id="{pid}-bb{j}" style="background:{TIER.get(tb, "#121212")}"></i></div></div></div>')
        js += (f'rise("#{pid}-r{j}",{L(tt):.2f},0.3);fillBar("#{pid}-ba{j}",{va / 10:.2f},{L(tt) + 0.1:.2f});'
               f'fillBar("#{pid}-bb{j}",{vb / 10:.2f},{L(tt) + 0.2:.2f});')
        SFX.append((tt + 0.15, "tick", -16))
    h2, j2 = sello(pid, p, L, sh)
    return h + h2, js + j2


def r_revela(pid, sh, L):
    """El Nº 1: el recorte aparece como silueta negra y se revela a color con la letra S detrás. Params: img (recorte, o póster/fotograma en tarjeta 2:3), nombre, u, n («1»), tsil, trev."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    t = L(sh["t"])
    bg, js = paper_bg(pid, L, sh)
    trev = L(p.get("trev", sh["t"] + 1.6))
    if not V:
        bx, by, bs = W // 2 - 380, 60, 760
        fx, fy, fw, fh_ = W // 2 - 420, 120, 840, H - 120
    else:
        bx, by, bs = 140, 250, 800
        fx, fy, fw, fh_ = 90, 330, W - 180, 1150
    if not es_rec(p["img"]):  # póster o fotograma: tarjeta vertical 2:3 que no tape el nombre
        fw, fh_ = (560, 830) if not V else (W - 260, 1180)
        fx, fy = (W - fw) // 2, (40 if not V else 300)
    h = bg + (f'<div id="{pid}-S" class="anton" style="position:absolute;left:{bx}px;top:{by}px;width:{bs}px;height:{bs}px;'
              f'display:flex;align-items:center;justify-content:center;font-size:{int(bs * 1.05)}px;color:{TIER["S"]};opacity:0">S</div>')
    fhtml, fid, _ = figura(pid, "f", p["img"], fx, fy, fw, fh_, d, L, sh)
    h += fhtml
    js += (f'drop("#{fid}",{t + 0.1:.2f},0);'
           f'tl.fromTo("#{fid}-kb",{{filter:"brightness(0) drop-shadow(0 18px 22px rgba(30,24,16,.28))"}},'
           f'{{filter:"brightness(1) drop-shadow(0 18px 22px rgba(30,24,16,.28))",duration:0.5,ease:"power2.out"}},{trev:.2f});'
           f'tl.fromTo("#{pid}-S",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:0.6,ease:E.inn}},{trev - 0.1:.2f});'
           f'drift("#{fid}-kb",{t:.2f},{d:.2f},1.05);')
    SFX.append((p.get("trev", sh["t"] + 1.6) - 0.1, "golpe", -10))
    ny = H - 200 if not V else 1560
    h += (f'<div id="{pid}-nm" class="anton" style="position:absolute;left:0;right:0;top:{ny}px;text-align:center;'
          f'font-size:{p.get("fsn", 150 if not V else 140)}px;text-decoration-color:{TIER["S"]};text-shadow:0 0 30px #F6F4EF">'
          f'<span style="font-size:.5em;vertical-align:.6em;margin-right:18px">Nº {esc(str(p.get("n", "1")))}</span>{nombre_html(p["nombre"], p.get("u"))}</div>')
    js += f'maskUp("#{pid}-nm",{trev + 0.3:.2f});'
    if es_rec(p["img"]):
        pos_s = (None, None)
    else:  # póster: sello a un lado (16:9) o estampado en la esquina de la tarjeta (9:16), nunca sobre el nombre
        pos_s = (fx + fw + 40, fy + fh_ - 140) if not V else (fx + fw - 300, fy + 40)
    h2, j2 = sello(pid, p, L, sh, *pos_s)
    return h + h2, js + j2


def r_pregunta(pid, sh, L):
    """Pregunta de debate a mitad del video: recorte + «¿EN QUÉ TIER PONDRÍAS A …?» y las cinco letras de tier. Params: img, l1, l2, u, sub, tl (letras)."""
    p = sh["p"]
    d = sh["end"] - sh["t"]
    t = L(sh["t"])
    bg, js = paper_bg(pid, L, sh)
    if not V:
        fhtml, fid, _ = figura(pid, "f", p["img"], W - 700, 100, 640, H - 100, d, L, sh)
        box = "left:110px;width:1060px;top:170px;"
    else:
        fhtml, fid, _ = figura(pid, "f", p["img"], 200, 200, W - 400, 760, d, L, sh)
        box = f"left:70px;width:{W - 140}px;top:1020px;"
    h = bg + fhtml
    js += f'slideIn("#{fid}",{t:.2f},140);drift("#{fid}-kb",{t:.2f},{d:.2f});'
    h += f'<div style="position:absolute;{box}">'
    h += f'<div id="{pid}-l1" class="anton" style="font-size:{p.get("fs1", 96)}px">{esc(p.get("l1", "¿EN QUÉ TIER PONDRÍAS A"))}</div>'
    h += f'<div id="{pid}-l2" class="anton" style="font-size:{p.get("fs2", 150)}px;color:var(--S);margin-top:6px">{esc(p["l2"])}</div>'
    js += f'maskUp("#{pid}-l1",{t + 0.2:.2f});maskUp("#{pid}-l2",{t + 0.5:.2f});'
    h += '<div style="display:flex;gap:22px;margin-top:44px">'
    for j, k in enumerate(["S", "A", "B", "C", "D"]):
        h += (f'<div id="{pid}-k{j}" class="tierb" style="width:130px;height:130px;background:{TIER[k]};color:{TIER_TXT[k]};'
              f'font-size:96px">{k}</div>')
        js += f'stamp("#{pid}-k{j}",{L(p.get("tl", sh["t"] + 1.0)) + j * 0.12:.2f});'
    h += "</div>"
    if p.get("sub"):
        h += f'<div id="{pid}-s" class="txt" style="font-size:46px;margin-top:40px">{esc(p["sub"])}</div>'
        js += f'rise("#{pid}-s",{L(p.get("ts", sh["t"] + 1.8)):.2f});'
    h += "</div>"
    return h, js


def r_reglas(pid, sh, L):
    """Las reglas del ranking: número en cuadro de tinta + texto, cada regla cuando la voz la dice. Params: kick, items=[(titulo, sub, t)]."""
    p = sh["p"]
    bg, js = paper_bg(pid, L, sh)
    x, y = (200, 150) if not V else (70, 400)
    h = bg + f'<div style="position:absolute;left:{x}px;top:{y}px;right:{x}px">'
    h += f'<div id="{pid}-k" class="kick">{esc(p.get("kick", "LAS REGLAS DEL RANKING"))}</div>'
    js += f'track("#{pid}-k",{L(sh["t"] + 0.1):.2f});'
    for j, (titulo, sub, tt) in enumerate(p["items"]):
        h += (f'<div id="{pid}-i{j}" style="display:flex;gap:40px;align-items:center;margin-top:{50 if j == 0 else 40}px">'
              f'<div class="tierb" style="flex:none;width:120px;height:120px;background:var(--tinta);color:#F6F4EF;font-size:84px;box-shadow:8px 8px 0 {TIER["SABCD"[j % 5]]}">{j + 1}</div>'
              f'<div><div class="anton" style="font-size:{70 if not V else 64}px">{esc(titulo)}</div>'
              f'<div class="txt" style="font-size:42px;margin-top:8px;color:var(--gris)">{esc(sub)}</div></div></div>')
        js += f'slideIn("#{pid}-i{j}",{L(tt):.2f},-60);'
    h += "</div>"
    h2, j2 = sello(pid, p, L, sh)
    return h + h2, js + j2


# ------------------------------------------------------------------ entradas, SFX y tratamiento
TRANS = {"corte": 0.0, "fundido": 0.4, "desliza": 0.6, "crece": 0.55, "latigo": 0.42}


def trans_js(pid, prev, kind, t):
    """Entrada del plano pid a tiempo local t (y salida del anterior)."""
    d = TRANS[kind]
    s = f'#{pid}'
    js = f'tl.set("{s}",{{opacity:1}},{t:.3f});'
    if kind == "fundido":
        js = f'tl.fromTo("{s}",{{opacity:0}},{{opacity:1,duration:{d},ease:"power1.inOut"}},{t:.3f});'
    elif kind == "desliza":
        js += f'tl.fromTo("{s}",{{x:{W}}},{{x:0,duration:{d},ease:"power3.inOut"}},{t:.3f});'
        if prev:
            js += f'tl.fromTo("#{prev}",{{x:0}},{{x:{-W * 0.35:.0f},duration:{d},ease:"power3.inOut",immediateRender:false}},{t:.3f});'
    elif kind == "latigo":
        js += f'tl.fromTo("{s}",{{x:{W * 0.6:.0f},filter:"blur(16px)"}},{{x:0,filter:"blur(0px)",duration:{d},ease:"expo.out"}},{t:.3f});'
        if prev:
            js += f'tl.to("#{prev}",{{x:{-W * 0.6:.0f},filter:"blur(16px)",duration:{d * 0.7:.2f},ease:"power3.in"}},{t - 0.05:.3f});'
    elif kind == "crece":
        js += f'tl.fromTo("{s}",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:{d},ease:"expo.out"}},{t:.3f});'
    return js


SFX_ENTRADA = {"desliza": ("papel", -15), "latigo": ("whoosh", -14), "crece": ("whoosh", -18)}


def sfx_de(sh, primero):
    ev = []
    if not primero and sh["entrada"] in SFX_ENTRADA and sh["tipo"] != "clip":
        ev.append((sh["t"], *SFX_ENTRADA[sh["entrada"]]))
    if sh["tipo"] == "clip":
        ev.append((sh["clip_start"] - 0.25, "whoosh", -18))
    return ev


BN_DEFAULT = False


def IMG_VF(bn):
    return "scale='min(2400,iw)':-2,eq=contrast=1.05:saturation=1.04"


def VID_VF(bn):
    return None


INDEX_BG = "#F6F4EF"
GRANO_CSS = 'position:absolute;inset:0;z-index:900;pointer-events:none;opacity:.05;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' width=\'240\' height=\'240\'><filter id=\'n\'><feTurbulence baseFrequency=\'.85\' numOctaves=\'2\' seed=\'7\'/></filter><rect width=\'100%\' height=\'100%\' filter=\'url(%23n)\'/></svg>")'

SFX_GAIN = {"whoosh": -22, "golpe": -15, "sello": -13, "tick": -17, "papel": -16, "lapiz": -18}
PICO_ANTES = {"whoosh": -0.18}
