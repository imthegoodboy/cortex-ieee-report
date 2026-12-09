# 10 · Mathematical models and measurement formulas

The agent and memory equations below are system abstractions and sizing estimates. The companion equations describe the shared desktop implementation at the revision in the [source baseline](../README.md#source-baseline). Use timestamps and outcomes from the [evaluation protocol](11-evaluation-protocol.md) for empirical results.

## Language model and tool loop

For input context $c$ and tokenized output $y_{1:m}$, an autoregressive model factorizes the conditional probability as

$$
P_\theta(y_{1:m}\mid c)=\prod_{j=1}^{m}P_\theta(y_j\mid c,y_{<j}).
$$

For a Transformer head, the scaled dot-product attention operator is

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\!\left(\frac{QK^\mathsf{T}}{\sqrt{d_k}}+M\right)V.
$$

$Q$, $K$, and $V$ are query, key, and value matrices. $d_k$ is the key dimension. A causal mask $M$ blocks attention to later positions. The expression describes a common inference mechanism used by Transformer language models. Cortex orchestrates calls to those models through their provider interfaces. [Attention Is All You Need](https://arxiv.org/abs/1706.03762)

A Cortex agent step can be represented by $u_t\sim\pi_\theta(\cdot\mid s_t,D_t)$, where $s_t$ summarizes the request and execution history and $D_t$ contains the tool schemas exposed at that step. A structured tool proposal $u_t$ passes through runtime checks. A permitted proposal executes and returns observation $o_t$. A rejected proposal can yield an error observation. The next step uses $s_{t+1}=\operatorname{update}(s_t,u_t,o_t)$. Final response, interruption, or a runtime limit ends the run. The implementation is in `backend/app/agent/main_agent_loop.py` and `backend/app/tools/registry.py`.

A planning inequality for context is $B_{\mathrm{system}}+B_{\mathrm{history}}+B_{\mathrm{tools}}+B_{\mathrm{inputs}}+B_{\mathrm{reserve}}\leq B_{\mathrm{context}}$. Each term is a token count under the model's tokenizer. $B_{\mathrm{reserve}}$ is the space reserved for output. Tool descriptions and observations both consume the available context. Use serialized provider inputs to estimate actual counts.

## Latency and success

- **Visible first-text latency** is $t_{\mathrm{first\ rendered\ text}}-t_{\mathrm{submit}}$. Record first progress separately. A tool status or empty Server-Sent Event (SSE) can appear before the first text. Model time to first generated token requires provider-side instrumentation.
- **End-to-end latency** is $t_{\mathrm{terminal\ event}}-t_{\mathrm{submit}}$. Use a monotonic clock at the client. A useful decomposition follows the critical path through request setup, model steps, validation and tool execution, remote transport when used, and delivery/rendering. Overlapping spans contribute their elapsed union.
- **Tool latency** for a matched call is $t_{\mathrm{result}}-t_{\mathrm{dispatch}}$. Capture each span locally or correlate timestamps with a timebase. Partition retries and failures in the reports.
- **Decode throughput** is $(m-1)/(t_{\mathrm{last\ generated\ token}}-t_{\mathrm{first\ generated\ token}})$ for $m\geq2$ with positive elapsed seconds and provider token timestamps. A client observing text chunks can instead report chunk delay and visible response duration.
- **Tool execution success** is $k_{\mathrm{tool}}/n_{\mathrm{attempted}}$ over dispatched executions. **Task success** is $\hat p=k/n$ over eligible task trials, scored by their final state. Track invalid or blocked proposals separately. Treat an expected policy refusal as success when the task's acceptance check calls for it.

For independent Bernoulli trials and a two-sided 95% Wilson interval, set $z=1.96$ and use

$$
\frac{\hat p + z^2/(2n) \ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n)}}{1+z^2/n}.
$$

Report $k$ and $n$ alongside the interval. Grouped repeats of the same task can be dependent. Use task as the unit for resampling when estimating uncertainty across heterogeneous tasks, and use paired task-level differences for matched mode comparisons. [NIST confidence interval for a proportion](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)

## Local-model memory

Packed weights for $P$ parameters at effective precision $b_w$ bits per parameter use approximately $M_{\mathrm{weights}}=P\,b_w/8$ bytes. Storage metadata, mixed precision, adapters, and tensor padding can raise this amount. For a decoder that stores full key and value histories, a raw KV estimate is

$$
M_{\mathrm{KV}}\approx 2N L T H_{\mathrm{KV}} d_h b_{\mathrm{KV}}.
$$

$N$ is the number of equal-length active sequences, $L$ is the number of layers storing history, $T$ is cached tokens per sequence, $H_{\mathrm{KV}}$ is the number of key/value heads, $d_h$ is elements per head, and $b_{\mathrm{KV}}$ is bytes per stored element. The factor 2 accounts for keys and values. Allocation, cache layout, sliding windows, and shared prefixes affect actual memory. Add runtime workspace and reserve room for the desktop app and OS before comparing against available RAM/VRAM. [PagedAttention](https://arxiv.org/abs/2309.06180)

For a worked estimate, 8 billion parameters at 4 bits occupy about 4 GB (3.73 GiB) before overhead. With one sequence, 32 layers, 4,096 cached tokens, 8 KV heads, 128 elements per head, and a 2-byte cache element, the raw KV term is another 0.50 GiB. Record actual process RAM and device VRAM for each tested model/runtime pair.

## VRM animation and voice timing

In the desktop Web Audio path, let $x_i$ be the byte-scaled frequency-bin magnitude returned by the analyser at frame $t$. With $F$ bins, the companion derives a normalized spectral level $r_t$ and smooths it:

$$
r_t=\sqrt{\frac{1}{F}\sum_{i=1}^{F}(x_i/255)^2},\qquad
s_t=s_{t-1}+\min(1,g_t\Delta t)(r_t-s_{t-1}).
$$

$\Delta t$ is frame time in seconds, capped at $0.05$ by the renderer before it reaches the controller. $g_t=26$ on attack ($r_t>s_{t-1}$) and $g_t=10$ on release. Below $s_t=0.018$ the target mouth weights are zero. Otherwise, frequency-band averages and a text-timing hint drive five vowel-like mouth expressions. Targets cap at $0.88$. Each expression smooths toward its target with gain 22 on the rise and 13 on the fall, and weights under $0.012$ snap to zero. The analysed values are normalized spectral bytes. When analyser data is unavailable, the active playback path can synthesize a drive for the text hint. See `frontend/src/companion/vrm/MishaRenderer.ts` and `frontend/src/companion/vrm/MishaLipSyncController.ts` in the shared source.

For an elapsed sample window $\Delta t_{\rm ms}$ and $F_{\rm frames}$ sampled frames, the companion FPS monitor rounds $1000 F_{\rm frames}/\Delta t_{\rm ms}$ after at least 1 s. Benchmark frame time directly and report its median and p95. For audio and motion alignment, report $t_{\rm motion\ onset}-t_{\rm audio\ onset}$ in milliseconds using the same synchronized capture, with a fixed movement threshold and stated sampling precision. The monitor is in `frontend/src/companion/vrm/MishaPerformanceMonitor.ts`.
