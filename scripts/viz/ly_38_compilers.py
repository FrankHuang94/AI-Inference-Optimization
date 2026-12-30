"""Chapter 3.8: compiler around the model or inside a kernel, timeline, our test, twenty vision cases, what became of the compilers."""
import json
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from story_kit import two_panels
from timeline import column_timeline

LAB = json.loads((K.ROOT / "labs/compiler-fusion/results.json").read_text(encoding="utf-8"))


def moved():
    def around(s, x, y):
        s.rect(x, y + 6, 432, 172, C.TINT[C.COMPUTE], C.COMPUTE, 2); s.text(x + 216, y + 28, "the compiler sees the whole model", 13, bold=True, anchor="middle")
        for i in range(8):
            s.box(x + 16 + (i % 4) * 102, y + 44 + (i // 4) * 64, 94, 52, ["read", "scale", "attend", "add", "scale", "expand", "bend", "add"][i], "", C.INK2, size=12.5, fill=C.SURFACE)

    def inside(s, x, y):
        s.rect(x, y + 6, 432, 172, C.PANEL, C.INK2, 1.6); s.text(x + 216, y + 28, "the engine calls finished kernels", 13, bold=True, anchor="middle")
        for i, (a, b) in enumerate((("attention", "written by people or machines"), ("experts", "written by people or machines"), ("scale and add", "one joined kernel"))):
            s.box(x + 14 + i * 137, y + 50, 130, 112, a, b, C.COMPUTE, size=13, body_size=11.5); s.text(x + 79 + i * 137, y + 154, "own small compiler", 10.5, C.INK2, anchor="middle")
    two_panels("svg/compile-moved.svg", "The compiler did not disappear. It moved inside the kernels", "How a large language model reaches the chip", "Left: by the plan of 2023 to 2025 a compiler recorded and translated the whole model. Right: at the end of 2026 the engine calls finished kernels, and small compilers build each kernel.",
               ("The plan of 2023 to 2025", around, "One change of the model, and the translation starts anew", C.BAD), ("What the engines do at the end of 2026", inside, "Each kernel is built once and used by many models", C.GOOD),
               "Source: our drawing after vLLM, SGLang and TensorRT-LLM source code and posts, December 2026. Simplified.", h=404)


def timeline():
    P, G, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/compile-timeline.svg", "Ten years of compilers, and three retreats in ten weeks", "Blue: a new tool. Green: an engine relies on it. Red: dropped or ended", "Timeline of compilers from TensorRT in 2016 to vLLM's end of compiler work in December 2026.",
                    [("h-tensorrt16", "TensorRT, by NVIDIA", P), ("c21-ms-tvm18", "TVM, by a university", P), ("l38-ms-mlir19", "MLIR, a kit for building compilers", P), ("l38-ms-openxla23", "XLA becomes a shared project", P), ("h-torchcompile23", "torch.compile in PyTorch 2.0", P),
                     ("l38-ms-vllmcore25", "vLLM: \"a core component\"", G), ("l38-ms-hidet25", "Hidet falls silent", X), ("l38-ms-tvmffi25", "A piece of TVM for all engines", G), ("l38-ms-nvfuser26", "nvFuser falls silent", X), ("l38-ms-mojoopen26", "Mojo's compiler is opened", P),
                     ("c21-ms-sgl-retire26", "SGLang removes the compiler", X), ("l38-ms-ptxla26", "PyTorch/XLA is given up", X), ("h-trtremoved26", "TensorRT-LLM removes it", X), ("c21-ms-vllm-stop26", "vLLM stops its development", X)],
                    "Source: data/milestones.csv: papers, release notes and git history, 2016 to 2026.")


def fusion():
    N = [("small steps", "Only small steps:\nscale, bend, add"), ("whole block", "One block of a\nsmall language model"), ("large multiplications", "Only large\nmultiplications")]
    fig, ax = K.figure("A compiler joins small steps. It cannot join large multiplications", "Our test with JAX and XLA on a processor with four cores. Length: time against running step by step", h=4.1, left=.22, bottom=.13, top=.78, right=.95)
    for i, (k, t) in enumerate(N[::-1]):
        r = LAB[k]; b = 100 * r["compiled_ms"] / r["step_by_step_ms"]
        ax.barh(i + .2, 100, height=.34, color=C.WAIT); ax.barh(i - .2, b, height=.34, color=C.COMPUTE)
        ax.text(101, i + .2, f"{r['steps_before']} steps", va="center", fontsize=10.5, color=C.INK2); ax.text(b + 1, i - .2, f"{r['programs_after']} programs, {r['times_as_fast']:.1f}× as fast", va="center", fontsize=11, fontweight="bold")
    ax.set_yticks(range(3), [t for _, t in N[::-1]]); ax.set_xlim(0, 118); ax.set_xticks([0, 50, 100], ["0", "50%", "100% of the time"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/compile-fusion.svg", "Source: labs/compiler-fusion, December 2026, JAX 0.12.2, middle of seven rounds. A processor, not a GPU: the direction counts, not the size.", "What a compiler joins", "; ".join(f"{k}: {LAB[k]['steps_before']} steps become {LAB[k]['programs_after']} programs, {LAB[k]['times_as_fast']} times as fast" for k, _ in N))


def vision():
    q = EK.calc("yolo_tensorrt.csv"); T = [("tensorrt_fp16_ms", "TensorRT, 16 bits", C.GOOD), ("tensorrt_fp32_ms", "TensorRT, 32 bits", C.COMPUTE), ("onnx_ms", "ONNX Runtime", C.BAD)]
    fig, ax = K.figure("For vision models a compiler still wins, and not every compiler", "Times as fast as plain PyTorch. Five models for finding objects on four small NVIDIA boards", h=3.6, left=.2, bottom=.2, top=.75, right=.95); say = []
    for i, (k, n, c) in enumerate(T[::-1]):
        v = sorted(float(r["pytorch_ms"]) / float(r[k]) for r in q); m = st.median(v); ax.scatter(v, [i + (.1 if j % 2 else -.1) for j in range(len(v))], s=46, color=c, alpha=.5, edgecolors="none"); ax.plot([m, m], [i - .28, i + .28], color=C.INK, lw=3); ax.text(m if m > 1 else m - .03, i + .32, f"{m:.2f}×", ha="center" if m > 1 else "right", va="bottom", fontweight="bold", fontsize=11); say.append(f"{n}: {v[0]:.2f} to {v[-1]:.2f}, middle {m:.2f}")
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks(range(3), [n for _, n, _ in T[::-1]]); ax.set_xlim(.4, 5.6); ax.set_ylim(-.5, 2.75); ax.set_xticks([1, 2, 3, 4, 5], ["1× PyTorch", "2×", "3×", "4×", "5×"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/compile-vision.svg", "Source: Ultralytics, maker of the YOLO26 models, 2026, grade C; data/calc/yolo_tensorrt.csv. Bar: middle of 20 cases.", "Twenty vision cases", "; ".join(say))


def alive():
    q = {r["repo"]: r for r in EK.calc("compiler_activity.csv")}
    L = [("modular/modular", "Mojo and MAX"), ("openxla/xla", "XLA"), ("openvinotoolkit/openvino", "OpenVINO"), ("microsoft/onnxruntime", "ONNX Runtime"), ("iree-org/iree", "IREE"), ("apache/tvm", "TVM"), ("pytorch/TensorRT", "Torch-TensorRT"), ("NVIDIA/Fuser", "nvFuser"), ("pytorch/xla", "PyTorch/XLA"), ("hidet-org/hidet", "Hidet"), ("pytorch/glow", "Glow"), ("plaidml/plaidml", "PlaidML"), ("NervanaSystems/ngraph", "nGraph")]
    fig, ax = K.figure("Seven of thirteen are busy, and six have gone quiet", "Changes to the code in the twelve months to 30 December 2026. Blue: busy. Gray: quiet", h=5.0, left=.18, bottom=.07, top=.83, right=.95)
    for i, (k, n) in enumerate(L[::-1]):
        r = q[k]; v = int(r["commits_12m"]); dead = r["commits_last_90d"] == "0" or v < 10; ax.barh(i, max(v, 40), height=.62, color=C.WAIT if dead else C.COMPUTE)
        ax.text(max(v, 40) + 200, i, f"{v:,}" + (f"  last change {K.MONTH(r['last_commit'][:7])}" if dead else ""), va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks(range(len(L)), [n for _, n in L[::-1]]); ax.set_xlim(0, 25500); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/compile-alive.svg", "Source: git history of each project, default branch, our count; data/calc/compiler_activity.csv. Mojo and MAX: one repository with language, library and engine.", "Changes by project", "; ".join(f"{n}: {q[k]['commits_12m']} changes, last in {q[k]['last_commit'][:7]}" for k, n in L))


if __name__ == "__main__":
    moved(); timeline(); fusion(); vision(); alive()
