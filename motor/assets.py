"""Assets de un video desde assets/manifest.json (fuente de verdad; los archivos se ignoran en git).

manifest.json
  imagenes:      [{id, archivo: "img/<id>.<ext>", url, pagina, fuente, pin, recorte?}]
                 recorte: true | "hd" | "general" | "persona" | "anime" → assets/img/<id>-recorte.png sin fondo
                 (hd por defecto; con origen: <id de otra imagen>, caja, punto, sam → ver recortar())
                 (skill global remove-background; ./tl assets recortar). En el estilo: AS.img("<id>-recorte", alfa=True).
  fuentes_video: [{id, url}]                         → assets/video/<id>.mp4 (yt-dlp)
  cortes:        [{id, meme: <id de memes/memes.json>}]  → copia el meme de la biblioteca (sin fuente ni tiempos)
                 [{id, fuente, inicio, fin, tipo: voz|voz-alt|broll, zoom?, crop? [x,y,w,h], delogo?/negro? [[x,y,w,h]], vel?, bloque?, nota?}] → assets/video/cortes/<id>.mp4
pin=true marca lo que no se puede volver a bajar (sin URL directa o fuente que puede desaparecer): ./tl assets respaldar.
"""
import json
import shutil
import subprocess
import urllib.request
from pathlib import Path

from .proyecto import CONFIG, ROOT, die

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
RESPALDO = Path(CONFIG.get("respaldo_assets", "~/Documentos/youtube/_respaldo-assets")).expanduser()


def manifest(v):
    f = v.dir / "assets/manifest.json"
    if not f.exists():
        return {"imagenes": [], "fuentes_video": [], "cortes": []}
    return json.loads(f.read_text())


def guardar(v, m):
    f = v.dir / "assets/manifest.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n")


def bajar(url, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": url})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if len(data) < 2000:
        raise ValueError(f"respuesta muy chica ({len(data)} B)")
    out.write_bytes(data)


def medir(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    try:
        w, h = r.stdout.strip().split("\n")[0].split(",")[:2]
        return int(w), int(h)
    except ValueError:
        return 0, 0


def agregar_img(v, iid, url, pagina=None, fuente=None, pin=False):
    """Baja una imagen elegida (de la búsqueda con bx/images-search) y la registra en el manifiesto."""
    m = manifest(v)
    ext = Path(url.split("?")[0]).suffix.lower()
    ext = ext if ext in (".jpg", ".jpeg", ".png", ".webp", ".avif") else ".jpg"
    out = v.a_img / f"{iid}{ext}"
    bajar(url, out)
    if out.suffix in (".webp", ".avif", ".png"):  # el motor trabaja en jpg
        jpg = out.with_suffix(".jpg")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out), "-q:v", "2", str(jpg)], check=True)
        out.unlink()
        out = jpg
    w, h = medir(out)
    m["imagenes"] = [i for i in m["imagenes"] if i["id"] != iid] + [
        {"id": iid, "archivo": f"img/{out.name}", "url": url, "pagina": pagina, "fuente": fuente, "pin": pin, "tam": f"{w}x{h}"}]
    guardar(v, m)
    print(f"✓ {iid}: {w}×{h}" + ("  ⚠ menos de 1000 px de ancho" if w < 1000 else ""))


def fetch(v, solo_img=False):
    m = manifest(v)
    ok = fallo = 0
    for i in m["imagenes"]:
        out = v.dir / "assets" / i["archivo"]
        if out.exists() or i.get("origen"):  # con origen, el archivo lo genera recortar()
            continue
        if not i.get("url"):
            r = RESPALDO / v.slug / i["archivo"]
            if r.exists():
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(r, out)
                ok += 1
            else:
                print(f"  ✗ {i['id']}: sin URL ni respaldo")
                fallo += 1
            continue
        try:
            bajar(i["url"], out)
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  ✗ {i['id']}: {e}")
            fallo += 1
    if not solo_img:
        necesarias = {c.get("fuente") for c in m["cortes"] if not (v.a_cut / f"{c['id']}.mp4").exists()}
        for fv in m["fuentes_video"]:
            out = v.a_vid / f"{fv['id']}.mp4"
            if fv["id"] not in necesarias or out.exists():
                continue
            r = subprocess.run(["yt-dlp", "-q", "--no-playlist", "-f", "bv*[height<=1080]+ba/b[height<=1080]",
                                "--merge-output-format", "mp4", "-o", str(out), fv["url"]], capture_output=True, text=True)
            if r.returncode:
                print(f"  ✗ video {fv['id']}: {r.stderr.strip()[-200:]}")
                fallo += 1
            else:
                ok += 1
    print(f"✓ fetch: {ok} bajados · {fallo} fallaron")


def cortar_uno(v, c):
    out = v.a_cut / f"{c['id']}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()  # por si es un hardlink: no pisar el original
    if c.get("meme"):  # corte de la biblioteca memes/ (ya cortado y normalizado allí)
        from .memes import clip
        shutil.copy2(clip(c["meme"]), out)
        print(f"  ✓ {c['id']} (meme {c['meme']})")
        return
    src = v.a_vid / f"{c['fuente']}.mp4"
    if not src.exists():
        die(f"falta la fuente {src.relative_to(ROOT)} (./tl assets fetch {v.slug})")
    cortar_archivo(src, out, c)


def es_hdr(src):
    """True si el primer stream de video es HDR (HLG o PQ)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer",
                        "-of", "csv=p=0", str(src)], capture_output=True, text=True)
    return any(k in r.stdout for k in ("arib-std-b67", "smpte2084"))


def cortar_archivo(src, out, c):
    """Corta c['inicio']–c['fin'] de src a 1920×1080 30 fps (voz: audio normalizado; broll: con o sin audio)."""
    zoom = c.get("zoom", 1.0) or 1.0
    vf = []
    if es_hdr(src):  # HLG/PQ: HyperFrames pasa a «HDR layered composite» y el render sale sin el DOM (solo los videos)
        vf.append("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
                  "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
    for x, y, w, h in c.get("delogo", []):  # [[x, y, w, h]] en px de la fuente: logos/marcas de resubidas, difuminados
        vf.append(f"delogo=x={x}:y={y}:w={w}:h={h}")
    for x, y, w, h in c.get("negro", []):  # [[x, y, w, h]]: tapa en negro (barras de progreso junto al letterbox)
        vf.append(f"drawbox=x={x}:y={y}:w={w}:h={h}:color=black:t=fill")
    if c.get("crop"):  # [x, y, w, h] en px de la fuente: para letterbox + logos donde «zoom» no alcanza
        x, y, w, h = c["crop"]
        vf.append(f"crop={w}:{h}:{x}:{y}")
    if zoom < -1:  # recorte centrado
        z = -zoom
        vf.append(f"crop=iw/{z}:ih/{z}:(iw-iw/{z})/2:(ih-ih/{z})/2")
    if zoom > 1:  # centrado en x, pegado arriba: saca subtítulos quemados abajo
        vf.append(f"crop=iw/{zoom}:ih/{zoom}:(iw-iw/{zoom})/2:0")
    if c.get("gamma"):  # > 1 aclara sombras y medios sin levantar el negro (escenas oscuras de origen)
        vf.append(f"eq=gamma={float(c['gamma']):.2f}")
    vel = float(c.get("vel") or 1.0)  # < 1: cámara lenta (solo b-roll mudo; alarga tomas muy cortas del tráiler)
    if vel != 1.0:
        vf.append(f"setpts=PTS/{vel}")
    vf += ["scale=1920:1080:force_original_aspect_ratio=increase", "crop=1920:1080", "fps=30", "setsar=1"]
    voz = c.get("tipo", "voz").startswith("voz")
    if vel != 1.0 and voz:
        die(f"{c['id']}: «vel» solo vale para b-roll (una escena con voz no se puede ralentizar)")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{c['inicio']}", "-to", f"{c['fin']}", "-i", str(src),
           "-vf", ",".join(vf), "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p"]
    cmd += (["-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"] if voz
            else (["-an"] if vel != 1.0 else ["-c:a", "aac", "-b:a", "160k", "-ar", "48000"]))
    subprocess.run(cmd + [str(out)], check=True)
    extra = f", ×{vel:g} → {(c['fin'] - c['inicio']) / vel:.1f} s" if vel != 1.0 else ""
    print(f"  ✓ {c['id']} ({c['fin'] - c['inicio']:.1f} s, {c.get('tipo', 'voz')}{extra})")


RMBG = Path(CONFIG.get("rmbg", "~/.claude/skills/remove-background/scripts/rmbg")).expanduser()


def recortar(v, ids=None, force=False):
    """Recortes sin fondo (PNG con alfa) de las imágenes con `recorte` en el manifiesto.

    Sin `origen`: img/<id>.jpg → img/<id>-recorte.png. Con `origen` (id de otra imagen, p. ej. un póster de
    grupo): esa imagen → el `archivo` de la entrada. Modelo `hd` (por defecto): BiRefNet + SAM 2.1 en el
    ejecutor remoto de la skill, con `caja` [x0,y0,x1,y1] y `punto` [x,y] (fracción 0-1) para elegir a UN
    personaje y `sam: false` para usar solo la caja."""
    imgs = {i["id"]: i for i in manifest(v)["imagenes"]}
    pend = [i for i in imgs.values() if i.get("recorte") and (not ids or i["id"] in ids)]
    if not pend:
        return
    if not RMBG.exists():
        die(f"falta la skill remove-background ({RMBG}); instálala con jmfenixdev-skills/install.sh")
    hd, n = [], 0
    for i in pend:
        o = imgs.get(i["origen"]) if i.get("origen") else i
        if o is None:
            print(f"  ✗ {i['id']}: origen «{i['origen']}» no está en el manifiesto")
            continue
        src = v.dir / "assets" / o["archivo"]
        out = v.dir / "assets" / i["archivo"] if i.get("origen") else v.a_img / f"{i['id']}-recorte.png"
        if not src.exists():
            print(f"  ✗ {i['id']}: falta la imagen original (./tl assets fetch)")
            continue
        if out.exists() and not force and not ids and out.stat().st_mtime > src.stat().st_mtime:
            continue
        modelo = i["recorte"] if isinstance(i["recorte"], str) else "hd"
        if modelo == "hd":
            hd.append({"entrada": str(src), "salida": str(out), "caja": i.get("caja"), "punto": i.get("punto"),
                       **({"sam": False} if i.get("sam") is False else {}), "_id": i["id"]})
            continue
        r = subprocess.run([str(RMBG), str(src), "-o", str(out), "--modelo", modelo], capture_output=True, text=True)
        linea = (r.stdout.strip().splitlines() or [r.stderr.strip()])[-1]
        print(f"  {'✓' if r.returncode == 0 else '⚠'} {i['id']} · {linea}")
        n += 1
    if hd:
        tj = v.dir / "build" / "recortes-trabajos.json"
        tj.parent.mkdir(parents=True, exist_ok=True)
        tj.write_text(json.dumps(hd, ensure_ascii=False))
        r = subprocess.run([str(RMBG), "--trabajos", str(tj)], capture_output=True, text=True)
        res = [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]
        if not res:
            print(f"  ✗ motor hd: {r.stderr.strip()[-400:]}")
        for t, x in zip(hd, res):
            ok = not (x.get("aviso") or x.get("error"))
            info = x.get("error") or f"{x.get('tam')} · {x.get('modelo')} · {x.get('ejecutor')}"
            print(f"  {'✓' if ok else '⚠'} {t['_id']} · {info}" + (f" · {x['aviso']}" if x.get("aviso") else ""))
            n += 1
    print(f"✓ {n} recortes (revísalos: manos, capas y armas; un aviso de borde = foto cortada, busca otra)")


def cortar(v, ids=None, force=False):
    for c in manifest(v)["cortes"]:
        if ids and c["id"] not in ids:
            continue
        if (v.a_cut / f"{c['id']}.mp4").exists() and not force and not ids:
            continue
        cortar_uno(v, c)


def verificar(v):
    m = manifest(v)
    problemas = []
    for i in m["imagenes"]:
        p = v.dir / "assets" / i["archivo"]
        if not p.exists():
            problemas.append(f"falta imagen {i['id']}")
            continue
        w, h = medir(p)
        if w < 1000:
            problemas.append(f"imagen chica {i['id']} ({w}×{h})")
    for c in m["cortes"]:
        if not (v.a_cut / f"{c['id']}.mp4").exists():
            problemas.append(f"falta corte {c['id']}")
    sin_url = [i["id"] for i in m["imagenes"] if not i.get("url")]
    print(f"{len(m['imagenes'])} imágenes · {len(m['fuentes_video'])} fuentes de video · {len(m['cortes'])} cortes · "
          f"{len(sin_url)} sin URL (pin)")
    for p in problemas:
        print("  ⚠", p)
    return problemas


def respaldar(v):
    """Copia fuera de git lo marcado pin=true (y las imágenes sin URL) a CONFIG.respaldo_assets/<video>/."""
    m = manifest(v)
    n = 0
    for i in m["imagenes"]:
        if not (i.get("pin") or not i.get("url")):
            continue
        p = v.dir / "assets" / i["archivo"]
        if p.exists():
            d = RESPALDO / v.slug / i["archivo"]
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, d)
            n += 1
    for c in m["cortes"]:
        if c.get("pin") and (v.a_cut / f"{c['id']}.mp4").exists():
            d = RESPALDO / v.slug / "video/cortes" / f"{c['id']}.mp4"
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(v.a_cut / f"{c['id']}.mp4", d)
            n += 1
    print(f"✓ respaldo: {n} archivos en {RESPALDO / v.slug}")


def hoja_fuente(v, fuente, cada=1.0):
    """Hoja de contacto a 1 fps de una fuente de video para elegir tiempos de corte (assets/_hojas/, ignorado)."""
    from .render import hoja
    src = v.a_vid / f"{fuente}.mp4"
    if not src.exists():
        die(f"falta {src.relative_to(ROOT)}")
    return hoja(src, v.dir / "assets/_hojas" / f"{fuente}.jpg", cada=cada, ancho=240, cols=12)
