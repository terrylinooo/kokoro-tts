# Generation and troubleshooting

## Generation

Set `skill_dir` to the installed skill directory and run from your project. Create `lines.json` before running the batch example.

```bash
python3 "$skill_dir/scripts/kokoro_tts.py" say --text "Welcome to the lunar base." --voice bm_george --request "Read this in a calm British male voice" --name lunar-base --speed 0.95
python3 "$skill_dir/scripts/kokoro_tts.py" say --text "Welcome to the lunar base." --voice bm_george,am_michael,bm_lewis
python3 "$skill_dir/scripts/kokoro_tts.py" say --jobs lines.json --name arthur
```

Provide text with `--text`, `--text-file` (UTF-8), or `--jobs`. Jobs load the model once. Only `text` is required in each job. Per-job `voice` and `speed` override the CLI values.

```json
[{"id": "arthur-en-01", "text": "A bartender keeps confidence.", "voice": "bm_george", "speed": 0.95}]
```

| Option | Behavior |
|---|---|
| `--voice` | Defaults to `af_heart`. Use a comma-separated list to compare voices. |
| `--speed` | Defaults to 1.0. Range 0.5–2.0. |
| `--name` | Names the run and supplies the base for omitted IDs. Defaults to the line text or first job ID, with `line` as the fallback. |
| `--request` | Saves the original request in the manifest. |
| `--out-dir` | Sets the output parent directory. |
| `--formats` | Extra formats alongside WAV. Defaults to `mp3`. |
| `--loudness` | Sets the loudness target in LUFS. |
| `--no-post` | Keeps raw WAV only. |
| `--dry-run` | Shows takes and the output path without generating. |

Use `--help` with any subcommand. `doctor --json`, `setup --json` (without `--yes`), and `voices --json` return JSON.

The default output is `./kokoro-tts-output/<time>-<name>/`. Each run keeps the original WAVs in `raw/` and records text, voices, speeds, and timings in `manifest.json`. When a take succeeds, `index.html` previews the audio alongside the text.

FFmpeg trims leading and trailing silence, adds a 30 ms fade-out, and targets -16 LUFS by default.

## Fix common failures

- **Runtime or voices missing.** Return to the [setup plan](../SKILL.md#check-and-set-up).
- **Only raw WAVs.** Check whether FFmpeg is installed and `--no-post` is off.
- **Short lines at -17 to -18 LUFS.** Loud peaks can hit the -1.5 dBTP ceiling before reaching the target.
- **A word is misread.** Try another voice or speed, spell out the term, or split the sentence. Check the [voice's language](voices.md).

## Check a batch

Install faster-whisper in a separate environment and replace `<folder>` and `<id>` with the generated folder and file stem.

```bash
pip install faster-whisper
python -c "
from faster_whisper import WhisperModel
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
segs, _ = m.transcribe('kokoro-tts-output/<folder>/<id>.wav', beam_size=5)
print(''.join(s.text for s in segs))"
```

Compare the transcript with the input. Ignore punctuation and convert both Chinese texts to Simplified or pinyin. Whisper can substitute homophones or write `Claude` as `Cloud`. Listen before counting those as errors.
