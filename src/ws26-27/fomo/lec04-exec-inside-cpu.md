---
kind: page
section: Lectures
course: FOMO
lecture: 04
topic: Code execution on a CPU
title: Lecture 04 — Code Execution on a CPU
subtitle: Instruction stages, pipelining, superscalar and out-of-order execution, branch prediction, internal accelerators, and the ISAs underneath.
win: You can draw the pipeline timeline of a short program, say which instructions an OoO core may reorder, explain what a misprediction costs, and compare CISC, RISC and RISC-V. This is the base of lessons 0004 and 0010.
out: lectures/04-exec-inside-cpu.html
---

## 1. Learning goals

| Goal | Where it is tested |
| --- | --- |
| Name the five instruction stages | lesson 0004, section 1 |
| Count cycles for subscalar, pipelined and superscalar CPUs | lesson 0004, calculations |
| Explain OoO execution and Hyper-Threading | exam question 1 [[p.21]] |
| Explain branch prediction and branch-free code | exam question 2 [[p.21]] |
| Compare CISC, RISC, RISC-V and Arm in servers | exam question 3 [[p.21]] |

## 2. Instruction stages

The deck uses a RISC-like CPU as its example [[p.3]].

| Stage | Does |
| --- | --- |
| Fetch | gets the instruction from the cache |
| Decode | determines the operation and the inputs it needs |
| Execute | performs the operation |
| Memory | reads inputs from memory if needed |
| Write | writes the results back into registers |

[[p.4]]

## 3. Implicit parallelism inside one core

A subscalar CPU runs one instruction at a time through all stages [[pp.5–6]].
Pipelining overlaps the stages of different instructions; it is the fundamental way to parallelize implicitly [[p.7]].
A superscalar CPU issues multiple instructions per cycle, e.g. 4 on a 4-way CPU; Hyper-Threading relies on this [[p.8]].

Out-of-order execution runs instructions when their input data is available rather than strictly in program order [[p.9]].
In the example, `r6 ← r7 * r8` is independent of `r1 ← r2 / r3` and `r4 ← r1 + r5`, so it can run in parallel or before them [[p.9]].
Hyper-Threading relies on OoO execution to keep resources busy [[p.9]].

## 4. Branches

In the program `(1) jmp HERE; (2) …; (3) …; HERE: (6) …`, a CPU without prediction has already fetched instructions 2 and 3 and must discard them [[pp.10–11]].
With prediction, the CPU guesses the jump and fetches instruction 6 next [[p.12]].

A branch prediction unit answers: will the branch at this address be taken, and if so, to which target [[p.13]]?
CPUs predict loops, jumps and IFs with different logic; the 1-bit last-time predictor is a toy example, modern CPUs use much execution history, and some AMD CPUs even had neural-network-based predictors [[p.13]].

### 4.1 Removing branches

Branching code can be rewritten to compute unconditionally: the month example adds `mdelta = cur.month - prev.month` instead of testing `prev.month < cur.month` [[p.14]].
This trades more compute for no branches, and works because months are known to increase monotonically without holes [[p.14]].

## 5. Internal accelerators

| Unit | Purpose |
| --- | --- |
| FPU | floating point; several units, shared across cores, not always 1:1 |
| Vector instructions | data-parallel operations on vectors (SIMD), next lecture |
| Crypto extensions | partial hardware for common crypto, e.g. Intel AES-NI |
| NPUs | tensor-style operations, e.g. AMD AI engines in consumer CPUs |

[[p.15]]

## 6. Instruction sets

| | CISC | RISC |
| --- | --- | --- |
| Instructions | complex internally (micro-code) | execute in predictable, equal time |
| Timing | variable: complexity and speculation | modern RISC also speculates |
| Memory and compiling | saves memory, easier to compile to | more memory, harder to compile for — not an issue today |
| Used in | x86 | Arm |

[[p.16]]

RISC and CISC are not so different in practice: NVIDIA's Arm-based Grace C1 has 72 Neoverse V2 cores with 4 x 128-bit SVE2 units, 114 MB L3 and up to 512 GB/s memory bandwidth; Intel's Xeon Gold 6542Y has 24 cores, 48 threads and 60 MB cache; both are rated 250 W [[p.17]].

### 6.1 RISC-V

RISC-V is a fifth-generation open, royalty-free RISC ISA (UC Berkeley, ~2010) that anyone may implement or extend — unlike x86 (Intel/AMD only) and Arm (licensed) [[p.18]].
Its base RV32I/RV64I has integer operations only, not even mul/div; extensions add M (mul/div), A (atomics), F/D (floating point), C (16-bit compressed) and V (vector, 2021); profiles such as RVA23 fix combinations [[p.18]].
A simple ISA does not mean a simple CPU: pipelining and speculation apply too [[p.18]].
NVIDIA GPUs hide 10–40 RISC-V microcontrollers per chip; the GPU System Processor runs much of what used to be the driver [[p.19]].

## 7. Summary

Servers have multiple CPUs, each multicore and hyper-threaded; multicore and NUMA execution can be controlled from outside, hyper-threading is handled inside the CPU [[p.22]].
Execution is efficient when the CPU speculates correctly through prefetching and branch prediction; efficient software uses these features, or at least does not work against them [[p.22]].

## 8. Exercises

The deck's exam-style questions [[p.21]]:

```exam
Argue | An n-way superscalar CPU can always execute n instructions in parallel. True? Explain why.
Explain | Can a last-time branch predictor learn the pattern of `if (x%2==0) do A else do B` in a loop? Which predictor would work, and how?
Argue | Arm CPUs are spreading in server workloads. What limitations, if any, must applications overcome on Arm vs x86?
```

## 9. Quick check

```mcq
Q: Which instruction can an OoO core run first in (1) r1 ← r2 / r3, (2) r4 ← r1 + r5, (3) r6 ← r7 * r8?
- (3), it is independent
- (2), it is short
- None, order is fixed
A: 1
Why: (2) depends on (1); (3) does not [[p.9]].

Q: What does a branch-free rewrite trade?
- More compute for no branches
- Fewer instructions for more branches
- Memory for speed
A: 1
Why: The month example computes a delta unconditionally [[p.14]].

Q: Which RISC-V extension adds atomics?
- A
- M
- V
A: 1
Why: M = mul/div, A = atomics, V = vector [[p.18]].
```

## 10. Further reading

Slides: Lecture 04 Code Execution on a CPU, pp.1–22. Practice: lesson 0004 and practice lesson 0010. Reference: numbers to know, glossary, slide checklist.
