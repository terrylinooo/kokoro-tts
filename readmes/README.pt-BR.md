# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que gera diálogos e narração de jogos localmente com o Kokoro-82M.

## O que faz

- Lê texto offline com 54 vozes integradas em oito idiomas.
- Compara vozes e gera falas em lote, com voz e velocidade por fala.
- Exporta WAV, MP3 e OGG opcional, com uma página HTML para ouvir o resultado.

## Instalação

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Ou peça ao seu agente para instalar.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Para um único projeto, clone em `.claude/skills/kokoro-tts` ou `.agents/skills/kokoro-tts`. Se o skill não aparecer, reinicie o agente.

Requer Python 3.9+, [uv](https://docs.astral.sh/uv/) para a instalação e FFmpeg para o pós-processamento. A instalação baixa os pesos do modelo e pede sua aprovação antes.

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

**Codex** (ou escolha o skill com `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Ou é só pedir

```text
Leia esta fala com uma voz masculina calma: "Um bartender sabe guardar segredo."
Dê voz a estas cinco falas de NPC em inglês britânico, um pouco mais devagar
Faça 3 versões da saudação do lojista com vozes diferentes, em ogg para o Godot
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica o sistema, as ferramentas e os arquivos instalados. |
| `setup` | Mostra o plano de instalação. |
| `voices` | Lista as vozes por idioma. |
| `say` | Gera uma fala ou um lote a partir de `--jobs lines.json`. |

Veja os [exemplos de CLI e a saída](../references/troubleshooting.md#generation).

## Hardware

Linux x86-64 ou WSL2 (Ubuntu), com CPU por padrão. Veja [backends, tempos e uso de disco](../references/hardware.md).

macOS: Macs com Apple Silicon usam a GPU com `mps`; Macs Intel usam a CPU.

## O que não faz

- Clonar vozes.
- Ler com confiabilidade falas que misturam chinês e inglês. Veja os [testes de pronúncia](../references/voices.md#known-pronunciation-issues).
- Falar coreano, alemão, russo, árabe ou turco.
- Seguir instruções de emoção ou tags de risada. O tom vem da voz e da velocidade.
- Gerar takes diferentes com o mesmo texto, voz e velocidade. Mude um deles para ter outro take.

## Artigos relacionados

- Teste do modelo: [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## Licença

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, inclusive para uso comercial. Veja o [resumo da licença](../references/license.md).

## Mais do autor

[Artigos sobre ferramentas de IA e desenvolvimento de jogos](https://terryl.in/pt/blog) em 15 idiomas.
