# Mission: CUDA for PMPP (TU Darmstadt)

## Why

Get a high grade in *Programming Massively Parallel Processors*: understand the material deeply enough to write any CUDA exercise kernel myself and to answer the "why" questions in the exam — not to fiddle with code until it happens to run.

## Success looks like

- I can write a kernel for a new problem (map, stencil, reduction, histogram) and explain why it is correct.
- I can read unfamiliar CUDA and say: which thread does what, which memory space it touches, whether there is a race, and whether a barrier is needed.
- I can answer concept questions from the exam: coalescing, occupancy, shared memory, atomics, the memory model, Amdahl, stream semantics.
- I can debug "silent" failures — programs that do not crash but produce wrong numbers.

## Constraints

- GPU access only through the Lichtenberg cluster (SLURM). Local machine is macOS arm64 with no CUDA.
- Exercises live in this repo; the agent **does not** write exercise code, only explains and hints (see `AGENTS.md`).
- Course progress sets the pace: weekly exercises plus a final exam; the final project adds up to ⅔ of a grade bonus but only if the exam is passed.
- All `PMPP-AI-study/` material is written in English.

## Out of scope

- Extreme tuning (Tensor Cores, multi-GPU, CUDA Graphs as an optimisation target) unless the course requires it.
- Other parallel frameworks (OpenCL, SYCL, HIP) beyond the terminology mapping the slides provide.
