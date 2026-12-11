"""Runs inside the Kokoro virtual environment. Loads the model once, then reads every take.

stdin : {"device": "cpu", "repo": "hexgrad/Kokoro-82M",
         "takes": [{"text": "...", "voice": "af_heart", "speed": 1.0, "out": "/abs/path.wav"}, ...]}
stdout: one JSON event per line: {"event": "loaded", "secs": ..} / {"event": "done", "take": {...}}
"""
import json
import sys
import time
import warnings

warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402
from kokoro import KModel, KPipeline  # noqa: E402

SR = 24000


def emit(ev):
    print(json.dumps(ev, ensure_ascii=False), flush=True)


def main():
    req = json.load(sys.stdin)
    repo = req.get("repo", "hexgrad/Kokoro-82M")
    device = req.get("device") or "cpu"
    t0 = time.time()
    model = KModel(repo_id=repo).to(device).eval()
    emit({"event": "loaded", "secs": round(time.time() - t0, 1)})
    pipes = {}
    for take in req["takes"]:
        t = time.time()
        try:
            lang = take["voice"][0]  # the voice name decides the pronunciation rules
            if lang not in pipes:
                pipes[lang] = KPipeline(lang_code=lang, repo_id=repo, model=model)
            parts = [np.asarray(r.audio) for r in pipes[lang](take["text"], voice=take["voice"], speed=take["speed"])
                     if r.audio is not None]
            if not parts:
                raise RuntimeError("no audio produced")
            audio = np.concatenate(parts)
            sf.write(take["out"], audio, SR)
            emit({"event": "done", "take": {**take, "ok": True, "secs": round(time.time() - t, 2),
                                            "audio_secs": round(len(audio) / SR, 2)}})
        except Exception as e:  # report and continue with the next take
            emit({"event": "done", "take": {**take, "ok": False, "error": f"{type(e).__name__}: {e}"}})


if __name__ == "__main__":
    main()
