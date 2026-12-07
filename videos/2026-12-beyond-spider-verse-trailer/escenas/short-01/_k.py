"""Kit vertical (1080x1920): mismas funciones que el largo con la caja a pantalla completa."""
from esc_largo._k import toma as _toma, foto, tag as _tag, clipsc as _clipsc, cuadro  # noqa: F401

FULLV = (0, 0, 1080, 1920)


def toma(s, name, tid, hasta, **k):
    k.setdefault("box", FULLV)
    return _toma(s, name, tid, hasta, **k)


def tag(s, k, at, out=None, x=260, y=330):
    return _tag(s, k, at, out, x, y)


def clipsc(S, i=0, **k):
    k.setdefault("box", FULLV)
    k.setdefault("etiqueta", None)
    return _clipsc(S, i, **k)
