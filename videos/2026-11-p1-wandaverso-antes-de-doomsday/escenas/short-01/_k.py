"""Helpers verticales (1080x1920) de los shorts de p1. short-02 importa este módulo."""
ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "K": ("EN LOS CÓMICS", "doom"), "F": ("FILTRACIÓN", "rojo")}
_n = [0]
TAGS = {"vq-poscreditos-limpio.mp4": "POSCRÉDITOS · VISIONQUEST", "vq-ep8-clip.mp4": "VISIONQUEST · EP. 8"}


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 270, 330, at, color=col, rot=-5, size=46, out=out)
    return s


def still(s, name, i, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, i + ".jpg", l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s


def frame(src, t):
    import subprocess
    from lib_h import MOTION, IMG
    name = f"fr/{src.replace('.mp4', '')}-{t:.2f}.jpg"
    dst = MOTION / IMG / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return name


def clipsc(S, i, bg="tinta", enter="ink", box=(0, 420, 1080, 1080)):
    """clip con audio en vertical: banda central grande (recorte cover), con fotogramas congelados detrás."""
    c = S.clip(i)
    s = S.scene(c["start"] - 0.25, bg=bg, enter=enter)
    l, t, w, h = box
    d = c["end"] - c["start"]
    for k, (ft, at) in enumerate([(c["in"] + 0.05, s.start + 0.02), (c["in"] + d - 0.08, None)]):
        s.panel(f"f{k}{i}", f'<img src="assets/img/{frame(c["src"], ft)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, at, "B", sfx=False)
    s.js.append(f'tl.fromTo(q("#{s.id(f"f1{i}")}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(c["end"] - 0.02)});')
    s.video(f"clip{i}", c["src"], c["in"], c["start"], d, l, t, w, h, tag=TAGS.get(c["src"]), frm="B", slam=False, bg="transparent")
    return s, c
