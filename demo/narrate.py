"""Voice each narration segment with Kokoro TTS and write subtitles.

    python narrate.py MODEL_DIR OUT_DIR [voice]

Reads narration.json (start/end window in seconds, text). Writes OUT_DIR/seg_N.wav, a
timing file OUT_DIR/segments.json, and narration.srt next to this script. A segment
that is too long for its window is re-voiced slightly faster (up to 1.2x).
"""
import json, re, sys
from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro

HERE = Path(__file__).parent
model_dir, out = Path(sys.argv[1]), Path(sys.argv[2])
voice = sys.argv[3] if len(sys.argv) > 3 else "af_heart"
out.mkdir(parents=True, exist_ok=True)
tts = Kokoro(str(model_dir / "kokoro-v1.0.onnx"), str(model_dir / "voices-v1.0.bin"))


def chunks(text, limit=84):
    """Subtitle lines: split at sentence ends, then at commas/colons, to at most ~limit chars."""
    out = []
    for sent in re.split(r"(?<=[.!?])\s+", text):
        while len(sent) > limit:
            cut = max(sent.rfind(p, 0, limit) for p in (", ", ": ", "; "))
            cut = cut + 1 if cut > 20 else sent.rfind(" ", 0, limit)
            out.append(sent[:cut].strip()); sent = sent[cut:].strip()
        out.append(sent)
    return [c for c in out if c]


def ts(t):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h:02}:{m:02}:{s:06.3f}".replace(".", ",")


segs, srt, n = json.loads((HERE / "narration.json").read_text()), [], 1
for i, seg in enumerate(segs):
    window = seg["end"] - seg["start"]
    speed = 1.0
    while True:
        audio, rate = tts.create(seg["text"], voice=voice, speed=speed, lang="en-us")
        dur = len(audio) / rate
        if dur <= window or speed >= 1.2:
            break
        speed = round(min(1.2, speed * dur / window + 0.01), 3)
    sf.write(out / f"seg_{i}.wav", audio, rate)
    seg |= {"dur": round(dur, 2), "speed": speed}
    print(f"seg {i}: {dur:5.1f}s in {window:4.1f}s window, speed {speed}")
    # subtitle timing: each line gets time in proportion to its length
    lines = chunks(seg["text"])
    total, t = sum(len(l) for l in lines), seg["start"]
    for line in lines:
        d = dur * len(line) / total
        srt.append(f"{n}\n{ts(t)} --> {ts(t + d)}\n{line}\n"); n += 1; t += d

(out / "segments.json").write_text(json.dumps(segs, indent=1))
(HERE / "narration.srt").write_text("\n".join(srt))
print(f"{n - 1} subtitle lines")
