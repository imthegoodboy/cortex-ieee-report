# 09 · Choose a local model

Start with **Qwen3-4B-Instruct-2507** for general text on a machine with roughly 16 GB of system or unified memory, subject to available headroom. It is an instruction-tuned model with a non-thinking-only template. Choose the smallest model that meets your task requirements, then compare a larger model on the same tasks. These are candidates for testing in the separate desktop edition.

| Hardware and task | Candidate | Example Ollama tag and advertised download |
| --- | --- | --- |
| CPU-only laptop with about 8 GB system RAM | Qwen3-1.7B for short chat and summaries | `qwen3:1.7b-q4_K_M`, 1.4 GB. [Model card](https://huggingface.co/Qwen/Qwen3-1.7B) · [Runtime tags](https://ollama.com/library/qwen3/tags) |
| Laptop with about 16 GB system or unified memory | Qwen3-4B-Instruct-2507 for routine text and a first tool-calling trial | `qwen3:4b-instruct-2507-q4_K_M`, 2.5 GB. [Model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) · [Runtime tags](https://ollama.com/library/qwen3/tags) |
| Machine with about 8 GB dedicated VRAM or 16 GB unified memory | Qwen3-8B when the smaller candidate misses task requirements | `qwen3:8b-q4_K_M`, 5.2 GB. [Model card](https://huggingface.co/Qwen/Qwen3-8B) · [Runtime tags](https://ollama.com/library/qwen3/tags) |
| Similar machine with image input requirements | Qwen3-VL-4B-Instruct for a screenshot interpretation trial | `qwen3-vl:4b-instruct-q4_K_M`, 3.3 GB. [Model card](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct) · [Runtime tags](https://ollama.com/library/qwen3-vl/tags) |
| Workstation with about 24 GB dedicated VRAM or unified memory | gpt-oss-20b for testing longer reasoning and structured tool workflows | `gpt-oss:20b`, 14 GB. Use a runtime that handles its Harmony format. [Model card](https://huggingface.co/openai/gpt-oss-20b) · [Runtime tags](https://ollama.com/library/gpt-oss/tags) |

The tiers are illustrative. Ollama's published package sizes are disk downloads checked on 9 December 2026. Peak runtime memory also includes the key-value cache, temporary buffers, application overhead, and vision processing when enabled. Dedicated GPU VRAM is a separate pool from system RAM. With unified memory, the operating system and other applications share that pool.

## Fit the model to the work

1. **Check resources and licensing.** Record available RAM and VRAM after starting Cortex. Use an instruction or chat checkpoint supported by the runtime. Verify the publisher and the license of the exact artifact and record its revision or digest.
2. **Set a modest context.** Start with a 2,048 to 4,096 token context for a short text probe. Enlarge it to hold Cortex's system instructions, tool schemas, conversation, tool results, and output allowance. Record the actual context and output limit.
3. **Measure the full request.** Test cold and warm launches. Capture milliseconds to first visible text, generation tokens per second, and peak RAM or VRAM, with units and measurement method.
4. **Test the needed capabilities.** Run the same chat, mock tool-call, or synthetic image tasks for each candidate. Record the runtime version, chat template, quantization, offload configuration, and task success. In Ollama, the model ID can be used in the [connection test](08-local-model-connection.md). Other runtimes may expose different IDs for equivalent weights.
5. **Adjust one setting at a time.** If load fails, reduce context, release memory, or select a smaller artifact. If load succeeds but test quality is poor, try a higher-precision quantization or the next model size and run the same checks again.

For the report, identify recommendations as hardware-dependent starting points. A measured comparison should list the exact weights, quantization, runtime, model template, context, hardware, and task fixtures.
