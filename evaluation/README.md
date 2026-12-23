# Cortex evaluation kit

Use the protocol in Section VI of the accompanying paper to run the [fixture tasks](tasks.md). This directory contains synthetic task inputs, blank end-to-end templates, and separately recorded component observations. Choose an output location outside the source tree for run data.

## Setup and capture

1. Copy `fixtures/` to a new disposable folder before each trial. Save a fresh copy of `config.template.json` for each configuration, replacing nulls where values are relevant.
2. Run the prompt and check its acceptance rule. Capture a row in a copy of `runs.template.csv`. Keep separate tool observations in a copy of `tools.template.csv`, using `run_id` for the join.
3. Compute medians and nearest-rank p95s using the applicable rows. Report the number of timings behind each statistic. Use `summary.template.csv` for one row per configuration, task family, and cold/warm state. Section VI defines the privacy and completion measures for the planned trials.

## Run fields

- `status` is `pass` or `fail` on an eligible run, `unsupported` when the capability is absent, or `invalid` for a documented setup or instrumentation exclusion. `failure_category` records the reason for a failure or exclusion.
- `progress_ms` and `first_text_ms` give time after submit until visible progress and non-empty rendered text. `terminal_ms` is time after submit until the terminal event. For timeout, it records the observation deadline and `failure_category` becomes `timeout`. For camera or voice runs, record these events only where they apply.
- `peak_ram_mib` and `peak_vram_mib` cover the measured local processes or device as recorded in the config. `output_tokens` and `decode_ms` are optional provider-side values. `fps_median` and `frame_time_p95_ms` describe profiled companion runs. `mouth_audio_offset_ms` is motion onset minus audible speech onset on a shared timebase.
- `artifact_ref` points to sanitized fixture checks, recordings, or traces. Use local relative identifiers in a published dataset. Leave missing numeric observations blank.

## Tool fields

`outcome` is `success`, `execution_error`, `timeout`, `cancelled`, `blocked`, or `invalid_args`. `dispatch_ms` and `result_ms` are offsets since run start measured on the same clock. Use a new call ID for each execution attempt and use `attempt` to track retries. Record policy denials and schema rejections without manufacturing dispatch timestamps.

## Summary fields

`planned` counts all recorded trial rows. `eligible` counts passes and failures. `unsupported`, `invalid`, and `timeouts` are distinct diagnostic counts, with timeouts included in eligible failures. `success_rate` is `passed/eligible`. `terminal_n` counts eligible trials with a recorded terminal latency or timeout threshold. Report timeout thresholds as censored observations or state explicitly when they are excluded from latency percentiles.
