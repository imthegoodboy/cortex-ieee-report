# 13 · References

Use the [BibTeX file](../paper/references.bib) for citations already wired into the manuscript. These sources cover the related work, standards, and implementation references used in the study kit.

## Research

- S. Yao et al., *ReAct: Synergizing Reasoning and Acting in Language Models*, ICLR 2023. Background for model action and observation loops. [Paper](https://arxiv.org/abs/2210.03629)
- S. Zhou et al., *WebArena: A Realistic Web Environment for Building Autonomous Agents*, ICLR 2024. Reproducible web-task environments. [Paper](https://arxiv.org/abs/2307.13854)
- T. Xie et al., *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments*, NeurIPS 2024. Execution-based computer task evaluation. [Paper](https://arxiv.org/abs/2404.07972)
- A. Vaswani et al., *Attention Is All You Need*, NeurIPS 2017. Scaled dot-product attention. [Paper](https://arxiv.org/abs/1706.03762)
- W. Kwon et al., *Efficient Memory Management for Large Language Model Serving with PagedAttention*, SOSP 2023. Background on key-value cache size and layout. [Paper](https://arxiv.org/abs/2309.06180)
- NIST/SEMATECH, *e-Handbook of Statistical Methods*. Confidence intervals for proportions. [Handbook](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)

## Protocols and runtime documentation

- WHATWG and IETF describe SSE and WebSocket, respectively. [SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html) · [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455)
- Khronos and the VRM Consortium document the avatar and motion formats. Pixiv documents the renderer's VRM animation library. [glTF](https://www.khronos.org/gltf/) · [VRM](https://github.com/vrm-c/vrm-specification) · [VRMA](https://vrm.dev/en/vrma/) · [three-vrm-animation](https://pixiv.github.io/three-vrm/docs/modules/three-vrm-animation.html)
- OpenAI describes the Realtime WebSocket interface used by the shared voice path. [OpenAI Realtime](https://developers.openai.com/api/docs/guides/voice-websockets?voice-api=realtime)
- Runtime providers document their local model interfaces. Check the [recommendations chapter](09-local-model-recommendations.md) for exact model cards and artifacts. [Ollama](https://docs.ollama.com/api/openai-compatibility) · [LM Studio](https://lmstudio.ai/docs/developer/openai-compat) · [llama.cpp server](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- IEEE documents the conference template. [IEEE conference manuscript templates](https://cai.ieee.org/2025/manuscript-templates-for-conference-proceedings/) · [IEEEtran](https://ctan.org/pkg/ieeetran)
