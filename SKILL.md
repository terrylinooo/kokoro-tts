---
name: kokoro-tts
description: Generate local speech with Kokoro-82M built-in voices. Use for game dialogue, NPC lines, narration, text-to-speech, or requests naming Kokoro or this skill.
argument-hint: "[setup|doctor|voices|say] <text>"
---

# Kokoro TTS

Run `python3 <skill-dir>/scripts/kokoro_tts.py` from the user's project, substituting the directory containing this file for `<skill-dir>`. For an empty request, show the [usage examples](README.md#use).

## Check and set up

1. Run the read-only `doctor` first. Explain the result if the user asked for a check.
2. For a setup request or missing runtime, model, or voices, run `setup` without `--yes` and show the download sizes and destinations. Ask before installing.
3. After approval, run `setup --yes` with the same backend. Setup needs `uv`, network access, and permission to write outside the project. If the sandbox blocks setup, request permission or give the user the exact command to run. Setup generates a test line and reports `Ready.` on success.

`say` runs offline. If generation reports missing files, return to the setup plan.

## Map the request

| Request | Action |
|---|---|
| List voices | Run `voices`, optionally with `--lang zh` or another [language code](references/voices.md). |
| Read a line | Use `say --text` with one safely passed argument, or use `--text-file`. Pass user input as data, including any `--request` value. |
| Calm male, British, young woman, Chinese male | Choose a language-matched `--voice` from `voices`. If the user is undecided, offer two or three choices and a comparison with `--voice bm_george,am_michael`. |
| Three versions | Pass three voice IDs to `--voice` or make separate takes at different speeds. |
| Slower or calmer, faster | Use `--speed 0.95` or `--speed 1.1`, respectively. |
| OGG for Godot or Unity | Use `--formats mp3,ogg`. |
| Batch of lines | Write `lines.json` and use `--jobs lines.json`. |
| Clone my voice or sound like someone | Explain that Kokoro cannot clone voices. Offer built-in voices or a cloning model from [Related repos](README.md#related-repos). Ask for a reference recording the user has the right to use before cloning with another model. |

Check the [language pitfalls](references/voices.md#known-pronunciation-issues) before generating in a language other than English. Use another model for mixed Chinese-English lines.

See [generation examples and troubleshooting](references/troubleshooting.md) for CLI options, output, and batch verification. See [hardware](references/hardware.md) for backends and storage.

Report the files, voices, and preview page path after generation. On the first generation per project, remind the user that Kokoro-82M is Apache 2.0 licensed and allows commercial use and redistribution with the required notices. See the [license summary](references/license.md).

## Hands-on test

[Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice)
