"""Biblioteca de memes compartida por todos los videos (memes/).

memes/memes.json  (en git)  {"memes": [{id, url, inicio, fin, frase, origen, emocion: [..], uso, tipo: voz|broll,
                                         zoom?, crop?, gamma?, gag?, nota?}]}
memes/fuentes/<id>.mp4      (fuera de git) el video original, bajado con yt-dlp
memes/clips/<id>.mp4        (fuera de git) el corte listo, 1920×1080 30 fps, audio normalizado si es «voz»

En un video: assets/manifest.json → cortes: [{"id": "<id en el video>", "meme": "<id del meme>"}]
y en el guion [clip: <id en el video>]. Los usos se cuentan leyendo los manifiestos de videos/.
"""
import json
import subprocess

from .proyecto import ROOT, die

LIB = ROOT / "memes"
CAT = LIB / "memes.json"


def catalogo():
    return json.loads(CAT.read_text())["memes"] if CAT.exists() else []


def buscar(mid):
    for m in catalogo():
        if m["id"] == mid:
            return m
    die(f"no hay meme «{mid}» en memes/memes.json (./tl memes para ver la lista)")


def clip(mid, force=False):
    """Ruta al corte listo del meme; lo baja y lo corta si falta."""
    from .assets import cortar_archivo
    m = buscar(mid)
    out = LIB / "clips" / f"{mid}.mp4"
    if out.exists() and not force:
        return out
    src = LIB / "fuentes" / f"{mid}.mp4"
    if not src.exists():
        src.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.run(["yt-dlp", "--no-update", "-q", "--no-playlist", "-f", "bv*[height<=1080]+ba/b[height<=1080]",
                            "--merge-output-format", "mp4", "-o", str(src), m["url"]], capture_output=True, text=True)
        if r.returncode or not src.exists():
            die(f"meme {mid}: no se pudo bajar {m['url']}: {r.stderr.strip()[-200:]}")
    out.parent.mkdir(parents=True, exist_ok=True)
    cortar_archivo(src, out, m)
    return out


def usos():
    """{meme_id: [slug de video, …]} a partir de los manifiestos."""
    u = {}
    for f in sorted((ROOT / "videos").glob("*/assets/manifest.json")):
        for c in json.loads(f.read_text()).get("cortes", []):
            if c.get("meme"):
                u.setdefault(c["meme"], []).append(f.parent.parent.name)
    return u


def listar(palabras=()):
    u = usos()
    q = [p.lower() for p in palabras]
    n = 0
    for m in catalogo():
        texto = " ".join([m["id"], m.get("frase", ""), m.get("origen", ""), m.get("uso", ""), *m.get("emocion", [])]).lower()
        if q and not all(p in texto for p in q):
            continue
        n += 1
        vids = u.get(m["id"], [])
        listo = "✓" if (LIB / "clips" / f"{m['id']}.mp4").exists() else "·"
        gag = " · GAG" if m.get("gag") else ""
        print(f"{listo} {m['id']:<22} {m['fin'] - m['inicio']:4.1f} s  {m.get('frase', '')}  ({m.get('origen', '')}){gag}")
        print(f"    {', '.join(m.get('emocion', []))} · {m.get('uso', '')} · usado {len(vids)}×"
              + (f" (último: {vids[-1]})" if vids else ""))
    print(f"{n} memes" + (f" con «{' '.join(palabras)}»" if q else "") + " · ✓ = corte listo en memes/clips/")


def bajar(ids=None, force=False):
    for m in catalogo():
        if ids and m["id"] not in ids:
            continue
        clip(m["id"], force)
