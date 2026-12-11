# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que genera en local diálogos y narración para juegos con Kokoro-82M.

## Qué hace

- Lee texto sin conexión con 54 voces integradas en ocho idiomas.
- Compara voces y genera líneas por lotes, con voz y velocidad por línea.
- Exporta WAV, MP3 y OGG opcional, con una página HTML para escuchar el resultado.

## Instalación

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

O pídele a tu agente que lo instale.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Para un solo proyecto, clónalo en `.claude/skills/kokoro-tts` o `.agents/skills/kokoro-tts`. Si el skill no aparece, reinicia el agente.

Necesitas Python 3.9+, [uv](https://docs.astral.sh/uv/) para la instalación y FFmpeg para el posprocesado. La instalación descarga los pesos del modelo y antes pide tu aprobación.

## Uso

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (o elige el skill con `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### O simplemente pídelo

```text
Lee esta frase con una voz masculina tranquila: «Un camarero sabe guardar secretos.»
Pon voz a estas cinco líneas de PNJ en inglés británico, un poco más despacio
Dame 3 versiones del saludo del tendero con voces distintas, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa el sistema, las herramientas y los archivos instalados. |
| `setup` | Muestra el plan de instalación. |
| `voices` | Lista las voces por idioma. |
| `say` | Genera una línea o un lote desde `--jobs lines.json`. |

Consulta los [ejemplos de CLI y la salida](../references/troubleshooting.md#generation).

## Hardware

Linux x86-64 o WSL2 (Ubuntu), con CPU por defecto. Consulta [backends, tiempos y uso de disco](../references/hardware.md).

macOS: los Mac con Apple Silicon usan la GPU con `mps`; los Mac Intel, la CPU.

## Qué no puede hacer

- Clonar voces.
- Leer con fiabilidad frases que mezclan chino e inglés. Consulta las [pruebas de pronunciación](../references/voices.md#known-pronunciation-issues).
- Hablar coreano, alemán, ruso, árabe ni turco.
- Seguir indicaciones de emoción ni etiquetas de risa. El tono depende de la voz y la velocidad.
- Dar tomas distintas con el mismo texto, voz y velocidad. Cambia uno de los tres para obtener otra toma.

## Artículos relacionados

- Prueba del modelo: [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Licencia

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, incluido el uso comercial. Consulta el [resumen de la licencia](../references/license.md).

## Más del autor

[Artículos sobre herramientas de IA y desarrollo de juegos](https://terryl.in/es/blog) en 15 idiomas.
