# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill non officiel pour Claude Code et Codex qui génère en local des dialogues et de la narration de jeu avec Kokoro-82M.

## Fonctionnalités

- Lecture hors ligne avec 54 voix intégrées dans huit langues.
- Comparaison de voix et génération par lots, avec voix et vitesse réglables ligne par ligne.
- Export en WAV, MP3 et OGG en option, avec une page HTML d'écoute.

## Installation

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Vous pouvez aussi demander à votre agent de l'installer.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Pour un seul projet, clonez dans `.claude/skills/kokoro-tts` ou `.agents/skills/kokoro-tts`. Si le skill n'apparaît pas, redémarrez l'agent.

Il faut Python 3.9+, [uv](https://docs.astral.sh/uv/) pour l'installation et FFmpeg pour le post-traitement. L'installation télécharge les poids du modèle et demande votre accord avant.

## Utilisation

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (ou choisissez le skill avec `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Ou demandez-le simplement

```text
Lis cette réplique avec une voix d'homme calme : « Un barman sait garder un secret. »
Fais dire ces cinq répliques de PNJ en anglais britannique, un peu plus lentement
Donne-moi 3 versions du salut du marchand avec des voix différentes, en ogg pour Godot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le système, les outils et les fichiers installés. |
| `setup` | Affiche le plan d'installation. |
| `voices` | Liste les voix par langue. |
| `say` | Génère une ligne ou un lot depuis `--jobs lines.json`. |

Voir les [exemples de CLI et la sortie](../references/troubleshooting.md#generation).

## Matériel

Linux x86-64 ou WSL2 (Ubuntu), sur CPU par défaut. Voir [backends, temps de génération et espace disque](../references/hardware.md).

macOS : les Mac Apple Silicon utilisent le GPU avec `mps`, les Mac Intel le CPU.

## Limites

- Pas de clonage de voix.
- Lecture peu fiable des répliques qui mélangent chinois et anglais. Voir les [tests de prononciation](../references/voices.md#known-pronunciation-issues).
- Pas de coréen, d'allemand, de russe, d'arabe ni de turc.
- Ne suit ni les consignes d'émotion ni les balises de rire. Le ton dépend de la voix et de la vitesse.
- Pas de prises différentes avec le même texte, la même voix et la même vitesse. Changez l'un des trois pour obtenir une autre prise.

## Articles liés

- Test du modèle: [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Licence

- Skill : [MIT](../LICENSE).
- Kokoro-82M : Apache 2.0, usage commercial compris. Voir le [résumé de la licence](../references/license.md).

## Du même auteur

[Articles sur les outils d'IA et le développement de jeux](https://terryl.in/fr/blog) en 15 langues.
