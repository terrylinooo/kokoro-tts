# Hardware and backends

- CPU runs on x86-64 Linux. On Linux, the default `setup --backend auto` selects CPU. On a 6-core Intel Core Ultra 5 laptop, median generation was about 2 s per line after loading. Python and model startup range from about 1 s with a warm disk cache to tens of seconds cold.
- For NVIDIA, use `setup --backend cuda` and approve the plan to install CUDA PyTorch. `say --device cuda` selects the GPU explicitly. By default, `say` uses the device saved during setup, falling back to CPU.
- On Windows, run the agent inside WSL2 (Ubuntu) with the CPU backend.

`setup --backend cpu` uses the CPU build of PyTorch, avoiding several GB of CUDA libraries. Allow ~2.2 GB for the CPU Python environment (PyTorch, Kokoro, and Misaki with English, Japanese, and Chinese support), plus ~0.35 GB for the weights and voices.

Setup uses Python 3.11. Kokoro supports 3.10–3.12. The Python dependencies bundle espeak-ng for English pronunciation.

## macOS

- Apple Silicon: `setup --backend auto` selects `mps` and installs the standard macOS PyTorch build from PyPI. Generation sets `PYTORCH_ENABLE_MPS_FALLBACK=1`, as the Kokoro README recommends, so the few operations MPS lacks run on the CPU. `--device cpu` also works.
- Intel Macs: setup selects `cpu` and installs PyTorch 2.2.2, the last Intel macOS build, with `numpy<2` and `transformers<4.57`.
- Install the tools with Homebrew. espeak-ng comes with the Python dependencies.

```bash
brew install uv ffmpeg
```

## Storage

- Runtime: `~/.local/share/kokoro-tts`. Override with `KOKORO_TTS_HOME` or its fallback `KOKORO_HOME`. The runtime contains `.venv` and `state.json`.
- Weights and voices: Hugging Face cache at `~/.cache/huggingface`. Override with `HF_HOME`.
