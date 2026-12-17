"""Progreso de ./tl render → videos/<slug>/build/render/.progreso.json (lo leen el mod de Claude Code y el agente).

    with progreso.seguir(v, piezas, draft):      # abre la cola; al salir deja paso "listo" o "error"
        progreso.pieza("largo", total)           # la pieza de la cola que empieza
        progreso.paso("mezcla", total)           # video | mezcla | personaje | credito | pantalla-final
        progreso.avance(120)                     # cuadros hechos del paso actual
Sin seguir() abierto (por ejemplo en ./tl preview) las demás funciones no hacen nada.
Un hilo reescribe el archivo cada segundo: si «actualizado» se queda viejo sin «listo» ni «error», el proceso murió.
"""
import json
import subprocess
import threading
import time
from contextlib import contextmanager
from datetime import datetime

CADA_S = 1.0
_act = None


def _ahora():
    return datetime.now().isoformat(timespec="seconds")


class _Progreso:
    def __init__(self, v, piezas, draft):
        self.f = v.build / "render" / ".progreso.json"
        self.f.parent.mkdir(parents=True, exist_ok=True)
        self.lock = threading.Lock()
        self.fin = threading.Event()
        self.t0 = None  # (instante, cuadros) del primer avance: la velocidad no cuenta el arranque de Chrome
        self.d = {"video": v.slug, "pieza": piezas[0] if piezas else None, "modo": "draft" if draft else "final",
                  "paso": "video", "cola": list(piezas), "cuadros": 0, "total": None, "pct": 0.0, "eta_s": None,
                  "inicio": _ahora(), "actualizado": _ahora()}

    def poner(self, **k):
        with self.lock:
            self.d.update(k)
            self._escribir()

    def _escribir(self):
        self.d["actualizado"] = _ahora()
        tmp = self.f.with_suffix(".tmp")
        try:  # el progreso nunca debe tumbar un render
            tmp.write_text(json.dumps(self.d, ensure_ascii=False, indent=1) + "\n")
            tmp.replace(self.f)
        except OSError:
            pass

    def latir(self):
        while not self.fin.wait(CADA_S):
            self.poner()

    def empezar_paso(self, **k):
        with self.lock:
            self.t0 = None
            self.d.update(cuadros=0, pct=0.0, eta_s=None, inicio=_ahora(), **k)
            self._escribir()

    def avance(self, cuadros, total=None):
        with self.lock:  # solo memoria: lo escribe el hilo
            d, t = self.d, time.monotonic()
            d["total"] = total = total or d["total"]
            d["cuadros"] = cuadros = min(cuadros, total) if total else cuadros
            if self.t0 is None:
                self.t0 = (t, cuadros)
            if total:
                d["pct"] = round(100 * cuadros / total, 1)
                seg, hechos = t - self.t0[0], cuadros - self.t0[1]
                if seg >= 1 and hechos > 0:
                    d["eta_s"] = round((total - cuadros) * seg / hechos)


@contextmanager
def seguir(v, piezas, draft=False):
    global _act
    p = _act = _Progreso(v, piezas, draft)
    p.poner()
    hilo = threading.Thread(target=p.latir, daemon=True)
    hilo.start()
    final = {"paso": "listo", "pct": 100.0, "eta_s": 0}
    try:
        yield
    except BaseException as e:  # también die() (SystemExit) y Ctrl-C
        final = {"paso": "error", "eta_s": None, "error": _mensaje(e), "paso_fallido": p.d["paso"]}
        raise
    finally:
        _act = None
        p.fin.set()
        hilo.join()
        p.poner(**final)


def _mensaje(e):
    if isinstance(e, KeyboardInterrupt):
        return "cancelado"
    if isinstance(e, subprocess.CalledProcessError):
        return f"{e.cmd[0]} terminó con código {e.returncode}"
    return str(getattr(e, "msg", None) or e or type(e).__name__)[-600:]


def pieza(pid, total=None):
    if _act:
        _act.empezar_paso(pieza=pid, paso="video", total=total)


def paso(nombre, total=None):
    if _act:
        _act.empezar_paso(paso=nombre, total=total)


def avance(cuadros, total=None):
    if _act:
        _act.avance(cuadros, total)


def ffmpeg(cmd):
    """subprocess.run(cmd, check=True) que además reporta los cuadros ya escritos."""
    cmd = [cmd[0], "-progress", "pipe:1", *cmd[1:]]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True) as p:
        try:
            for linea in p.stdout:
                k, _, val = linea.strip().partition("=")
                if k == "frame" and val.strip().isdigit():
                    avance(int(val))
        except BaseException:
            p.kill()
            raise
    if p.returncode:
        raise subprocess.CalledProcessError(p.returncode, cmd)
