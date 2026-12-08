"""Genera remotion/props_<data>.json per NativeReel con tagli a tempo.
Uso: python -I .claude/scripts/make_props.py spec.json > remotion/props_2026-11-17.json
spec.json:
{
 "beat": 0.484, "music": {"src":"music_x.mp3","start":0.245,"volume":0.85},
 "clips": [["01_a.mp4", 0.0, 4, 0], ["02_b.mp4", 1.0, 2, 0.35]],   # [file, start s, battiti, volume audio clip]
 "hook": "text", "hook_beats": 6, "cta": "text", "cta_beats": 5
}
Regole (valida_stile.py le controlla): 9-18 s, >=5 tagli, 2 testi (hook + CTA), CTA nell'ultimo taglio.
"""
import json, sys
s = json.load(open(sys.argv[1]))
B = s["beat"]
clips = [{"src": c[0], "start": c[1], "seconds": round(c[2] * B, 3), "volume": c[3] if len(c) > 3 else 0} for c in s["clips"]]
tot = round(sum(c["seconds"] for c in clips), 3)
props = {
    "clips": clips,
    "texts": [
        {"text": s["hook"], "from": 0, "to": round(s.get("hook_beats", 6) * B, 3), "y": 0.24},
        {"text": s["cta"], "from": round(tot - s.get("cta_beats", 5) * B, 3), "to": tot, "y": 0.4},
    ],
    "grain": 0.03,
    "music": s["music"],
}
print(json.dumps(props, indent=2))
print(f"# durata totale {tot}s", file=sys.stderr)
