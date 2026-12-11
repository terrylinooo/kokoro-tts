# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Kokoro-82M でゲームのセリフやナレーションをローカル生成する、非公式の Claude Code / Codex 用 skill です。

## できること

- 8 言語・54 種類の内蔵ボイスでオフライン読み上げ。
- ボイスの聴き比べと、セリフごとにボイスと話速を指定したバッチ生成。
- WAV、MP3、オプションで OGG を出力し、HTML の試聴ページも作成。

## インストール

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

エージェントにインストールを頼むこともできます。

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

特定のプロジェクトだけで使う場合は `.claude/skills/kokoro-tts` または `.agents/skills/kokoro-tts` に clone します。skill が表示されないときはエージェントを再起動してください。

Python 3.9 以上、セットアップ用の [uv](https://docs.astral.sh/uv/)、後処理用の FFmpeg が必要です。セットアップ時にモデルの重みをダウンロードしますが、その前に承認を求めます。

## 使い方

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex**（または `/skills` で skill を選択）

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### 話しかけるだけでも OK

```text
落ち着いた男性の声でこのセリフを読んで：「バーテンダーは客の秘密を守るものだ。」
この NPC のセリフ 5 本をイギリス英語で、少しゆっくり読んで
店主のあいさつを別々のボイスで 3 パターン、Godot 用に ogg で出して
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | システム、ツール、インストール済みファイルを確認します。 |
| `setup` | インストール計画を表示します。 |
| `voices` | 言語別にボイスを一覧表示します。 |
| `say` | 1 行、または `--jobs lines.json` でまとめて生成します。 |

[CLI の例と出力](../references/troubleshooting.md#generation)を参照してください。

## ハードウェア

Linux x86-64 または WSL2（Ubuntu）、デフォルトは CPU です。[バックエンド、処理時間、ディスク使用量](../references/hardware.md)を参照してください。

macOS：Apple Silicon は `mps` で GPU を使い、Intel Mac は CPU で動きます。

## できないこと

- ボイスクローン。
- 中国語と英語が混ざったセリフの安定した読み上げ。[発音テスト](../references/voices.md#known-pronunciation-issues)を参照してください。
- 韓国語、ドイツ語、ロシア語、アラビア語、トルコ語の発話。
- 感情の指示や笑い声タグへの対応。トーンはボイスと話速で決まります。
- テキスト・ボイス・話速が同じままでの別テイク生成。別テイクが欲しいときはどれかを変えてください。

## 関連記事

- モデル実測：[AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## ライセンス

- Skill：[MIT](../LICENSE)。
- Kokoro-82M：Apache 2.0、商用利用可。[ライセンスの概要](../references/license.md)を参照してください。

## 作者のほかの記事

[AI ツールとゲーム開発の記事](https://terryl.in/ja/blog)を 15 言語で公開しています。
