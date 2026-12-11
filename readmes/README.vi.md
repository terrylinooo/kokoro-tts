# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Skill không chính thức cho Claude Code và Codex, tạo lời thoại và lời dẫn cho game ngay trên máy với Kokoro-82M.

## Tính năng

- Đọc văn bản ngoại tuyến với 54 giọng có sẵn trong tám ngôn ngữ.
- So sánh giọng và tạo hàng loạt câu thoại, mỗi câu có giọng và tốc độ riêng.
- Xuất WAV, MP3 và OGG (tùy chọn), kèm trang HTML để nghe thử.

## Cài đặt

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

Hoặc nhờ agent cài giúp.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

Chỉ dùng cho một dự án thì clone vào `.claude/skills/kokoro-tts` hoặc `.agents/skills/kokoro-tts`. Nếu không thấy skill, hãy khởi động lại agent.

Cần Python 3.9+, [uv](https://docs.astral.sh/uv/) để cài đặt và FFmpeg để hậu kỳ. Quá trình cài đặt sẽ tải trọng số mô hình và hỏi ý bạn trước.

## Cách dùng

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (hoặc chọn skill bằng `/skills`)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### Hoặc cứ nói thẳng

```text
Đọc câu này bằng giọng nam điềm tĩnh: "A bartender keeps confidence."
Lồng tiếng năm câu thoại NPC này bằng tiếng Anh giọng Anh, chậm hơn một chút
Cho tôi 3 phiên bản lời chào của chủ cửa hàng với các giọng khác nhau, xuất ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra hệ thống, công cụ và các tệp đã cài. |
| `setup` | Hiển thị kế hoạch cài đặt. |
| `voices` | Liệt kê giọng theo ngôn ngữ. |
| `say` | Tạo một câu hoặc cả loạt từ `--jobs lines.json`. |

Xem [ví dụ CLI và đầu ra](../references/troubleshooting.md#generation).

## Phần cứng

Linux x86-64 hoặc WSL2 (Ubuntu), mặc định chạy trên CPU. Xem [backend, thời gian chạy và dung lượng ổ đĩa](../references/hardware.md).

macOS: máy Mac Apple Silicon chạy trên GPU với `mps`, máy Mac Intel chạy trên CPU.

## Những gì không làm được

- Nhân bản giọng nói.
- Đọc ổn định câu trộn tiếng Trung và tiếng Anh. Xem [kết quả thử phát âm](../references/voices.md#known-pronunciation-issues).
- Nói tiếng Hàn, tiếng Đức, tiếng Nga, tiếng Ả Rập hoặc tiếng Thổ Nhĩ Kỳ.
- Làm theo chỉ dẫn cảm xúc hoặc thẻ tiếng cười. Ngữ điệu do giọng và tốc độ quyết định.
- Tạo bản khác khi văn bản, giọng và tốc độ giữ nguyên. Muốn bản khác thì đổi một trong ba.

## Bài viết liên quan

- Thử nghiệm mô hình: [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Giấy phép

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, dùng thương mại được. Xem [tóm tắt giấy phép](../references/license.md).

## Thêm từ tác giả

[Bài viết về công cụ AI và phát triển game](https://terryl.in/vi/blog) bằng 15 ngôn ngữ.
