# kokoro-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Kokoro-82M로 게임 대사와 내레이션을 로컬에서 생성하는 비공식 Claude Code·Codex skill입니다.

## 기능

- 8개 언어, 54개 내장 음성으로 오프라인 낭독.
- 음성 비교, 대사마다 음성과 속도를 지정한 일괄 생성.
- WAV, MP3, 선택적으로 OGG 출력과 HTML 미리듣기 페이지 제공.

## 설치

**Claude Code**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.claude/skills/kokoro-tts
```

**Codex**

```bash
git clone https://github.com/terrylinooo/kokoro-tts ~/.agents/skills/kokoro-tts
```

에이전트에게 설치를 맡겨도 됩니다.

```text
Install this skill: https://github.com/terrylinooo/kokoro-tts
```

한 프로젝트에서만 쓰려면 `.claude/skills/kokoro-tts` 또는 `.agents/skills/kokoro-tts`에 clone하세요. skill이 보이지 않으면 에이전트를 다시 시작하세요.

Python 3.9 이상, 설정용 [uv](https://docs.astral.sh/uv/), 후처리용 FFmpeg가 필요합니다. 설정 과정에서 모델 가중치를 내려받으며, 그 전에 승인을 요청합니다.

## 사용법

**Claude Code**

```text
/kokoro-tts doctor
/kokoro-tts setup
/kokoro-tts voices
/kokoro-tts say "Welcome to the lunar base." in a calm British male voice
/kokoro-tts say "The door is locked. Find the key first." with af_heart and am_michael
/kokoro-tts say every line in lines.json, as ogg for Godot
```

**Codex** (또는 `/skills`에서 skill 선택)

```text
$kokoro-tts doctor
$kokoro-tts setup
$kokoro-tts voices
$kokoro-tts say "Welcome to the lunar base." in a calm British male voice
```

### 그냥 말로 해도 됩니다

```text
차분한 남성 목소리로 이 대사를 읽어 줘: "A bartender keeps confidence."
NPC 대사 다섯 줄을 영국 영어로 조금 느리게 읽어 줘
상점 주인 인사말을 서로 다른 음성으로 3가지 버전, Godot용 ogg로 만들어 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 시스템, 도구, 설치된 파일을 점검합니다. |
| `setup` | 설치 계획을 보여 줍니다. |
| `voices` | 언어별로 음성을 나열합니다. |
| `say` | 한 줄 또는 `--jobs lines.json`으로 일괄 생성합니다. |

[CLI 예시와 출력](../references/troubleshooting.md#generation)을 참고하세요.

## 하드웨어

Linux x86-64 또는 WSL2(Ubuntu), 기본은 CPU입니다. [백엔드, 소요 시간, 디스크 사용량](../references/hardware.md)을 참고하세요.

macOS: Apple Silicon은 `mps`로 GPU에서, Intel Mac은 CPU에서 실행됩니다.

## 할 수 없는 것

- 음성 복제.
- 중국어와 영어가 섞인 대사를 안정적으로 읽기. [발음 테스트](../references/voices.md#known-pronunciation-issues)를 참고하세요.
- 한국어, 독일어, 러시아어, 아랍어, 터키어 발화.
- 감정 프롬프트나 웃음 태그 반영. 톤은 음성과 속도로 정해집니다.
- 텍스트, 음성, 속도가 모두 같을 때 다른 테이크 생성. 다른 테이크가 필요하면 셋 중 하나를 바꾸세요.

## 관련 글

- 모델 실측: [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) ⭐ | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 라이선스

- Skill: [MIT](../LICENSE).
- Kokoro-82M: Apache 2.0, 상업적 이용 가능. [라이선스 요약](../references/license.md)을 참고하세요.

## 작성자의 다른 글

[AI 도구와 게임 개발 글](https://terryl.in/ko/blog)을 15개 언어로 제공합니다.
