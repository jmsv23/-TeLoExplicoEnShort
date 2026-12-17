"""Helpers de escena local para el Short Russo, en el motor comic."""
from __future__ import annotations

import subprocess
from pathlib import Path

import lib_h as H

VUELA = "spot-steve-vuela.mp4"
TRONO = "spot-trono.mp4"
ENDGAME = "endgame-mjolnir.mp4"
TRAILER = "trailer-final.mp4"
FULL = (0, 0, 1080, 1920)


def frame(src: str, seconds: float, name: str, *, crop: str | None = None) -> str:
    """Extrae un fotograma de las fuentes locales; crop opcional elimina bandas/rótulos."""
    rel = f"frames/{name}.jpg"
    dest = H.MOTION / H.IMG / rel
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{seconds:.3f}", "-i",
               str(H.MOTION / "assets/video" / src), "-frames:v", "1"]
        if crop:
            cmd += ["-vf", crop]
        cmd += ["-q:v", "3", str(dest), "-y"]
        subprocess.run(cmd, check=True)
    return rel


def tag(s, txt, at, color="multi", x=260, y=310, size=48, out=None):
    return s.sello(f"tag-{txt.lower().replace(' ', '-')}-{int(at*100)}", txt, x, y, at,
                   color=color, rot=-5, size=size, out=out)


def photo(s, name, file, at, *, box=(40, 260, 1000, 1000), pos="50% 50%", frm="B", rot=0):
    l, t, w, h = box
    return s.img(name, file, l, t, w, h, at, frm=frm, pos=pos, rot=rot)


def photo_contain(s, name, file, at, *, box=(40, 460, 1000, 560), bg="tinta"):
    l, t, w, h = box
    inner = (f'<img src="assets/img/{file}" style="position:absolute;inset:0;width:100%;height:100%;'
             f'object-fit:contain;display:block" />')
    return s.panel(name, inner, l, t, w, h, bg, 0, at, "B", sfx=False)


def live(s, name, src, media_in, at, duration, *, pos="50% 50%", scale=1.12,
         origin="50% 50%", brightness=1.0):
    s.video(name, src, media_in, at, duration, *FULL, pos=pos, frm="B", slam=False,
            out=False, bg="transparent")
    s.raw(f'<style>#{s.id(name)}-v{{transform:scale({scale});transform-origin:{origin};'
          f'filter:brightness({brightness})}}</style>')
    return s


def motion_frame(s, name, src, seconds, at, *, crop=None, box=FULL, pos="50% 50%", kb=None):
    rel = frame(src, seconds, name, crop=crop)
    l, t, w, h = box
    s.img(name, rel, l, t, w, h, at, frm="B", pos=pos)
    if kb:
        s.kenburns(name, at + 0.05, kb, scale=1.14)
    return s
