# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，用 Kokoro-82M 在本地生成游戏对白和旁白。

## 功能

- 离线朗读，内置 54 种音色，覆盖八种语言。
- 对比不同音色，批量生成台词，每句可单独指定音色和语速。
- 导出 WAV、MP3，可选 OGG，并附带 HTML 试听页。

## 安装

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

也可以直接让 agent 帮你安装。

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

只给单个项目用的话，clone 到 `.claude/skills/kokoro-tts` 或 `.agents/skills/kokoro-tts`。看不到 skill 时，重启 agent。

需要 Python 3.9+、用 [uv](https://docs.astral.sh/uv/) 搭建环境，后期处理需要 FFmpeg。安装时会下载模型权重，下载前会先征得你同意。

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

**Codex**（或用 `/skills` 选择 skill）

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### 或者直接说

```text
用沉稳的男声读这句：“酒保会替客人保守秘密。”
用英式英语读这五句 NPC 台词，稍微慢一点
店主的招呼语给我 3 个版本，各用不同音色，导出成 Godot 用的 ogg
```

| 子命令 | 功能 |
|---|---|
| `doctor` | 检查系统、工具和已安装的文件。 |
| `setup` | 显示安装计划。 |
| `voices` | 按语言列出音色。 |
| `say` | 生成单句，或用 `--jobs lines.json` 批量生成。 |

参见 [CLI 示例和输出](../references/troubleshooting.md#generation)。

## 硬件

Linux x86-64 或 WSL2（Ubuntu），默认使用 CPU。参见[后端、耗时和磁盘占用](../references/hardware.md)。

macOS：Apple Silicon 通过 `mps` 在 GPU 上运行，Intel Mac 使用 CPU 运行。

## 做不到的事

- 克隆声音。
- 稳定读出中英混合的句子。参见[发音测试](../references/voices.md#known-pronunciation-issues)。
- 说韩语、德语、俄语、阿拉伯语或土耳其语。
- 按情绪提示或笑声标签表演。语气由音色和语速决定。
- 在文本、音色、语速都相同时生成不同版本。要换一版，请改其中一项。

## 相关文章

- 模型实测：[免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 许可证

- Skill：[MIT](../LICENSE)。
- Kokoro-82M：Apache 2.0，可商用。参见[许可证摘要](../references/license.md)。

## 作者的更多内容

[AI 工具与游戏开发文章](https://terryl.in/zh-cn/blog)，提供 15 种语言。
