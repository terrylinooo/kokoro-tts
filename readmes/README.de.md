# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex, der Spieldialoge und Erzähltexte lokal mit Kokoro-82M erzeugt.

## Funktionen

- Liest Text offline mit 54 eingebauten Stimmen in acht Sprachen.
- Vergleicht Stimmen und erzeugt Zeilen im Stapel, mit Stimme und Tempo pro Zeile.
- Exportiert WAV, MP3 und optional OGG, mit einer HTML-Vorschau zum Anhören.

## Installation

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Oder lass deinen Agenten die Installation übernehmen.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Für ein einzelnes Projekt nach `.claude/skills/kokoro-tts` oder `.agents/skills/kokoro-tts` klonen. Fehlt der Skill, den Agenten neu starten.

Benötigt Python 3.9+, [uv](https://docs.astral.sh/uv/) für das Setup und FFmpeg für die Nachbearbeitung. Das Setup lädt die Modellgewichte herunter und fragt vorher nach deiner Zustimmung.

## Verwendung

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (oder den Skill mit `/skills` auswählen)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Oder einfach sagen

```text
Lies diese Zeile mit einer ruhigen Männerstimme: "A bartender keeps confidence."
Sprich diese fünf NPC-Zeilen in britischem Englisch, etwas langsamer
Gib mir 3 Versionen der Begrüßung des Händlers mit verschiedenen Stimmen, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft System, Tools und installierte Dateien. |
| `setup` | Zeigt den Installationsplan. |
| `voices` | Listet Stimmen nach Sprache auf. |
| `say` | Erzeugt eine Zeile oder einen Stapel aus `--jobs lines.json`. |

Siehe [CLI-Beispiele und Ausgabe](../references/troubleshooting.md#generation).

## Hardware

Linux x86-64 oder WSL2 (Ubuntu), standardmäßig auf der CPU. Siehe [Backends, Laufzeiten und Speicherbedarf](../references/hardware.md).

macOS: Apple-Silicon-Macs nutzen die GPU mit `mps`, Intel-Macs die CPU.

## Was es nicht kann

- Stimmen klonen.
- Gemischte chinesisch-englische Zeilen zuverlässig vorlesen. Siehe die [Aussprachetests](../references/voices.md#known-pronunciation-issues).
- Koreanisch, Deutsch, Russisch, Arabisch oder Türkisch sprechen.
- Emotionsanweisungen oder Lach-Tags umsetzen. Der Ton ergibt sich aus Stimme und Tempo.
- Bei gleichem Text, gleicher Stimme und gleichem Tempo verschiedene Takes liefern. Für einen neuen Take eines davon ändern.

## Verwandte Artikel

- Praxistest: [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Lizenz

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, auch für kommerzielle Nutzung. Siehe die [Lizenzübersicht](../references/license.md).

## Mehr vom Autor

[Artikel über KI-Tools und Spieleentwicklung](https://terryl.in/de/blog) in 15 Sprachen.
