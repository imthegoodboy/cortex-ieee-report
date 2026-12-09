# 08 · Connect a local model

The project owner reports that a separate Cortex desktop edition lets users connect a model running on their computer. The edition's build and adapter have yet to be inspected for this study. The connection described here is a reference design for explaining and testing the feature. The exact settings, supported protocols, and compatibility results belong to the edition that is evaluated.

![Local inference reference architecture](../figures/local-inference.svg)

## Request path

1. The user starts a model runtime and loads an instruction-tuned model that fits their machine.
2. Cortex selects the local provider and uses a model identifier, base URL, and any runtime-specific credential. A discovery request can identify available model IDs. A small chat request confirms the selected model can generate a response.
3. The inference adapter sends the prompt and maps streamed model events to Cortex's text and tool-call events. It associates responses with the active turn, propagates cancellation, and surfaces load or network failures.
4. For a tool-capable model, Cortex validates the requested tool and arguments, checks permissions, and executes through the registered tool path. It returns the tool result using the corresponding call ID so the model can continue. The runtime generates proposals and Cortex owns the execution decision.

Loopback refers to the computer running the adapter. A hosted backend's loopback reaches the server itself. An edition with hosted orchestration would need a client-side inference adapter or an authenticated client relay that explicitly carries requests. A local model, a locally running backend, and a locally executed tool are three separate deployment choices.

## Runtime choices

| Runtime | Example local base URL | Start here |
| --- | --- | --- |
| Ollama | `http://127.0.0.1:11434/v1` | Load an installed local tag. Ollama implements a subset of the OpenAI API and also offers cloud models. [Ollama compatibility](https://docs.ollama.com/api/openai-compatibility) |
| LM Studio | `http://127.0.0.1:1234/v1` | Start the local server and check its displayed port and token settings. [LM Studio endpoints](https://lmstudio.ai/docs/developer/openai-compat) |
| llama.cpp server | `http://127.0.0.1:8080/v1` | Start the server with a supported GGUF and confirm the chat template. [Server reference](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) · [Function calling](https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md) |

These are candidate runtimes for an OpenAI-compatible adapter. Its API subset, model template, and response parser determine which features work together. Confirm the runtime's URL and model ID before using them in Cortex.

## Verify the endpoint before using Cortex

This PowerShell example assumes Ollama is running on loopback with `qwen3:4b-instruct-2507-q4_K_M` installed. It lists model IDs and sends one synthetic prompt. For a different runtime, substitute the URL and exact ID it reports. Supply a runtime token if authentication is enabled.

```powershell
$base = 'http://127.0.0.1:11434/v1'
(Invoke-RestMethod -Uri "$base/models" -TimeoutSec 10).data.id

$request = @{
    Uri = "$base/chat/completions"
    Method = 'Post'
    ContentType = 'application/json'
    TimeoutSec = 120
    Body = @{
        model = 'qwen3:4b-instruct-2507-q4_K_M'
        messages = @(@{ role = 'user'; content = 'Reply with one sentence: Cortex connection test.' })
        stream = $false
    } | ConvertTo-Json -Depth 5
}
$reply = Invoke-RestMethod @request
$reply.choices[0].message.content
```

A working response confirms the basic chat endpoint. Repeat with streaming enabled through Cortex and record time to first visible text, interruption behavior, and whether events stop after cancellation. [Ollama compatibility](https://docs.ollama.com/api/openai-compatibility) · [Qwen3 tags](https://ollama.com/library/qwen3/tags)

## Compatibility checks

| Surface | Pass condition |
| --- | --- |
| Text and streaming | A short chat completes. Streamed output preserves order and displays a clear end, error, or cancellation state. |
| Tool calling | A mock read-only function produces a structured call with valid arguments. Cortex checks permission, correlates its synthetic result to the call, and the model answers using that result. |
| Image input | A compatible vision model and runtime accept a synthetic image and correctly report its content. Image-dependent tasks require this separate check. |
| Voice | Speech capture and playback each have their own data path. The evidence should state whether either path reaches a remote service. |
| Long context | A conversation with tool definitions and fixture results fits the measured input budget, including room for output. |
| Local-only routing | After downloading the model, run a synthetic text turn with networking disabled. In a separate run with networking available, stop the model server and check that Cortex surfaces the error. Inspect network activity for any automatic cloud retry. |

Keep the runtime bound to loopback for these tests. Account services, connected apps, screenshot transmission, embeddings, and voice each have independent network behavior. A local text model establishes the inference destination for that path. Any transition to a cloud model should require an explicit choice before Cortex sends the prompt or existing context.

## Common failures

- A refused connection usually means the server is stopped, the port is incorrect, or the adapter is running on another host.
- A model error warrants checking the runtime's exact ID, loaded state, and chat template.
- Ordinary replies with missing structured calls warrant checking the runtime's tool protocol, model template, and parser against a controlled test.
- An out-of-memory error warrants reducing context or trying a smaller model. Check peak memory during generation, when the cache and working buffers contribute to pressure.

See [model recommendations](09-local-model-recommendations.md) for a starting model and the hardware details to record.
