"""Chapter 3.13: map of the media software, timeline, the walk of one picture, batching, gain over Diffusers, days until a new model runs."""
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG, wrap
from timeline import column_timeline


def layers():
    EK.bands("svg/mlayer-map.svg", "Five kinds of media software", "Each row serves another user", "Five rows. For a person: ComfyUI. For a program: Diffusers. For a service: SGLang Diffusion, vLLM-Omni, TensorRT-LLM and xDiT. For speech: whisper.cpp, faster-whisper and the text engines. For voice calls: LiveKit Agents and Pipecat.",
             [("For a person", "pictures, clips", C.INK, [("ComfyUI", "connect blocks, press run")]),
              ("For a program", "pictures, clips", C.INK, [("Diffusers", "one readable recipe for each model. The engines read its files")]),
              ("For a service", "pictures, clips", C.COMPUTE, [("SGLang Diffusion", "part of a text engine"), ("vLLM-Omni", "stages in a chain"), ("TensorRT-LLM", "NVIDIA only, beta"), ("xDiT, LightX2V", "split one job")]),
              ("For speech", "sound to text, text to sound", C.MEMORY, [("whisper.cpp", "any computer"), ("faster-whisper", "small servers"), ("vLLM, SGLang", "speech as one more model")]),
              ("For voice calls", "runs no model itself", C.NETWORK, [("LiveKit Agents", "95 add-on packages"), ("Pipecat", "63 service folders")])],
             "Source: source code at the versions in the table of players, December 2026.", gap=14)


def timeline():
    P, G, M, V = C.COMPUTE, C.GOOD, C.MONEY, C.NETWORK
    column_timeline("svg/mlayer-timeline.svg", "First tools for one person, then the text engines moved in", "Blue: a new program or step. Green: taken into a text engine. Orange: money. Violet: a deal", "Timeline of media software from May 2022 to November 2026.",
                    [("l313-ms-diffusers", "Diffusers, the common library", P), ("l313-ms-whisper-cpp", "whisper.cpp, three days after Whisper", P), ("l313-ms-comfyui", "ComfyUI begins", P), ("l313-ms-livekit-agents", "LiveKit Agents, for voice calls", P),
                     ("l313-ms-xdit", "xDiT splits one picture over chips", P), ("l313-ms-fastvideo", "FastVideo, from a university", P), ("l313-ms-vllm-speech", "vLLM writes down speech", G), ("c214-ms-sgld", "SGLang makes pictures", G),
                     ("c214-ms-vllmomni", "vLLM-Omni, a sister project", G), ("l313-ms-comfy-30m", "ComfyUI raises $30 million", M), ("l313-ms-sgl-batching", "SGLang can batch pictures", P), ("l313-ms-nemo-split", "NVIDIA's NeMo keeps only speech", P),
                     ("l313-ms-dg-daily", "Deepgram agrees to buy Pipecat's maker", V), ("c214-ms-trt-visual", "TensorRT-LLM makes pictures", G), ("l313-ms-mixfusion", "Sizes can be mixed in one batch", P)],
                    "Source: data/milestones.csv: package index, git history and company posts, 2022 to 2026.")


def walk():
    q = {(r["case"][:15], r["unit"], r["part"]): r for r in EK.calc("media_stage_share.csv")}; k = "MiniMax H3 clip"; w = "MiniMax H3 weig"
    p = lambda a, b, c: float(q[a, b, c]["percent"])
    s = SVG(960, 476, "One job, three parts, and only the middle one repeats", f"A request passes a queue, the prompt reader once, the main model 49 times and the pixel part once. For MiniMax H3 the prompt reader is {p(w, 'GB', 'prompt reader'):.0f}% of the weights and {p(k, 'time s', 'read the prompt')}% of the time.")
    s.heading("One job, three parts, and only the middle one repeats", "No tokens, no waiting line inside the batch, and the length of the job is known before it starts")
    B = [(28, 118, "Queue", "takes the first job, alone", C.WAIT), (176, 176, "Read the prompt", "a language model, once", C.MEMORY), (386, 260, "Clean the noise", "the whole model over the whole picture, 20 to 50 times", C.COMPUTE), (680, 150, "Make pixels", "a small model, once", C.MEMORY), (860, 72, "File", "", C.WAIT)]
    for i, (x, bw, a, b, c) in enumerate(B):
        s.box(x, 96, bw, 74, a, b, c, size=14, body_size=12)
        if i:
            s.line(B[i - 1][0] + B[i - 1][1] + 2, 133, x - 2, 133, arrow=True)
    s.path("M610,172 C610,206 422,206 422,174", C.COMPUTE, 2.2, arrow=True); s.text(516, 218, "again, with a little less noise", 12.5, C.INK2, anchor="middle")
    s.text(28, 254, "The same three parts of MiniMax H3, a model for clips", 14, bold=True)
    for y, lab, parts in ((284, "Share of the weights in memory", [("prompt reader", p(w, "GB", "prompt reader"), C.MEMORY), ("main model", p(w, "GB", "main model"), C.COMPUTE), ("pixels", p(w, "GB", "pixel part"), C.INK3)]),
                          (366, "Share of the time for one clip", [("", p(k, "time s", "read the prompt"), C.MEMORY), ("main model", p(k, "time s", "49 passes"), C.COMPUTE), ("pixels, file and the rest", 100 - p(k, "time s", "49 passes") - p(k, "time s", "read the prompt"), C.INK3)])):
        s.text(28, y, lab, 13, C.INK2); x = 28
        for n, v, c in parts:
            bw = 904 * v / 100; s.rect(x, y + 10, max(bw - 1, 1.5), 34, c, r=3)
            if bw > 130:
                s.text(x + bw / 2, y + 32, f"{n} {v:.0f}%", 13, "#ffffff", True, "middle")
            elif n:
                s.text(x + bw - 4, y + 60, f"{n} {v:.0f}%", 12, C.INK2, anchor="end")
            x += bw
    s.text(28, 366 + 60, f"prompt reader: {p(k, 'time s', 'read the prompt')}%", 12, C.INK2)
    s.source("Source: SGLang cookbook (weights) and vLLM post of 1 September 2026 (time, eight B300, 56.9 seconds); data/calc/media_stage_share.csv."); s.save("svg/mlayer-walk.svg")


def batching():
    q = EK.calc("media_batching.csv"); f = lambda t: [(int(r["together"]), float(r["throughput_times_one_by_one"])) for r in q if r["test"] == t]
    fig, ax = K.figure("Together, writing gets twenty times cheaper and cleaning does not", "Pictures for each second of chip time, against one job at a time. The two halves of one model, GLM-Image", h=4.6, right=.8, bottom=.18, top=.8)
    for t, c, n in (("GLM-Image writing part", C.MEMORY, "Writing a plan,\ntoken by token"), ("GLM-Image cleaning part", C.COMPUTE, "Cleaning the noise")):
        v = f(t); ax.plot(*zip(*v), "o-", color=c, lw=2.4, ms=7); ax.text(v[-1][0] * 1.12, v[-1][1], f"{n}\n{v[-1][1]:.1f}×" if v[-1][1] > 2 else f"{n}\n{v[-1][1]:.2f}×", va="center", fontweight="bold", color=C.INK)
    ax.set_xscale("log", base=2); ax.set_xticks([1, 2, 4, 8, 16, 32], ["1", "2", "4", "8", "16", "32"]); ax.set_xlim(.9, 34); ax.set_ylim(0, 22); ax.set_yticks([1, 5, 10, 15, 20], ["1×", "5×", "10×", "15×", "20×"]); ax.set_xlabel("Jobs taken together"); ax.axhline(1, color=C.INK3, lw=1, ls="--")
    K.save(fig, "charts/mlayer-batching.svg", "Source: LMSYS and Huawei, 5 August 2026, company test on Ascend chips, number format not stated, grade D; data/calc/media_batching.csv.", "Batching for two halves of one model", "; ".join(f"{t}: " + ", ".join(f"{a} jobs {b}" for a, b in f(t)) for t in ("GLM-Image writing part", "GLM-Image cleaning part")))


def against():
    q = sorted(EK.calc("media_vs_diffusers.csv"), key=lambda r: float(r["times_as_fast_as_diffusers"])); m = st.median(float(r["times_as_fast_as_diffusers"]) for r in q)
    col = {"vLLM-Omni": C.COMPUTE, "vLLM-Omni own pipeline": C.COMPUTE, "SGLang": C.INK}
    fig, ax = K.figure("From nothing to six times, and no outside test among them", "Times as fast as Diffusers, same model and chips. Every row was measured by the engine's side, a chip maker or a rival", h=6.4, left=.47, bottom=.12, top=.86, right=.95)
    for i, r in enumerate(q):
        v = float(r["times_as_fast_as_diffusers"]); e = r["engine"].replace(" own pipeline", ""); c = col.get(e, C.INK3)
        ax.plot([1, v], [i, i], color=C.GRID, lw=5, zorder=1); ax.plot(v, i, "o", ms=9, color=C.BAD if v < 1 else c, zorder=3); ax.text(max(v, 1) * 1.06, i, f"{v:.2f}×" + (" slower" if v < 1 else ""), va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(range(len(q)), [f"{r['engine'].replace(' own pipeline', '')}: {r['model_and_job'].split(',')[0]}, {r['chips'].replace('1 chip, 80 GB, not named', '1 chip')}" + (", no compiler" if "no compiler" in r["model_and_job"] else "") for r in q], fontsize=10)
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_xscale("log"); ax.set_xlim(.9, 8); ax.set_xticks([1, 2, 4, 6], ["1× Diffusers", "2×", "4×", "6×"]); ax.xaxis.minorticks_off(); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/mlayer-diffusers.svg", f"Source: company posts, recipes and papers, 2026, grades C and D; data/calc/media_vs_diffusers.csv. Middle of the 14: {m:.2f}×.", "Gain over Diffusers", "; ".join(f"{r['engine']}, {r['model_and_job']}: {r['times_as_fast_as_diffusers']}" for r in q))


def days():
    q = EK.calc("media_support_days.csv"); F = ["ComfyUI", "SGLang", "Diffusers", "vLLM-Omni", "TensorRT-LLM"]; fig, ax = K.figure("A new model runs in ComfyUI the same day", "Days from public weights to the first stable version that contains the model. Nine open models since November 2025", h=4.4, left=.16, bottom=.17, top=.8, right=.94)
    d = []
    for i, f in enumerate(F[::-1]):
        v = [max(0, int(r["days_to_stable_tag"])) for r in q if r["framework"] == f and r["days_to_stable_tag"].lstrip("-").isdigit()]; m = st.median(v); d.append(f"{f}: middle {m:g} days, {min(v)} to {max(v)}, {len(v)} models")
        for x in v:
            ax.plot(x + 1, i, "o", ms=8, color=C.COMPUTE, alpha=.45, mec="none")
        ax.plot([m + 1] * 2, [i - .3, i + .3], color=C.INK, lw=3); ax.text(m + 1, i + .34, f"{m:g}", ha="center", va="bottom", fontweight="bold", fontsize=11)
    ax.set_yticks(range(len(F)), F[::-1]); ax.set_xscale("log"); ax.set_xticks([1, 8, 31, 101, 366], ["0", "7", "30", "100", "365"]); ax.xaxis.minorticks_off(); ax.set_xlim(.85, 480); ax.set_ylim(-.5, len(F) - .2); ax.grid(axis="y", visible=False); ax.set_xlabel("Days")
    K.save(fig, "charts/mlayer-days.svg", "Source: git history and maker's pages, December 2026, our count; data/calc/media_support_days.csv. Bar: the middle. TensorRT-LLM brought no stable version between April and November 2026, so its days also measure its release habit.", "Days to a stable version", "; ".join(d))


if __name__ == "__main__":
    layers(); timeline(); walk(); batching(); against(); days()
