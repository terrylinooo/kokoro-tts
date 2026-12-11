#!/usr/bin/env python3
"""kokoro-tts CLI: read text aloud on your own computer with Kokoro-82M (54 built-in voices, 8 languages).

Subcommands
  doctor            Read-only check: system, tools, what is installed.
  setup             Show an install plan; with --yes, install the runtime and download the model.
  voices            List the 54 built-in voices.
  say               Read text with one or more built-in voices (offline, after setup).

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
The model runs inside its own virtual environment (scripts/worker.py).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_VERSION = "0.2.0"
SKILL_NAME = "kokoro-tts"
SKILL_DIR = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get("KOKORO_TTS_HOME") or os.environ.get("KOKORO_HOME")
            or Path.home() / ".local/share/kokoro-tts").expanduser()
VENV = HOME / ".venv"
PY = VENV / "bin" / "python"
STATE = HOME / "state.json"
HF_HOME = Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).expanduser()
REPO = "hexgrad/Kokoro-82M"
SR = 24000

PKGS = ["kokoro>=0.9.4", "misaki[en,ja,zh]>=0.9.4", "soundfile",
        "en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/"
        "en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl"]
TORCH_CPU_INDEX = "https://download.pytorch.org/whl/cpu"
# Intel Macs: PyTorch 2.2.2 is the last macOS x86-64 build; it needs NumPy 1.x and a transformers
# release that still accepts torch 2.2.
INTEL_MAC_PINS = ["torch==2.2.2", "numpy<2", "transformers<4.57"]

# Official voice list. First letter = language, second = gender (f female, m male).
VOICES = {
    "a": ("American English", "af_alloy af_aoede af_bella af_heart af_jessica af_kore af_nicole af_nova af_river "
                              "af_sarah af_sky am_adam am_echo am_eric am_fenrir am_liam am_michael am_onyx am_puck am_santa"),
    "b": ("British English", "bf_alice bf_emma bf_isabella bf_lily bm_daniel bm_fable bm_george bm_lewis"),
    "j": ("Japanese", "jf_alpha jf_gongitsune jf_nezumi jf_tebukuro jm_kumo"),
    "z": ("Mandarin Chinese", "zf_xiaobei zf_xiaoni zf_xiaoxiao zf_xiaoyi zm_yunjian zm_yunxi zm_yunxia zm_yunyang"),
    "e": ("Spanish", "ef_dora em_alex em_santa"),
    "f": ("French", "ff_siwis"),
    "h": ("Hindi", "hf_alpha hf_beta hm_omega hm_psi"),
    "i": ("Italian", "if_sara im_nicola"),
    "p": ("Brazilian Portuguese", "pf_dora pm_alex pm_santa"),
}
ALL_VOICES = [v for _, vs in VOICES.values() for v in vs.split()]
LANG_ALIASES = {"en": "a", "en-us": "a", "en-gb": "b", "ja": "j", "zh": "z", "es": "e", "fr": "f", "hi": "h",
                "it": "i", "pt": "p", "pt-br": "p"}


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def save_state(st: dict) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=2))


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "line"


def model_snapshot() -> Path | None:
    snaps = HF_HOME / "hub" / ("models--" + REPO.replace("/", "--")) / "snapshots"
    for s in sorted(snaps.glob("*")) if snaps.exists() else []:
        if (s / "kokoro-v1_0.pth").exists():
            return s
    return None


def cached_voices() -> list[str]:
    snap = model_snapshot()
    return sorted(p.stem for p in (snap / "voices").glob("*.pt")) if snap else []


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        info["ram_gb"] = None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    info["tools"] = {t: bool(shutil.which(t)) for t in ("uv", "ffmpeg")}
    nvidia = bool(shutil.which("nvidia-smi")) and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0
    info["gpus"] = ["nvidia"] if nvidia else (["apple-mps"] if (info["os"], info["arch"]) == ("Darwin", "arm64") else [])
    if info["os"] == "Windows":
        info["recommended"] = "none"
        info["why"] = "Native Windows is not supported. Install WSL2 (Ubuntu), run your agent inside Ubuntu and use this skill there."
    elif info["os"] == "Darwin" and info["arch"] == "arm64":
        info["recommended"] = "mps"
        info["why"] = "Apple Silicon: Kokoro runs on the GPU through PyTorch MPS (cpu also works)."
    elif info["os"] == "Darwin":
        info["recommended"] = "cpu"
        info["why"] = "Intel Mac: Kokoro runs on the CPU."
    else:
        info["recommended"] = "cpu"
        info["why"] = "Kokoro is fast on a CPU (about 2 s per line on a 6-core laptop), so CPU is the default."
    return info


def installed() -> dict:
    runtime = PY.exists()
    ok = runtime and run([str(PY), "-c", "import kokoro, misaki, soundfile"], capture_output=True).returncode == 0
    cached = cached_voices()
    return {"runtime": runtime, "packages_ok": ok, "model": model_snapshot() is not None,
            "voices_cached": len(cached), "voices_total": len(ALL_VOICES),
            "device": load_state().get("device", "cpu")}


def cmd_doctor(a) -> int:
    info = detect()
    inst = installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "home": str(HOME), "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL_NAME} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none needed (CPU is the default)'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Runtime    {HOME}")
    if not inst["runtime"]:
        say("Installed  nothing yet. Run setup.")
    else:
        say(f"Packages   {'OK' if inst['packages_ok'] else 'BROKEN (run setup --yes again)'}")
        say(f"Model      {'downloaded' if inst['model'] else 'MISSING (run setup --yes)'}, "
            f"voices {inst['voices_cached']}/{inst['voices_total']} downloaded")
        say(f"Device     {inst['device']}")
    say(f"Suggested  {info['recommended']}: {info['why']}")
    return 0


# ---------------------------------------------------------------- setup
def torch_install(backend: str, info: dict) -> tuple[str, list[str], list[str]]:
    """(description, torch install args, extra pins for the Kokoro packages)."""
    if info["os"] == "Darwin":
        if info["arch"] != "arm64":
            return "torch 2.2.2 for Intel macOS from PyPI, with numpy<2 and transformers<4.57", INTEL_MAC_PINS, INTEL_MAC_PINS[1:]
        return "torch from PyPI (macOS build with MPS)", ["torch"], []
    if backend == "cpu":
        return f"torch from the PyTorch CPU index ({TORCH_CPU_INDEX})", ["--index-url", TORCH_CPU_INDEX, "torch"], []
    return "torch from PyPI (CUDA build)", ["torch"], []


def plan(backend: str, info: dict) -> dict:
    torch_src = torch_install(backend, info)[0]
    mac = info["os"] == "Darwin"
    env_label = "macOS" if mac else ("CPU" if backend == "cpu" else "CUDA")
    return {
        "backend": backend, "home": str(HOME),
        "writes": [str(HOME), str(HF_HOME)],
        "steps": [
            f"uv venv --python 3.11 {VENV}",
            f"install {torch_src}",
            "install " + ", ".join(p.split(" @ ")[0] for p in PKGS),
            f"download {REPO} (model weights + all {len(ALL_VOICES)} voices) into the Hugging Face cache",
            "read one test line to check that everything works",
        ],
        "downloads": [
            {"what": f"Python environment (PyTorch {env_label}, kokoro, misaki)",
             "approx_gb": 2.2 if backend == "cpu" or mac else None},
            {"what": f"{REPO} weights and voices", "approx_gb": 0.35},
        ],
        "notes": ["The model is public: no Hugging Face account needed.",
                  "macOS tools: brew install uv ffmpeg (ffmpeg trims and converts the output)." if mac else
                  "The torch CPU build keeps the environment small; the default Linux torch pulls CUDA and takes several GB more."
                  if backend == "cpu" else "The CUDA build of torch is several GB."],
    }


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:")
    for d in p["downloads"]:
        say(f"  - {d['what']} ({'~' + str(d['approx_gb']) + ' GB' if d.get('approx_gb') else 'several GB'})")
    for n in p["notes"]:
        say(f"Note: {n}")


def uv_pip(*args: str) -> None:
    r = run(["uv", "pip", "install", "-q", "-p", str(PY), *args])
    if r.returncode != 0:
        raise SystemExit("package install failed (see output above)")


def cmd_setup(a) -> int:
    info = detect()
    if info["os"] == "Windows":
        raise SystemExit(info["why"])
    backend = info["recommended"] if a.backend == "auto" else a.backend
    if backend == "cuda" and info["os"] == "Darwin":
        raise SystemExit("CUDA is not available on macOS. Use --backend auto.")
    if backend == "mps" and (info["os"], info["arch"]) != ("Darwin", "arm64"):
        raise SystemExit("mps needs a Mac with Apple Silicon.")
    p = plan(backend, info)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    if not shutil.which("uv"):
        raise SystemExit("uv is required: https://docs.astral.sh/uv/")
    if not shutil.which("ffmpeg"):
        say("Warning: ffmpeg is missing. Generation will keep raw WAV files only until you install it.")
    HOME.mkdir(parents=True, exist_ok=True)
    if not PY.exists():
        run(["uv", "venv", "-q", "--python", "3.11", str(VENV)], check=True)
    _, torch_args, pins = torch_install(backend, info)
    uv_pip(*torch_args)
    uv_pip(*PKGS, *pins)
    say(f"Downloading {REPO} ...")
    r = run([str(PY), "-c", "from huggingface_hub import snapshot_download as s; "
             f"s('{REPO}', allow_patterns=['config.json', 'kokoro-v1_0.pth', 'voices/*'])"])
    if r.returncode != 0:
        raise SystemExit("model download failed (network?)")
    save_state({"device": backend, "skill_version": SKILL_VERSION,
                "installed_at": dt.datetime.now().isoformat(timespec="seconds")})
    say("Testing with one short line ...")
    test = HOME / "selftest.wav"
    res = worker({"device": backend, "takes": [{"text": "Ready.", "voice": "af_heart", "speed": 1.0, "out": str(test)}]})
    if not res or not res[0].get("ok"):
        raise SystemExit("Test generation failed: " + (res[0].get("error", "") if res else "no output"))
    test.unlink(missing_ok=True)
    say(f"\nReady. Kokoro on {backend}.")
    return 0


# ---------------------------------------------------------------- voices
def cmd_voices(a) -> int:
    want = LANG_ALIASES.get((a.lang or "").lower(), (a.lang or "").lower()) or None
    rows = {k: v for k, v in VOICES.items() if want in (None, k)}
    if a.json:
        print(json.dumps({k: {"language": n, "voices": vs.split()} for k, (n, vs) in rows.items()}, indent=2))
        return 0
    for k, (name, vs) in rows.items():
        say(f"{k}  {name}: {vs}")
    say("\nFirst letter = language, second = gender (f female, m male). Popular picks: af_heart, am_michael, "
        "bm_george (calm British male), zf_xiaoxiao, zm_yunjian, zm_yunxi.")
    return 0


# ---------------------------------------------------------------- generate
def worker(payload: dict, dry: bool = False) -> list[dict]:
    if dry:
        return []
    env = {**os.environ, "HF_HUB_OFFLINE": "1", "PYTHONWARNINGS": "ignore"}
    if payload.get("device") == "mps":
        env.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")  # run the few ops MPS lacks on the CPU
    p = subprocess.Popen([str(PY), str(SKILL_DIR / "scripts" / "worker.py")], text=True, stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    p.stdin.write(json.dumps(payload))
    p.stdin.close()
    res = []
    for line in p.stdout:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") == "loaded":
            say(f"  model loaded ({ev['secs']} s)")
        elif ev.get("event") == "done":
            res.append(ev["take"])
            t = ev["take"]
            say(f"  {Path(t['out']).stem}: {'done' if t['ok'] else 'FAILED'}"
                + (f" ({t['secs']} s for {t['audio_secs']} s of audio)" if t["ok"] else f" ({t.get('error', '')[:200]})"))
    err = p.stderr.read()
    p.wait()
    done = {r["out"] for r in res}
    for t in payload["takes"]:
        if t["out"] not in done:
            res.append({**t, "ok": False, "error": err[-800:]})
    return res


def ff(args: list[str]) -> bool:
    return run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True).returncode == 0


def post(raw: Path, outdir: Path, stem: str, a) -> dict:
    """Trim silence, 30 ms fade-out, loudness to -16 LUFS; WAV + MP3 (+ OGG). The raw output is kept."""
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg") or a.no_post:
        return files
    lufs = a.loudness if a.loudness is not None else -16
    chain = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
             "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse,"
             f"loudnorm=I={lufs}:TP=-1.5:LRA=11")
    wav = outdir / f"{stem}.wav"
    if not ff(["-i", str(raw), "-af", chain, "-ar", str(SR), str(wav)]):
        return files
    files["wav"] = wav.name
    for fmt in a.formats:
        out = outdir / f"{stem}.{fmt}"
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        if ff(["-i", str(wav), *codec, str(out)]):
            files[fmt] = out.name
    return files


def preview_page(outdir: Path, manifest: dict) -> None:
    rows = []
    for it in manifest["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        rows.append(f"<tr><td>{html.escape(it['id'])}</td><td>{html.escape(it['voice'])} · {it['speed']:g}x</td>"
                    f"<td>{html.escape(it['text'])}</td>"
                    f"<td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td></tr>")
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(manifest['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}"
            "td{padding:6px 10px;vertical-align:top}th{text-align:left;padding:6px 10px}</style>"
            f"<h1>{html.escape(manifest['name'])}</h1>"
            f"<p>Kokoro-82M · device {html.escape(manifest['device'])} · {len(rows)} take(s)</p>"
            f"<table><tr><th>File</th><th>Voice</th><th>Text</th><th></th></tr>{''.join(rows)}</table>"
            "<p><small>Generated locally with Kokoro-82M (Apache 2.0).</small></p>")
    (outdir / "index.html").write_text(page)


def read_text(a) -> str:
    if a.text_file:
        return Path(a.text_file).read_text(encoding="utf-8").strip()
    return (a.text or "").strip()


def cmd_say(a) -> int:
    voices = [v.strip() for v in (a.voice or "af_heart").split(",") if v.strip()]
    if a.jobs:
        lines = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        if not isinstance(lines, list) or not all(isinstance(j, dict) and j.get("text") for j in lines):
            raise SystemExit("--jobs must be a JSON array of objects with at least a \"text\" field")
    else:
        text = read_text(a)
        if not text:
            raise SystemExit("Text is required (--text, --text-file or --jobs)")
        lines = [{"text": text}]
    name = slugify(a.name or (lines[0].get("id") if a.jobs else lines[0]["text"]) or "line")

    base = Path(a.out_dir or f"{SKILL_NAME}-output").resolve()
    outdir = base / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")

    takes, meta = [], []
    for i, j in enumerate(lines, 1):
        jid = slugify(str(j.get("id") or (name if len(lines) == 1 else f"{name}-{i:02d}")))
        line_voices = [j["voice"]] if j.get("voice") else voices
        for v in line_voices:
            if v not in ALL_VOICES:
                raise SystemExit(f"Unknown voice: {v}. Run `voices` to list them.")
            speed = float(j.get("speed", a.speed))
            if not 0.5 <= speed <= 2.0:
                raise SystemExit("speed must be between 0.5 and 2.0")
            stem = jid if len(line_voices) == 1 else f"{jid}-{v}"
            takes.append({"text": " ".join(j["text"].split()), "voice": v, "speed": speed,
                          "out": str(outdir / "raw" / f"{stem}.wav")})
            meta.append({"id": stem})
    device = a.device or load_state().get("device", "cpu")
    payload = {"device": device, "repo": REPO, "takes": takes}

    if a.dry_run:
        say(f"Dry run: {len(takes)} take(s) on {device} -> {outdir}")
        for t in takes:
            say(f"  {Path(t['out']).stem}: voice {t['voice']}, speed {t['speed']:g}: {t['text']}")
        say("Nothing was generated.")
        return 0
    if not PY.exists():
        raise SystemExit("Not set up yet. Run: doctor, then setup")
    missing = sorted({t["voice"] for t in takes} - set(cached_voices()))
    if missing:
        raise SystemExit(f"Voice(s) not downloaded: {', '.join(missing)}. Run: setup --yes (downloads all voices).")

    (outdir / "raw").mkdir(parents=True)
    say(f"Reading {len(takes)} take(s) with Kokoro on {device} ...")
    results = {r["out"]: r for r in worker(payload)}
    items = []
    for t, m in zip(takes, meta):
        r = results.get(t["out"], {"ok": False, "error": "no result"})
        it = {"id": m["id"], "text": t["text"], "voice": t["voice"], "speed": t["speed"], "seed": None,
              "ok": bool(r.get("ok")), "gen_secs": r.get("secs"), "audio_secs": r.get("audio_secs")}
        if it["ok"]:
            it["files"] = post(Path(t["out"]), outdir, m["id"], a)
        else:
            it["error"] = r.get("error", "")
        items.append(it)
    manifest = {"skill": SKILL_NAME, "skill_version": SKILL_VERSION,
                "created": dt.datetime.now().isoformat(timespec="seconds"), "name": name,
                "model": REPO, "device": device, "deterministic": True, "request": a.request or "",
                "post": {"enabled": not a.no_post and bool(shutil.which("ffmpeg")),
                         "loudness": a.loudness if a.loudness is not None else -16, "formats": a.formats},
                "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, manifest)
    say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
    for i in ok:
        say(f"  {i['id']}: " + ", ".join(v for k, v in i["files"].items() if k != "raw_wav"))
    if ok:
        say(f"  preview: {outdir / 'index.html'}")
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(prog="kokoro_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", "cpu", "cuda", "mps"], default="auto")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    v = sub.add_parser("voices", help="list the built-in voices")
    v.add_argument("--lang", help="filter: a/en, b/en-gb, j/ja, z/zh, e/es, f/fr, h/hi, i/it, p/pt")
    v.add_argument("--json", action="store_true")

    g = sub.add_parser("say", help="read text with built-in voices")
    g.add_argument("--text", help="the line to read")
    g.add_argument("--text-file", help="file containing the line (safer for quotes)")
    g.add_argument("--jobs", help='JSON array: [{"id", "text", "voice"?, "speed"?}, ...]')
    g.add_argument("--voice", help="built-in voice, or a comma list to compare voices (default af_heart)")
    g.add_argument("--speed", type=float, default=1.0, help="speaking rate, 1.0 normal (0.95 for calm characters)")
    g.add_argument("--device", choices=["cpu", "cuda", "mps"])
    g.add_argument("--request", help="the user's original wording, saved in the manifest")
    g.add_argument("--name", help="short name for the folder and files")
    g.add_argument("--out-dir", help=f"parent folder (default ./{SKILL_NAME}-output)")
    g.add_argument("--formats", type=lambda x: [f for f in x.split(",") if f in ("mp3", "ogg")], default=["mp3"],
                   help="extra formats besides WAV: mp3, ogg (default mp3)")
    g.add_argument("--loudness", type=float, help="target LUFS (default -16)")
    g.add_argument("--no-post", action="store_true", help="keep raw model output only")
    g.add_argument("--dry-run", action="store_true", help="show what would be generated, change nothing")

    a = ap.parse_args()
    return {"doctor": cmd_doctor, "setup": cmd_setup, "voices": cmd_voices, "say": cmd_say}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
