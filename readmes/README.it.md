# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex che genera in locale dialoghi e narrazione per videogiochi con Kokoro-82M.

## Cosa fa

- Legge testi offline con 54 voci integrate in otto lingue.
- Confronta le voci e genera battute in batch, con voce e velocità per ogni battuta.
- Esporta WAV, MP3 e OGG opzionale, con una pagina HTML di ascolto.

## Installazione

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Oppure chiedi al tuo agente di installarlo.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Per un solo progetto, clona in `.claude/skills/kokoro-tts` o `.agents/skills/kokoro-tts`. Se lo skill non compare, riavvia l'agente.

Servono Python 3.9+, [uv](https://docs.astral.sh/uv/) per l'installazione e FFmpeg per la post-elaborazione. L'installazione scarica i pesi del modello e prima chiede la tua approvazione.

## Utilizzo

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (oppure scegli lo skill con `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Oppure chiedilo a parole

```text
Leggi questa battuta con una voce maschile calma: «Un barista sa mantenere un segreto.»
Dai voce a queste cinque battute degli NPC in inglese britannico, un po' più lentamente
Dammi 3 versioni del saluto del negoziante con voci diverse, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla sistema, strumenti e file installati. |
| `setup` | Mostra il piano di installazione. |
| `voices` | Elenca le voci per lingua. |
| `say` | Genera una battuta o un batch da `--jobs lines.json`. |

Vedi gli [esempi di CLI e l'output](../references/troubleshooting.md#generation).

## Hardware

Linux x86-64 o WSL2 (Ubuntu), su CPU per impostazione predefinita. Vedi [backend, tempi e spazio su disco](../references/hardware.md).

macOS: i Mac Apple Silicon usano la GPU con `mps`, i Mac Intel la CPU.

## Cosa non sa fare

- Clonare voci.
- Leggere in modo affidabile battute che mescolano cinese e inglese. Vedi i [test di pronuncia](../references/voices.md#known-pronunciation-issues).
- Parlare coreano, tedesco, russo, arabo o turco.
- Seguire indicazioni emotive o tag di risata. Il tono dipende da voce e velocità.
- Produrre take diversi con lo stesso testo, la stessa voce e la stessa velocità. Cambia uno dei tre per un altro take.

## Articoli correlati

- Test del modello: [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Licenza

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, uso commerciale incluso. Vedi il [riepilogo della licenza](../references/license.md).

## Altro dall'autore

[Articoli su strumenti di IA e sviluppo di videogiochi](https://terryl.in/it/blog) in 15 lingue.
