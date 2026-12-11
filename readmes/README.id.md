# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex yang membuat dialog dan narasi game secara lokal dengan Kokoro-82M.

## Fitur

- Membaca teks secara offline dengan 54 suara bawaan dalam delapan bahasa.
- Membandingkan suara dan membuat dialog secara batch, dengan suara dan kecepatan per baris.
- Ekspor WAV, MP3, dan OGG opsional, lengkap dengan halaman HTML untuk mendengarkan hasilnya.

## Instalasi

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Atau minta agent Anda memasangnya.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/kokoro-tts` atau `.agents/skills/kokoro-tts`. Jika skill tidak muncul, mulai ulang agent.

Butuh Python 3.9+, [uv](https://docs.astral.sh/uv/) untuk penyiapan, dan FFmpeg untuk pascaproses. Penyiapan mengunduh bobot model dan meminta persetujuan Anda terlebih dahulu.

## Penggunaan

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (atau pilih skill lewat `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Atau cukup katakan

```text
Bacakan kalimat ini dengan suara pria yang tenang: "A bartender keeps confidence."
Suarakan lima dialog NPC ini dalam bahasa Inggris Britania, sedikit lebih lambat
Buatkan 3 versi sapaan pemilik toko dengan suara berbeda, dalam ogg untuk Godot
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Memeriksa sistem, alat, dan file yang terpasang. |
| `setup` | Menampilkan rencana instalasi. |
| `voices` | Menampilkan daftar suara per bahasa. |
| `say` | Membuat satu baris atau batch dari `--jobs lines.json`. |

Lihat [contoh CLI dan output](../references/troubleshooting.md#generation).

## Perangkat keras

Linux x86-64 atau WSL2 (Ubuntu), memakai CPU secara default. Lihat [backend, waktu proses, dan penggunaan disk](../references/hardware.md).

macOS: Mac Apple Silicon memakai GPU lewat `mps`, Mac Intel memakai CPU.

## Yang tidak bisa dilakukan

- Mengkloning suara.
- Membaca kalimat campuran Mandarin dan Inggris dengan andal. Lihat [hasil uji pelafalan](../references/voices.md#known-pronunciation-issues).
- Berbicara dalam bahasa Korea, Jerman, Rusia, Arab, atau Turki.
- Mengikuti instruksi emosi atau tag tawa. Nada ditentukan oleh suara dan kecepatan.
- Menghasilkan take berbeda dengan teks, suara, dan kecepatan yang sama. Ubah salah satunya untuk take lain.

## Artikel terkait

- Uji model: [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Lisensi

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, termasuk untuk penggunaan komersial. Lihat [ringkasan lisensi](../references/license.md).

## Lainnya dari penulis

[Artikel tentang alat AI dan pengembangan game](https://terryl.in/id/blog) dalam 15 bahasa.
