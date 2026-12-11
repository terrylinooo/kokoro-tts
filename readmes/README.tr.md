# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Kokoro-82M ile oyun diyaloglarını ve anlatımı yerelde üreten, resmi olmayan bir Claude Code ve Codex skill'i.

## Neler yapar

- Sekiz dilde 54 yerleşik sesle çevrimdışı okuma.
- Sesleri karşılaştırma ve her satır için ayrı ses ve hız ile toplu üretim.
- WAV, MP3 ve isteğe bağlı OGG çıktısı, HTML dinleme sayfasıyla birlikte.

## Kurulum

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Ya da kurulumu ajanınıza bırakın.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Tek bir proje için `.claude/skills/kokoro-tts` ya da `.agents/skills/kokoro-tts` içine klonlayın. Skill görünmüyorsa ajanı yeniden başlatın.

Python 3.9+, kurulum için [uv](https://docs.astral.sh/uv/) ve son işleme için FFmpeg gerekir. Kurulum model ağırlıklarını indirir ve önce onayınızı ister.

## Kullanım

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (ya da skill'i `/skills` ile seçin)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Ya da sadece söyleyin

```text
Bu repliği sakin bir erkek sesiyle oku: "A bartender keeps confidence."
Bu beş NPC repliğini İngiliz İngilizcesiyle, biraz daha yavaş seslendir
Dükkân sahibinin selamlamasından farklı seslerle 3 versiyon yap, Godot için ogg olarak
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Sistemi, araçları ve kurulu dosyaları kontrol eder. |
| `setup` | Kurulum planını gösterir. |
| `voices` | Sesleri dile göre listeler. |
| `say` | Tek satır ya da `--jobs lines.json` ile toplu üretim yapar. |

[CLI örnekleri ve çıktı](../references/troubleshooting.md#generation) bölümüne bakın.

## Donanım

Linux x86-64 ya da WSL2 (Ubuntu), varsayılan olarak CPU. [Arka uçlar, süreler ve disk kullanımı](../references/hardware.md) bölümüne bakın.

macOS: Apple Silicon Mac’ler `mps` ile GPU’da, Intel Mac’ler CPU’da çalışır.

## Yapamadıkları

- Ses klonlama.
- Çince ve İngilizcenin karıştığı replikleri güvenilir biçimde okuma. [Telaffuz testlerine](../references/voices.md#known-pronunciation-issues) bakın.
- Korece, Almanca, Rusça, Arapça ya da Türkçe konuşma.
- Duygu talimatlarına ya da gülme etiketlerine uyma. Ton, ses ve hızdan gelir.
- Aynı metin, ses ve hızla farklı çekimler üretme. Başka bir çekim için birini değiştirin.

## İlgili yazılar

- Model testi: [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Lisans

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, ticari kullanım dahil. [Lisans özetine](../references/license.md) bakın.

## Yazarın diğer içerikleri

15 dilde [yapay zekâ araçları ve oyun geliştirme yazıları](https://terryl.in/tr/blog).
