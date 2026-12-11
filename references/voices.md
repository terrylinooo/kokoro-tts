# Voices and languages

From the skill directory, run `python3 scripts/kokoro_tts.py voices` for every voice or `python3 scripts/kokoro_tts.py voices --lang zh` for Mandarin.

The first character of a voice ID sets the pronunciation rules. The second indicates gender (`f` or `m`). Match the voice to the text, such as `z` for Chinese or `j` for Japanese.

| Language | `--lang` values |
|---|---|
| American English | `a`, `en`, `en-us` |
| British English | `b`, `en-gb` |
| Japanese | `j`, `ja` |
| Mandarin Chinese | `z`, `zh` |
| Spanish | `e`, `es` |
| French | `f`, `fr` |
| Hindi | `h`, `hi` |
| Italian | `i`, `it` |
| Brazilian Portuguese | `p`, `pt`, `pt-br` |

Common picks are `af_heart` and `am_michael` for American English, `bm_george` for a steady British male voice, and `zf_xiaoxiao`, `zm_yunjian`, or `zm_yunxi` for Mandarin.

## Known pronunciation issues

- **English.** All five test lines passed, including Claude Code and CLI.
- **Everyday Mandarin.** Traditional Chinese works without conversion. In one test, a recognizer heard `帶著` as `帶住`. The model authors grade all Mandarin voices D and report only a few hours of Mandarin training data. [Official voice grades](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)
- **Mixed Chinese-English.** Zero of 20 lines were fully correct in either Traditional or Simplified. Recognizers heard `bug` as `不` or `波`, missed `PR`, and misrecognized Claude Code, CLI, and `agent`.
- **Other tested languages.** Everyday sentences passed. English tech terms caused errors, including `bug`, `PR`, and Claude Code in Japanese.
