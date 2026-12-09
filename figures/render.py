"""Generate the four original Cortex report diagrams with Matplotlib."""
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
INK = "#152b3d"
MUTED = "#3e5267"
LINE = "#547087"
BLUE = "#e6f1fb"
TEAL = "#e4f3ef"
AMBER = "#fff0d8"
GRAY = "#f1f5f8"

mpl.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "path", "svg.hashsalt": "cortex-report"})


def canvas(title):
    fig = plt.figure(figsize=(7.2, 3.2), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 1000), ylim=(0, 450))
    ax.axis("off")
    ax.text(42, 411, title, color=INK, fontsize=16, fontweight="bold", va="center")
    return fig, ax


def box(ax, x, y, w, h, title, detail, fill=GRAY):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=12",
        facecolor=fill, edgecolor=LINE, linewidth=0.9, zorder=2,
    ))
    ax.text(x + w / 2, y + h * 0.63, title, ha="center", va="center",
            color=INK, fontsize=9.6, fontweight="bold", zorder=3)
    ax.text(x + w / 2, y + h * 0.32, detail, ha="center", va="center",
            color=MUTED, fontsize=8.2, zorder=3)


def arrow(ax, start, end, label="", label_at=None, style="-|>"):
    ax.add_patch(FancyArrowPatch(
        start, end, arrowstyle=style, color=LINE, shrinkA=0, shrinkB=0,
        mutation_scale=9, linewidth=1.0, zorder=1,
    ))
    if label:
        ax.text(*label_at, label, ha="center", va="center", fontsize=7.7, color=MUTED,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.1}, zorder=4)


def note(ax, text):
    ax.text(42, 24, text, color=MUTED, fontsize=7.4, va="bottom")


def save(fig, name):
    svg_path = HERE / f"{name}.svg"
    fig.savefig(svg_path, metadata={"Date": None})
    lines = svg_path.read_text(encoding="utf-8").splitlines()
    svg_path.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8", newline="\n")
    fig.savefig(HERE / f"{name}.png", dpi=300)
    plt.close(fig)


def architecture():
    fig, ax = canvas("Cortex hosted architecture")
    box(ax, 42, 241, 246, 91, "Electron + React", "Chat and companion UI", BLUE)
    box(ax, 379, 241, 239, 91, "FastAPI + agent", "Context, tool registry, runs", TEAL)
    box(ax, 713, 241, 245, 91, "Model provider", "Inference and tool requests", AMBER)
    box(ax, 42, 72, 246, 91, "Desktop Tool Runner", "Device actions and results", BLUE)
    box(ax, 379, 72, 239, 91, "Persistence", "Conversation and task state")
    box(ax, 713, 72, 245, 91, "External services", "Voice or connected actions")
    arrow(ax, (288, 286), (379, 286), "HTTP / SSE", (333, 307), "<|-|>")
    arrow(ax, (618, 286), (713, 286), "Model API", (665, 307), "<|-|>")
    arrow(ax, (288, 117), (439, 241), "Sidecar WS", (360, 164), "<|-|>")
    arrow(ax, (499, 241), (499, 163), "Records", (499, 202), "<|-|>")
    arrow(ax, (558, 241), (784, 163), "Service APIs", (686, 216), "<|-|>")
    note(ax, "Hosted mode keeps orchestration on the server and eligible desktop actions on the device.")
    save(fig, "architecture")


def agent_loop():
    fig, ax = canvas("One agent turn")
    box(ax, 42, 264, 257, 79, "Build model input", "History + eligible tool schemas", BLUE)
    box(ax, 372, 264, 257, 79, "Call the model", "Read text or structured tool call", TEAL)
    box(ax, 701, 264, 257, 79, "Return or stop", "Answer, interrupt, or budget", GRAY)
    box(ax, 372, 79, 257, 79, "Validate and dispatch", "Schema, permissions, timeout", AMBER)
    box(ax, 42, 79, 257, 79, "Add observation", "Bounded tool result", BLUE)
    arrow(ax, (299, 303), (372, 303))
    arrow(ax, (629, 303), (701, 303), "Finish", (665, 325))
    arrow(ax, (501, 264), (501, 158), "Tool call", (501, 210))
    arrow(ax, (372, 118), (299, 118))
    arrow(ax, (171, 158), (171, 264), "Continue", (171, 210))
    note(ax, "Client progress is streamed during the turn. An interrupt can stop further work.")
    save(fig, "agent-loop")


def companion():
    fig, ax = canvas("Misha companion rendering")
    box(ax, 42, 275, 252, 75, "Companion state", "Animation ID + expression", BLUE)
    box(ax, 42, 104, 252, 75, "Playback context", "Audio element or text cue", BLUE)
    box(ax, 374, 275, 252, 75, "Body animation", "Manifest + retargeted VRMA", TEAL)
    box(ax, 374, 104, 252, 75, "Mouth weights", "Audio bins or text-based cue", TEAL)
    box(ax, 706, 184, 252, 86, "Three.js render loop", "Pose, face, camera, look-at", AMBER)
    arrow(ax, (294, 313), (374, 313))
    arrow(ax, (294, 142), (374, 142))
    arrow(ax, (626, 313), (706, 246))
    arrow(ax, (626, 142), (706, 207))
    note(ax, "Each input updates a different part of the avatar before the frame is drawn.")
    save(fig, "vrm-companion")


def local_inference():
    fig, ax = canvas("Local-model desktop edition")
    box(ax, 42, 249, 255, 88, "Cortex desktop", "Selected model and endpoint", BLUE)
    box(ax, 372, 249, 256, 88, "Local connector", "Stream and parse responses", TEAL)
    box(ax, 703, 249, 255, 88, "Model runtime", "Selected weights on CPU / GPU", AMBER)
    box(ax, 372, 81, 256, 88, "Tool execution", "Cortex validation and policy")
    arrow(ax, (297, 293), (372, 293), style="<|-|>")
    arrow(ax, (628, 293), (703, 293), "Loopback", (665, 316), "<|-|>")
    arrow(ax, (500, 249), (500, 169), "Eligible calls", (500, 208), "<|-|>")
    note(ax, "Reference flow. Tool use depends on the model, runtime, and edition capabilities.")
    save(fig, "local-inference")


if __name__ == "__main__":
    architecture()
    agent_loop()
    companion()
    local_inference()
