# kokoro-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial Claude Code and Codex skill for generating game dialogue and narration locally with Kokoro-82M.

## What it does

- Reads text offline with 54 built-in voices in eight languages.
- Compares voices and batches lines with per-line voice and speed.
- Exports WAV, MP3, and optional OGG with an HTML audio preview.

## Install

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Or tell your agent to install it.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

For one project, clone to `.claude/skills/kokoro-tts` or `.agents/skills/kokoro-tts`. Restart the agent if the skill is missing.

Use Python 3.9+, [uv](https://docs.astral.sh/uv/) for setup, and FFmpeg for post-processing. Setup downloads the model weights and asks for approval first.

## Use

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (or pick the skill with `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Or just say it

```text
Read this line in a calm male voice: "A bartender keeps confidence."
Voice these five NPC lines in British English, a bit slower
Give me 3 versions of the shopkeeper greeting with different voices, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Check the system, tools, and installed files. |
| `setup` | Show the install plan. |
| `voices` | List voices by language. |
| `say` | Generate one line or a batch from `--jobs lines.json`. |

See [CLI examples and output](references/troubleshooting.md#generation).

## Hardware

Linux x86-64 or WSL2 (Ubuntu), CPU by default. See [backends, timings, and disk use](references/hardware.md).

macOS: Apple Silicon runs on the GPU with `mps`; Intel Macs run on the CPU.

## What it cannot do

- Clone voices.
- Reliably read mixed Chinese-English lines. See the [pronunciation tests](references/voices.md#known-pronunciation-issues).
- Speak Korean, German, Russian, Arabic, or Turkish.
- Follow emotion prompts or laughter tags. Tone comes from voice and speed.
- Vary takes with identical text, voice, and speed. Change one of them for another take.

## Hands-on tests

- Hands-on test: [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

- Skill: [MIT](LICENSE).
- Kokoro-82M: Apache 2.0, including commercial use. See the [license summary](references/license.md).

## More from the author

[Articles on AI tools and game development](https://terryl.in/en/blog) in 15 languages.
