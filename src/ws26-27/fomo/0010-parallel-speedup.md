---
kind: page
section: Practice lessons
course: FOMO
lecture: 04
topic: Parallel speedup
title: How much faster can it get?
subtitle: One win: predict the speedup of every level of parallelism — pipeline, SIMD lanes, cores, pipeline stages and GPU warps.
win: You can count pipeline cycles, SIMD iterations, Amdahl speedups, pipeline-stage threads and warps for latency hiding, and name what limits each.
out: lessons/0010-parallel-speedup.html
---

## 1. Inside one core: the pipeline

With s one-cycle stages and n instructions: subscalar takes n × s cycles; an ideal pipeline s + (n − 1); a w-way superscalar issues w per cycle [[L04 pp.5–8]].

```steps
Step 1: 100 instructions, 5 stages, subscalar? | 100 × 5 = 500 cycles [[L04 p.6]].
Step 2: Ideal 5-stage pipeline? | 5 + 99 = 104 cycles, ≈4.8x faster [[L04 p.7]].
Step 3: 4-way superscalar, 12 instructions? | 3 issue cycles; the last group ends 4 cycles later: 7 cycles [[L04 p.8]].
Key: The pipeline's speedup approaches the number of stages; branches and dependencies break it [[L04 pp.9–11]].
```

## 2. SIMD lanes

```math
lanes = register bits / element bits        iterations = n / lanes
```

[[L05 p.15]]

```steps
Step 1: AVX2 with float32: lanes? | 256 / 32 = 8 [[L05 p.15]].
Step 2: n = 10⁶ multiplications: vector iterations? | 10⁶ / 8 = 125 000 [[L05 p.26]].
Step 3: Data in DRAM on the 2026 CPU: does SIMD pay off? | Peak needs ~61 TB/s but DRAM gives ~90 GB/s: memory-bound [[L05 p.52]].
Key: Lanes multiply compute, not bandwidth.
```

## 3. Many cores: Amdahl

```math
Speedup = 1 / ((1 − p) + p/s)        limit = 1 / (1 − p)
```

[[L06 p.8]]

```steps
Step 1: p = 0.95, s = 32? | 1 / (0.05 + 0.0297) ≈ 12.5x [[L06 p.8]].
Step 2: Limit with unlimited cores? | 1 / 0.05 = 20x [[L06 p.8]].
Step 3: The naive disk example on 32 cores? | 1.04x: the 4 ms of I/O is serial [[L06 p.18]].
Key: Increase p — change the algorithm or move fewer bytes [[L06 p.9]].
```

## 4. Pipeline stages

The slowest stage sets the throughput, so size each stage to the same throughput [[L06 p.37]].

```steps
Step 1: Per-thread rates 4 M, 1 M, 2 M items/s, one thread each? | 1 M items/s, the slowest stage.
Step 2: Threads for a balanced 4 M items/s? | 1, 4 and 2 threads [[L06 p.37]].
Key: Parallelism is useful in different amounts per stage.
```

## 5. GPU warps

```math
warps to hide latency = latency / cycles per warp instruction
```

[[L07 p.28]]

```steps
Step 1: Register latency 24 cycles, 4 cycles per instruction? | 6 warps [[L07 p.28]].
Step 2: Global memory ≈400 cycles? | 100 warps [[L07 p.28]].
Step 3: Only every 8th instruction accesses memory? | ≈12.5 warps [[L07 p.28]].
Key: On a V100, a compute-heavy kernel peaks above 16 warps per block [[L07 p.29]].
```

## 6. Exercises

```calc
Q: 200 instructions, 5 stages: cycles on an ideal pipeline?
S: 5 + 199 = **204** [[L04 p.7]].
N: 204 | 0

Q: 200 instructions, 5 stages: cycles subscalar?
S: 200 × 5 = **1 000** [[L04 p.6]].
N: 1000 | 0

Q: 8 instructions on an ideal 4-way, 5-stage superscalar CPU: cycles?
S: 2 issue cycles; last group finishes 4 later: **6** [[L04 p.8]].
N: 6 | 0

Q: int16 lanes in one AVX-512 register?
S: 512 / 16 = **32** [[L05 p.15]].
N: 32 | 0

Q: Vector iterations for n = 4 096 doubles with AVX-512?
S: 512 / 64 = 8 lanes ⇒ 4 096 / 8 = **512** [[L05 p.15]].
N: 512 | 0

Q: Amdahl: p = 0.75, s = 4. Speedup?
S: 1 / (0.25 + 0.1875) ≈ **2.29x** [[L06 p.8]].
N: 2.29 | 0.02

Q: Amdahl: p = 0.99, unlimited cores. Limit?
S: 1 / 0.01 = **100x** [[L06 p.8]].
N: 100 | 0

Q: A job of 200 s, 150 s parallelizable, on 10 cores. New time in s?
S: 50 + 150/10 = **65 s** [[L06 p.8]].
N: 65 | 0

Q: Pipeline stages at 6 M, 2 M and 3 M items/s per thread. Threads in stage 2 for 6 M items/s?
S: 6 / 2 = **3** [[L06 p.37]].
N: 3 | 0

Q: Warps to hide a 600-cycle latency at 4 cycles per warp instruction?
S: 600 / 4 = **150** [[L07 p.28]].
N: 150 | 0
```

## 7. Quick check

```mcq
Q: Which limit is shared by SIMD on CPUs and offloading to GPUs?
- Moving data: DRAM bandwidth or the PCIe link
- The number of branch predictors
- The file system
A: 1
Why: SIMD hits the memory wall; GPUs are limited by the interconnect when data is in CPU memory [[L05 p.52]] [[L07 p.41]].

Q: Why can't a programmer set the number of warps directly?
- Warps follow implicitly from the threads per block
- Warps are fixed at 1 per SM
- The OS assigns warps
A: 1
Why: The number of warps is influenced only through threads per block [[L07 p.28]].
```

Next: practice lesson 0011 · Lectures 04–07 notes · lessons 0004–0007.
