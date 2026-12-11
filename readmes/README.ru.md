# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex: локально озвучивает игровые диалоги и закадровый текст с помощью Kokoro-82M.

## Возможности

- Офлайн-озвучка: 54 встроенных голоса на восьми языках.
- Сравнение голосов и пакетная генерация с отдельным голосом и скоростью для каждой реплики.
- Экспорт в WAV, MP3 и, при желании, OGG, плюс HTML-страница для прослушивания.

## Установка

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Или попросите агента установить его.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Для одного проекта клонируйте в `.claude/skills/kokoro-tts` или `.agents/skills/kokoro-tts`. Если skill не виден, перезапустите агента.

Нужны Python 3.9+, [uv](https://docs.astral.sh/uv/) для установки и FFmpeg для постобработки. Установка скачивает веса модели и сначала спрашивает разрешение.

## Использование

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (или выберите skill через `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Или просто скажите

```text
Прочитай эту реплику спокойным мужским голосом: "A bartender keeps confidence."
Озвучь эти пять реплик NPC на британском английском, чуть медленнее
Сделай 3 версии приветствия торговца разными голосами, в ogg для Godot
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет систему, инструменты и установленные файлы. |
| `setup` | Показывает план установки. |
| `voices` | Выводит голоса по языкам. |
| `say` | Генерирует одну реплику или пакет из `--jobs lines.json`. |

См. [примеры CLI и вывод](../references/troubleshooting.md#generation).

## Оборудование

Linux x86-64 или WSL2 (Ubuntu), по умолчанию на CPU. См. [бэкенды, время генерации и место на диске](../references/hardware.md).

macOS: на Apple Silicon работает на GPU через `mps`, на Mac с Intel — на CPU.

## Чего не умеет

- Клонировать голоса.
- Надёжно читать реплики, где смешаны китайский и английский. См. [тесты произношения](../references/voices.md#known-pronunciation-issues).
- Говорить на корейском, немецком, русском, арабском или турецком.
- Следовать указаниям по эмоциям и тегам смеха. Интонация зависит от голоса и скорости.
- Давать разные дубли при одинаковых тексте, голосе и скорости. Чтобы получить другой дубль, измените что-то одно.

## Статьи по теме

- Тест модели: [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Лицензия

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, коммерческое использование разрешено. См. [краткое описание лицензии](../references/license.md).

## Ещё от автора

[Статьи об ИИ-инструментах и разработке игр](https://terryl.in/ru/blog) на 15 языках.
