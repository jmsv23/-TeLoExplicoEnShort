"""List scene intervals over the requested limit using the built voice timeline."""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from motor.build import Seccion
from motor.proyecto import Video

video = Video("025-2026-12-dune-1-y-2-resumen")
piece = sys.argv[1] if len(sys.argv) > 1 else "largo"
limit = float(sys.argv[2]) if len(sys.argv) > 2 else (1.5 if piece.startswith("short") else 4.0)
timeline = json.loads((video.build / f"timeline-{piece}.json").read_text())
scene_path = video.dir / "escenas" / f"{piece}.py"
spec = importlib.util.spec_from_file_location(f"scene_{piece.replace('-', '_')}", scene_path)
scene = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scene)
trans = {"corte": 0, "fundido": .48, "deslizar": .7, "zoom": .7, "telon": .9}
bad = 0
for section in timeline["sections"]:
    S = Seccion(section, timeline["beats"], video.tts_text)
    getattr(scene, section["id"].replace("-", "_"))(S)
    shots = sorted(S.shots, key=lambda sh: sh["t"])
    for i, sh in enumerate(shots):
        end = (shots[i + 1]["t"] + trans.get(shots[i + 1]["entrada"], 0) + .05
               if i + 1 < len(shots) else S.t1 + .4)
        sh["end"] = end
        if sh["tipo"] == "clip":
            S.clip_beat(sh["p"]["clip"])
        if end - sh["t"] > limit + 1e-6:
            bad += 1
            label = (sh["p"].get("tag") or sh["p"].get("dato") or sh["p"].get("titulo")
                     or sh["p"].get("nombre") or sh["p"].get("svg") or sh["p"].get("clip") or "")
            print(f"{section['id']} {sh['t']:.2f}-{end:.2f} {end-sh['t']:.2f}s {sh['tipo']} {label}")
if not bad:
    print(f"OK: 0 planos > {limit:g}s ({piece})")
sys.exit(1 if bad else 0)
