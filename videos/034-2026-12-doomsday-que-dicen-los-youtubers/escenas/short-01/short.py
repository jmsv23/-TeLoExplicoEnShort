"""SHORT · la crítica (48 %) contra los youtubers: «la amé» / «no les alcanzó» / «me gustó pero no me mató» → ¿a quién le crees?
Segundo 0: Doom + tomate podrido + «¿Y LOS YOUTUBERS?» enorme, sin animación de entrada. Cierra en bucle con la misma pregunta."""
import subprocess

from lib_h import IMG, MOTION

INK = "#0B0B14"
RT = (f'<img src="{IMG}cap-rt-48.png" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff" />')
CLIPS = [("hdc", "HABLEMOS DE CINE", "A FAVOR", "heroe"), ("fdf", "FUERA DE FOCO", "EN CONTRA", "rojo"), ("andru", "ANDRU", "MIXTA", "multi")]


def frame(src, t):
    name = f"f-{src.replace('/', '_')[:-4]}-{t:.2f}.jpg"
    dst = MOTION / IMG / "fr" / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return "fr/" + name


def av(key, size):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;overflow:hidden;border:8px solid {INK};'
            f'background:#fff;box-shadow:10px 10px 0 {INK}"><img src="{IMG}av-{key}.jpg" style="width:100%;height:100%;object-fit:cover" /></div>')


def build(S):
    t0 = S.t0
    s = S.scene(t0, bg="tinta", enter="cut", color="doom")
    s.img("dp", "doom-poster.jpg", 0, 0, 1080, 1920, None, frm="B", pos="50% 22%")
    s.kenburns("dp", t0 + 0.05, S.clip(0)["start"], scale=1.15)
    s.panel("rt", RT, 90, 400, 900, 262, "#ffffff", -4, None, "L")
    s.text("p48", "48 %", "ttl", "rojo", 760, 820, t0 + 0.02, size=200, rot=-6, misreg=True, sfx=False)
    s.text("q", "¿Y LOS YOUTUBERS?", "ttl", "amarillo", 540, 1500, t0 + 0.02, size=128, rot=-4, misreg=True, sfx=False)
    s.sfx("braam", t0 + 0.02, -6)
    s.zoom(t0 + 0.05, 1.06)
    t = S.w("que ya la vieron")
    s.shake("rt", t, amp=14)

    for i, (key, canal, ver, col) in enumerate(CLIPS):
        c = S.clip(i)
        s = S.scene(c["start"] - 0.2, bg=("heroe", "rojo", "multi")[i], enter="cut")
        s.img(f"f{i}", frame(c["src"], c["in"] + 0.05), 0, 620, 1080, 608, None, frm="B", pos="50% 40%")
        s.video(f"v{i}", c["src"], c["in"], c["start"], c["end"] - c["start"], 0, 620, 1080, 608, tag=canal, frm="B",
                slam=False, bg="transparent")
        s.obj(f"a{i}", av(key, 220), 540, 500, s.start + 0.05, how="pop", rot=-5)
        s.text(f"n{i}", canal, "kw", "amarillo", 540, 1330, s.start + 0.1, size=76, rot=-2, sfx=False)
        s.sello(f"s{i}", ver, 540, 1560, c["start"] + 0.6, color=col, rot=-8, size=110)

    s = S.scene(S.w("la ama", -0.35), bg="papel", enter="whip")
    for k, (key, lab, col, w) in enumerate([("hdc", "LA AMA", "#1E5BFF", "la ama"), ("fdf", "LA REPRUEBA", "#E8212B", "una la reprueba"),
                                            ("andru", "BUENA, PERO", "#8A2BE2", "la mayoría")]):
        t = s.start + 0.1 if k == 0 else S.w(w)
        s.obj(f"b{k}", av(key, 290) + f'<div style="margin-top:14px;background:{col};color:#FFF3D6;font:400 54px/1 Anton;'
              f'padding:8px 16px;text-align:center;border:5px solid {INK}">{lab}</div>', 200 + k * 340, 760, t, how="pop", rot=(-4, 4, -3)[k])
    t = S.w("buena, pero")
    s.text("bp", "BUENA, PERO.", "ttl", "rojo", 540, 1300, t, size=160, rot=-5, misreg=True)

    s = S.scene(S.w("Entonces"), bg="tinta", enter="cut", color="doom")
    s.img("dp2", "doom-poster.jpg", 0, 0, 1080, 1920, s.start + 0.02, frm="B", pos="50% 22%")
    s.kenburns("dp2", s.start + 0.1, S.t1, scale=1.12)
    t = S.w("a quién le crees")
    s.text("ql", "¿A QUIÉN LE CREES?", "ttl", "amarillo", 540, 560, t, size=120, rot=-4, misreg=True)
    t = S.w("A la crítica")
    s.panel("rt2", RT, 90, 900, 900, 262, "#ffffff", -4, t, "L")
    t = S.w("a los youtubers")
    s.text("yt", "¿O A LOS YOUTUBERS?", "kw", "papel", 540, 1500, t, size=96, rot=-3)
