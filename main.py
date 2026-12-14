"""A dense, reusable formula for keeping an animated character on-model."""

import os
from pathlib import Path

FORMULA = (
    "1 LOCK: reference sheet (front, three-quarter, profile, 6 expressions) "
    "for [NAME]: [age/build], [face marks], [hair], [outfit + palette hex], "
    "[prop]. Paste anchors verbatim into every prompt, attach sheet as "
    "character ref, one seed, LoRA 0.8 if supported.\n"
    "2 SHOT: '[anchors] + [action/emotion] in [place, time], [shot size, lens, "
    "camera move], [lighting], [style: soft 3D, warm rim light]; negative: "
    "extra fingers, changed hair/outfit, new characters, text, flicker.'\n"
    "3 CONTINUITY: never redesign wardrobe, prop, background; match screen "
    "direction, eyeline, prop hand; end each shot on the pose the next starts "
    "from; regenerate drifted frames.\n"
    "4 SOUND: one voice profile [age, accent, pace], same voice clone every "
    "line, max 2.5 words/sec, lip-sync pass, room tone + [music mood] -18dB, "
    "SFX only on visible actions.\n"
    "5 FINISH: upscale 2x, 24fps, deflicker, repair hands/faces, export "
    "1080x1920 H.264.\n"
    "FIX: face drift -> raise ref weight; outfit change -> anchors first; "
    "bad lips -> shorten line."
)


def run() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
