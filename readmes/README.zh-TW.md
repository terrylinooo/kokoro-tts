# kokoro-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，用 Kokoro-82M 在本機產生遊戲對白與旁白。

## 功能

- 離線朗讀，內建 54 種聲音，涵蓋八種語言。
- 比較不同聲音，批次產生台詞，每句可各自指定聲音與語速。
- 匯出 WAV、MP3，可另外輸出 OGG，並附 HTML 試聽頁。

## 安裝

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

也可以直接請 agent 幫你安裝。

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

只給單一專案用的話，clone 到 `.claude/skills/kokoro-tts` 或 `.agents/skills/kokoro-tts`。看不到 skill 時，重新啟動 agent。

需要 Python 3.9+、用 [uv](https://docs.astral.sh/uv/) 建立環境，後製需要 FFmpeg。安裝時會下載模型權重，下載前會先徵求你同意。

## 使用

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex**（或用 `/skills` 選擇 skill）

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### 或直接用說的

```text
用沉穩的男聲念這句：「酒保會替客人保守秘密。」
用英式英語念這五句 NPC 台詞，稍微慢一點
商店老闆的招呼語給我 3 個版本，各用不同聲音，輸出成 Godot 用的 ogg
```

| 子指令 | 功能 |
|---|---|
| `doctor` | 檢查系統、工具與已安裝的檔案。 |
| `setup` | 顯示安裝計畫。 |
| `voices` | 依語言列出聲音。 |
| `say` | 產生單句，或用 `--jobs lines.json` 批次產生。 |

請見 [CLI 範例與輸出](../references/troubleshooting.md#generation)。

## 硬體

Linux x86-64 或 WSL2（Ubuntu），預設使用 CPU。請見[後端、耗時與磁碟用量](../references/hardware.md)。

macOS：Apple Silicon 用 `mps` 在 GPU 上執行，Intel Mac 用 CPU 執行。

## 做不到的事

- 複製聲音。
- 穩定念出中英夾雜的句子。請見[發音測試](../references/voices.md#known-pronunciation-issues)。
- 說韓語、德語、俄語、阿拉伯語或土耳其語。
- 依情緒提示或笑聲標籤表演。語氣由聲音與語速決定。
- 在文字、聲音、語速都相同時產生不同版本。要換一版，請改其中一項。

## 相關文章

- 模型實測：[免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 授權

- Skill：[MIT](../LICENSE)。
- Kokoro-82M：Apache 2.0，可商用。請見[授權摘要](../references/license.md)。

## 作者的其他內容

[AI 工具與遊戲開發文章](https://terryl.in/zh-tw/blog)，提供 15 種語言。
