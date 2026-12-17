"""Piezas comunes de «La escena filtrada de Brand New Day».

Las imágenes de la escena son recreaciones generadas con Codex (assets/img/<id>.jpg); NO hay metraje filtrado.
tag(s, k, at)               sello de estado arriba a la izquierda
still(s, name, f, box, at, kb)   imagen con ken burns hasta kb
full(s, name, f, at, kb)    imagen a pantalla casi completa dentro de viñeta
clipsc(S, i, ...)           escena del i-ésimo clip CON AUDIO de la sección (clip oficial)
REC                         etiqueta para las recreaciones
"""
I = ""
FR = "fr/"
REC = "RECREACIÓN"

ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "F": ("FILTRACIÓN", "rojo")}
_n = [0]
FULL = (130, 60, 1660, 934)


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 230, 90, at, color=col, rot=-5, size=42, out=out)
    return s


def frame(t, src):
    """fotograma completo de la fuente en t → archivo relativo a IMG (cacheado)."""
    import subprocess
    from lib_h import MOTION, IMG
    name = f"f-{src.replace('/', '_')[:-4]}-{t:.2f}.jpg"
    dst = MOTION / IMG / FR / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return FR + name


def clipsc(S, i, bg="tinta", enter="ink", box=FULL, cap=None, cap_at=0.8, tag_txt="CLIP OFICIAL"):
    c = S.clip(i)
    s = S.scene(c["start"] - 0.3, bg=bg, enter=enter)
    l, t, w, h = box
    d = c["end"] - c["start"]
    src = c["src"]
    s.panel(f"fa{i}", f'<img src="assets/img/{frame(c["in"] + 0.05, src)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, s.start + 0.02, "B")
    s.panel(f"fz{i}", f'<img src="assets/img/{frame(c["in"] + d - 0.08, src)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, None, "B", sfx=False)
    s.js.append(f'tl.fromTo(q("#{s.id(f"fz{i}")}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(c["end"] - 0.02)});')
    s.video(f"clip{i}", src, c["in"], c["start"], d, l, t, w, h, tag=tag_txt, frm="B", slam=False, bg="transparent")
    if cap:
        s.cap(f"cap{i}", cap, c["start"] + cap_at, left=60, top=60, width=900)
    return s, c


def still(s, name, f, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, I + f + ".jpg", l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s


def full(s, name, f, at, kb, frm="B", pos="50% 45%", scale=1.14, x=0, y=0, label=None):
    return still(s, name, f, FULL, at, kb=kb, frm=frm, pos=pos, scale=scale, x=x, y=y, label=label)
