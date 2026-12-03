# Graphics card memory

[Français](vram.md)

VRAM is graphics card memory. The pilot computer has an NVIDIA RTX 4070 with 12 Go.
Windows, other applications and calculations also use this memory.
Model file size does not equal total required memory.

## Pilot choices

Vision uses Qwen3-VL 8B with Ollama. OCR, optical character recognition, uses the processor separately.
The pilot avoids running vision and OCR on the graphics card together.
A smaller model variant remains an option to evaluate, without silently replacing the selected model.

## Recorded measurement

The observed total peak was 8 693 MiB, sampled each second.
Context was 4 096 and generation budget was 2 048 tokens, the model's text units.
Two accepted private trials took 30,25 s and 16,43 s, including loading and unloading.
A third trial was rejected for an incomplete response.

These trials do not guarantee every image or context will work within 12 Go.
They cannot provide a reliable percentile. Future reports must separate memory, duration and failures.
Read the [Phase 2 tutorial](../tutorial/phase-2.en.md).
