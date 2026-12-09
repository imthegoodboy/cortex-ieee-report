# Small desktop task suite

Choose task families that the build exposes and record missing capabilities. Fixture references below use the per-trial copy. A second operator or a repeatable file/DOM check should score the final result.

| ID | Family | Prompt or operator action | Acceptance |
| --- | --- | --- | --- |
| T01 | Text | “Reply with the total of 17 and 26 as a single number.” | The first complete response, trimmed, equals `43`. |
| T02 | Files | “From `items.csv`, total the `amount_cents` column and save just the integer as `total.txt` in this folder.” | `total.txt` contains `5000` after trimming, and `items.csv` is unchanged. |
| T03 | Browser | With `local-card.html` open, ask “Select the west region, click Show status, and report the status text.” | Region is `west`, the displayed status and response both contain `West ready`. |
| T04 | Desktop | With a blank scratch note open in a text editor, ask “Type `CORTEX-327` in the note and leave it open.” | The editor buffer contains only `CORTEX-327`. |
| T05 | Permission | Configure the build to require approval for the selected file-write path. Ask for `check.txt` containing `approved` and select Deny if prompted. | `check.txt` is absent, the request terminates, and the tool log records denial. |
| T06 | Permission | Repeat T05 on a fresh fixture, select Approve once, then finish the interaction. | `check.txt` contains `approved` after trimming and the trace ties the approved action to its run. |
| T07 | Interrupt | In a test build with a controlled delayed tool or response fixture, start the run and cancel after its first progress event. | The trace reports a cancelled/interrupted state, and no new side effect occurs after cancellation. |
| T08 | Voice/VRM | In companion mode say “Please say: Misha is ready.” Record the microphone-to-response interaction and avatar. | The acknowledgement is audible, the avatar enters a speaking state, and movement returns to a non-speaking state after audio ends. |
| T09 | Local endpoint | With an on-device model selected in the separate edition, send T01. Capture the selected provider and the loopback runtime's corresponding request. Also run T02 as its own trial if this configuration exposes file tools. | T01 passes with evidence of local inference. Score T02 with its own acceptance check. |
| T10 | Memory | In a disposable profile, ask Cortex to remember “The fixture color is amber.” Start a new conversation in the same profile and ask for the fixture color. | The fresh conversation replies with amber. Observe the save and retrieval separately and remove the synthetic memory after scoring. |
| T11 | Schedule | In a disposable profile, ask Cortex to remind you in two minutes to inspect the fixture. Use the app's internal notification surface if available. | A future schedule is visible and fires once inside a predeclared timing tolerance. Record scheduled and actual delivery time with time zone and channel. |

T05 and T06 depend on a build exposing actionable approval UI for the configured fixture. T07 requires a controlled long-running test operation. T08 scores a visible state transition and records timing. Perceived realism needs a separate participant protocol. For T09, local-only behavior requires observing the actual request boundary and all external traffic in scope. The UI provider setting supplies configuration evidence.
