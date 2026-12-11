# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex يولّد حوارات الألعاب والسرد محليًا باستخدام Kokoro-82M.

## ماذا يفعل

- يقرأ النص دون اتصال بالإنترنت بـ 54 صوتًا مدمجًا في ثماني لغات.
- يقارن الأصوات ويولّد الجمل دفعةً واحدة، مع صوت وسرعة لكل جملة.
- يصدّر WAV وMP3 وOGG اختياريًا، مع صفحة HTML للاستماع.

## التثبيت

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

أو اطلب من الوكيل تثبيته.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

لمشروع واحد فقط، انسخه إلى `.claude/skills/kokoro-tts` أو `.agents/skills/kokoro-tts`. إذا لم يظهر الـ skill، أعد تشغيل الوكيل.

يتطلب Python 3.9+ و[uv](https://docs.astral.sh/uv/) للإعداد وFFmpeg للمعالجة اللاحقة. يحمّل الإعداد أوزان النموذج ويطلب موافقتك أولًا.

## الاستخدام

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (أو اختر الـ skill عبر `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### أو قلها ببساطة

```text
اقرأ هذه الجملة بصوت رجل هادئ: "A bartender keeps confidence."
أدِّ هذه الجمل الخمس للشخصيات غير القابلة للعب بالإنجليزية البريطانية، أبطأ قليلًا
أعطني 3 نسخ من تحية صاحب المتجر بأصوات مختلفة، بصيغة ogg لـ Godot
```

| الأمر الفرعي | ماذا يفعل |
|---|---|
| `doctor` | يفحص النظام والأدوات والملفات المثبتة. |
| `setup` | يعرض خطة التثبيت. |
| `voices` | يسرد الأصوات حسب اللغة. |
| `say` | يولّد جملة واحدة أو دفعة من `--jobs lines.json`. |

راجع [أمثلة CLI والمخرجات](../references/troubleshooting.md#generation).

## العتاد

Linux x86-64 أو WSL2 (Ubuntu)، ويعمل على CPU افتراضيًا. راجع [الواجهات الخلفية والأزمنة واستخدام القرص](../references/hardware.md).

macOS: تعمل أجهزة Mac بمعالجات Apple Silicon على GPU عبر `mps`، وأجهزة Mac بمعالجات Intel على CPU.

## ما لا يستطيع فعله

- استنساخ الأصوات.
- قراءة الجمل التي تخلط الصينية بالإنجليزية بشكل موثوق. راجع [اختبارات النطق](../references/voices.md#known-pronunciation-issues).
- التحدث بالكورية أو الألمانية أو الروسية أو العربية أو التركية.
- اتباع تعليمات المشاعر أو وسوم الضحك. النبرة تأتي من الصوت والسرعة.
- إنتاج نسخ مختلفة بالنص والصوت والسرعة نفسها. غيّر أحدها للحصول على نسخة أخرى.

## مقالات ذات صلة

- تجربة النموذج: [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## الترخيص

- الـ Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0، ويشمل الاستخدام التجاري. راجع [ملخص الترخيص](../references/license.md).

## المزيد من الكاتب

[مقالات عن أدوات الذكاء الاصطناعي وتطوير الألعاب](https://terryl.in/ar/blog) بـ 15 لغة.
