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

The previous lectures covered the storage-memory hierarchy, flash and NVMe internals, cache and memory internals, NUMA, and chiplets [[p.2]].
The deck uses a RISC-like CPU as its example [[p.3]].

| Stage | Does |
| --- | --- |
| Fetch | gets the instruction from the cache |
| Decode | determines the operation and the inputs it needs |
| Execute | performs the operation |
| Memory | reads inputs from memory if needed |
| Write | writes the results back into registers |

[[p.4]]

```figure
The five instruction stages of a RISC-like CPU [[p.4]]
flowchart LR
  F["fetch: instruction from the cache"] --> D["decode: operation and inputs"] --> E["execute: the operation"] --> M["memory: read inputs if needed"] --> W["write: results back to registers"]
```

## 3. Implicit parallelism inside one core

A subscalar CPU runs one instruction at a time through all stages [[pp.5–6]].
Pipelining overlaps the stages of different instructions; it is the fundamental way to parallelize implicitly [[p.7]].
A superscalar CPU issues multiple instructions per cycle, e.g. 4 on a 4-way CPU; Hyper-Threading relies on this [[p.8]].
Without pipelining, completing even two instructions takes several cycles, assuming no long-latency memory accesses [[p.5]].

```figure
Subscalar vs pipelined vs 4-way superscalar, cycle by cycle [[pp.6–8]]
flowchart TB
  subgraph SUB["subscalar: one instruction at a time"]
    direction LR
    s1["instr1: F D E M W"] --> s2["instr2: F D E M W"] --> s3["instr3 …"]
  end
  subgraph PIPE["pipelined: stages of different instructions overlap"]
    direction LR
    p1["cycle 1: F1"] --> p2["cycle 2: D1 F2"] --> p3["cycle 3: E1 D2 F3"] --> p4["cycle 4: M1 E2 D3 F4"]
  end
  subgraph SUP["4-way superscalar: 4 instructions issued per cycle"]
    direction LR
    q1["cycle 1: F1–4"] --> q2["cycle 2: D1–4 F5–8"] --> q3["cycle 3: E1–4 D5–8 F9–12"]
  end
```

Out-of-order execution runs instructions when their input data is available rather than strictly in program order [[p.9]].
In the example, `r6 ← r7 * r8` is independent of `r1 ← r2 / r3` and `r4 ← r1 + r5`, so it can run in parallel or before them [[p.9]].
Hyper-Threading relies on OoO execution to keep resources busy [[p.9]].

```figure
Out-of-order execution: (3) does not wait for (1) and (2) [[p.9]]
flowchart LR
  I1["(1) r1 ← r2 / r3"] --> I2["(2) r4 ← r1 + r5"]
  I3["(3) r6 ← r7 * r8: independent"]
```

## 4. Branches

In the program `(1) jmp HERE; (2) …; (3) …; HERE: (6) …`, a CPU without prediction has already fetched instructions 2 and 3 and must discard them [[pp.10–11]].
With prediction, the CPU guesses the jump and fetches instruction 6 next [[p.12]].

A branch prediction unit answers: will the branch at this address be taken, and if so, to which target [[p.13]]?
CPUs predict loops, jumps and IFs with different logic; the 1-bit last-time predictor is a toy example, modern CPUs use much execution history, and some AMD CPUs even had neural-network-based predictors [[p.13]].
Branch prediction is implemented in hardware and is complex [[p.13]].

```figure
Branch prediction unit [[pp.12–13]]
flowchart LR
  PC["branch at source address"] --> Q1{"taken?"}
  Q1 -->|yes| Q2["predict the target address, fetch from there"]
  Q1 -->|no| N["fetch the next instruction"]
  Q2 --> X{"guess right?"}
  X -->|no| FL["discard the fetched instructions"]
```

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
Implementations range from tiny embedded controllers to wide superscalar out-of-order cores [[p.18]].
It matters because accelerators, NICs and storage controllers increasingly ship RISC-V cores, even NVIDIA GPUs [[p.18]].

| NVIDIA and CPUs | Detail |
| --- | --- |
| RISC-V inside every GPU | 10–40 RISC-V microcontrollers per chip manage power, clocks and security; the GPU System Processor (GSP) runs much of what used to be the graphics driver; they replaced the proprietary "Falcon" MCUs from 2016 on |
| Grace (2023) | Arm-based server CPU: 72 Arm Neoverse V2 cores, up to 480 GB LPDDR5X per chip |
| Grace CPU Superchip | 2 chips, 144 cores, coherently linked via NVLink-C2C at 900 GB/s |
| Grace Hopper / Blackwell Superchip | CPU + GPU with cache-coherent unified memory |

[[p.19]]

Multi-socket CPUs and chiplets join dies through an interconnect [[p.20]].

```figure
Multi-socket or chiplet: two dies joined by an interconnect [[p.20]]
flowchart LR
  subgraph D1["die 1: mesh of cores"]
    a["core + L2 1 MB + L3 slice 1.375 MB"]
  end
  subgraph D2["die 2: mesh of cores"]
    b["core + L2 1 MB + L3 slice 1.375 MB"]
  end
  D1 <-->|interconnect| D2
```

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

Q: Which stage determines the operation and the inputs it needs?
- Decode
- Fetch
- Write
A: 1
Why: Decode specifies which operation the instruction performs and the inputs it needs [[p.4]].

Q: What does out-of-order execution use to decide what runs next?
- The availability of input data
- The program order only
- The branch predictor's history
A: 1
Why: OoO executes instructions based on the availability of input data rather than strictly in program order [[p.9]].

Q: What does the branch prediction unit predict?
- Whether a branch is taken and its target address
- The value a load returns
- Which core runs the next thread
A: 1
Why: The BPU predicts whether the branch at a source address is taken and, if yes, to which target [[p.13]].

Q: Which RISC-V extension adds multiplication and division?
- M
- A
- V
A: 1
Why: The base ISA has no mul/div; extension M adds them [[p.18]].

Q: How are the two chips of a Grace CPU Superchip linked?
- Coherently via NVLink-C2C at 900 GB/s
- Over PCIe Gen5 without coherence
- Through CXL Type 3
A: 1
Why: The Grace CPU Superchip links 2 chips coherently via NVLink-C2C at 900 GB/s [[p.19]].
```

## 10. Further reading

Slides: Lecture 04 Code Execution on a CPU, pp.1–22. Practice: lesson 0004 and practice lesson 0010. Reference: numbers to know, glossary, slide checklist.
