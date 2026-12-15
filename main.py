"""Write the "Lock the Character, Lock the Look" entry to <output dir>/entry.txt."""

import os
import sys

ENTRY = """\
1 REF SHEET: front/side/back/3-4 turnaround, neutral pose, flat light. Original hero PIP, 10: round face, teal bob #1F8A8A, amber eyes, star freckle L cheek, mustard raincoat #E0A526, red boots #B23A2E, 3 heads tall.
2 SHOT: "PIP ([anchors]), [action], [location], [style], [lighting], [shot size], [camera move], [mood], same outfit as ref."
NEG: "face morph, new outfit, extra fingers, text, watermark, flicker"
3 CONTINUITY: same ref image (or LoRA) + seed every shot; change 1 variable/shot; keep props/background; end frame = next start frame.
4 SOUND: lock 1 voice ID/char; time dialog (0:00-0:03); lip-sync after picture lock; ambience > music (-18 LUFS) > SFX on actions.
5 QC/EXPORT: check face vs ref, hands, audio drift <2 frames; deflicker, upscale, interpolate; export 1080x1920, 24fps, -14 LUFS.
FIX: face drifts > re-add ref + anchors; outfit changes > name hex; lips off > shorten line; jitter > lower motion."""

MAX_CHARS = 1000


def main() -> None:
    # Refuse to write anything the competition gate would reject.
    if not ENTRY.strip():
        sys.exit("entry is empty")
    if len(ENTRY) > MAX_CHARS:
        sys.exit(f"entry is {len(ENTRY)} characters, limit is {MAX_CHARS}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
