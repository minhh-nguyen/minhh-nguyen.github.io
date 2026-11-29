---
kind: lesson
course: FOMO
lecture: 04
topic: Code Execution on a CPU
deck: ExecInsideCPU
lesson: 0004
title: Execution inside the CPU, in 16 keywords
subtitle: Learn how a core overlaps, reorders and guesses instructions, and when your code works against it.
win: You can answer the exam questions on ExecInsideCPU p.21 — whether an n-way superscalar CPU always runs n instructions in parallel, and whether a last-time predictor can learn an alternating branch.
minutes: 35
cheat: l04-exec-inside-cpu.html
next: 0005-vectorization.html
next_title: Vectorization (SIMD)
---

## 1 · Instruction stages

```keywords
stages | instruction stages | fetch · decode · execute · mem · write | An instruction is fetched from the cache, decoded into an operation and its inputs, executed, reads memory if needed, and writes its result back to registers [[p.4]]. | Every later trick overlaps or reorders these five stages.
subscalar | subscalar CPU | no implicit parallelism | The CPU runs one instruction at a time, so each instruction takes all five stages before the next one starts [[pp.5–6]]. | Two instructions already need about ten cycles, even without slow memory accesses [[p.6]].
```

```mcq
Q: In the slides' 5-stage model, which stage reads inputs from memory when an instruction needs them?
- execute
- mem
- decode
A: 2
Why: Decode only names the operation and its inputs; execute does the operation; mem accesses memory for inputs if needed [[p.4]].

Q: Which stage writes the result back into registers?
- Execute
- Memory
- Write
A: 3
Why: Write is the last stage: results go back into registers; execute does the operation itself [[p.4]].

Q: Which stage specifies which operation an instruction performs and which inputs it needs?
- Decode
- Fetch
- Memory
A: 1
Why: Fetch gets the instruction from the cache; decode determines the operation and its inputs [[p.4]].
```

```mcq
Q: On a subscalar CPU, when does instruction 2 start its fetch?
- In cycle 2, one cycle after instruction 1
- After instruction 1 has finished all five stages
- In the same cycle as instruction 1
A: 2
Why: A subscalar CPU has no implicit parallelism: one instruction at a time [[pp.5–6]].
```

## 2 · Implicit parallelism inside one core

```keywords
pipe | pipelining | overlapping stages | Different instructions are in different stages at the same time: while one executes, the next decodes and a third is fetched [[p.7]]. | It is the fundamental way a core parallelises implicitly, without the programmer doing anything [[p.7]].
superscalar | superscalar CPU | n-way | The core issues several instructions in the same cycle, e.g. 4 per cycle on a 4-way superscalar CPU [[p.8]]. | n-way is a peak; it is reached only if n independent instructions are ready.
ooo | out-of-order execution | OoO | The core executes an instruction as soon as its input data is available, not strictly in program order [[p.9]]. | Independent work fills the gaps while an earlier instruction waits, for example on memory [[p.9]].
dep | data dependency | r4 ← r1 + r5 needs r1 | An instruction that reads a register written by an earlier one must wait for it; an independent instruction such as r6 ← r7 * r8 may run in parallel or even first [[p.9]]. | Dependencies, not the issue width, limit how many instructions really run together.
ht | Hyper-Threading | SMT | Modern CPUs build Hyper-Threading on superscalar and OoO execution to keep the core's resources busy [[pp.8–9]]. | Unlike multi-core and NUMA placement, it is handled internally by the CPU, not controlled from outside [[p.22]].
```

```mcq
Q: Program: (1) r1 ← r2 / r3, (2) r4 ← r1 + r5, (3) r6 ← r7 * r8. Which instruction may an OoO core run before (1)?
- Instruction (3)
- Instruction (2)
- Neither of them
A: 1
Why: (2) needs r1 from (1); (3) is independent of both, so it can run in parallel or before them [[p.9]].

Q: What lets a superscalar CPU finish more than one instruction per cycle?
- Issuing multiple instructions in the same cycle
- A longer clock period
- Running the stages one after another
A: 1
Why: A superscalar CPU issues multiple instructions in a cycle, e.g. 4 on a 4-way CPU [[p.8]].

Q: Which technique does Hyper-Threading rely on to keep resources busy?
- Branch-free code
- Out-of-order execution and superscalar issue
- NUMA pinning by the programmer
A: 2
Why: Hyper-Threading relies on superscalar issue at its core and on OoO execution to keep resources busy [[pp.8–9]].
```

```mcq
Q: What does pipelining overlap?
- The same stage of one instruction on many cores
- Different stages of different instructions
- Two threads sharing one cache line
A: 2
Why: Pipelining overlaps stages of different instructions in one core [[p.7]].
```

## 3 · Branches and prediction

```keywords
branch | branch penalty | wasted pipeline slots | A jump is only resolved in its execute stage; without prediction, the instructions fetched behind it are thrown away and the target is fetched late [[p.11]]. | In the slide's example, two fetch slots are wasted and the jump target starts in cycle 4 instead of cycle 2 [[p.11]].
bpu | branch prediction unit | BPU | Hardware that guesses whether the branch at an address is taken and, if so, the target address; CPUs use different logic for loops, jumps and IFs [[p.13]]. | A correct guess at decode lets the target be fetched in cycle 3, saving a slot [[p.12]]; a wrong guess wastes the work.
lasttime | last-time predictor | 1-bit BHT | A one-bit Branch History Table entry per branch predicts the branch's last outcome and is updated after each execution [[p.13]]. | It is a "toy example"; modern CPUs use lots of execution history, some AMD CPUs even neural-network predictors [[p.13]].
branchfree | branch-free code | trade compute for branches | Rewrite an if into arithmetic that always runs, e.g. m += mdelta instead of if (month changed) m++ [[p.14]]. | You do a bit more work every time, but nothing can be mispredicted [[p.14]].
```

```mcq
Q: Without branch prediction, why are instructions 2 and 3 discarded in the slides' jmp example?
- They depend on the result of the jump
- The jump is only resolved at execute
- The cache cannot hold three instructions
A: 2
Why: The jump is known only after its execute stage, so the instructions fetched after it were the wrong path [[p.11]].

Q: With branch prediction in the jmp example, which instruction is fetched right after the jump?
- Instruction 2
- Instruction 6, at the jump target
- Instruction 3
A: 2
Why: The CPU guesses that it will jump and fetches instruction 6 at the target instead of 2 and 3 [[p.12]].

Q: What do branch-free rewrites trade?
- More compute for no branches
- More branches for less memory
- Fewer instructions for more mispredictions
A: 1
Why: The slides' month example computes a delta unconditionally: more compute, no branches [[p.14]].
```

```mcq
Q: What does a last-time predictor predict for a branch?
- The outcome it had last time
- The outcome most common so far
- Always "taken" for loops
A: 1
Why: One bit per branch, set to the latest outcome [[p.13]].
```

## 4 · Internal accelerators

```keywords
accel | internal accelerators | FPU · SIMD · AES-NI · NPU | CPUs contain specialised units for heavy workloads: floating-point units, vector (SIMD) instructions, crypto instructions such as Intel AES-NI, and NPUs for tensor operations [[p.15]]. | They are not always one per core: several FPUs can be shared across cores [[p.15]].
```

```mcq
Q: Which internal accelerator performs the same operation on a vector of data items?
- Neural Processing Unit
- AES-NI extension
- Vectorized instructions (SIMD)
A: 3
Why: SIMD instructions are data-parallel operations on vectors; NPUs target tensors and AES-NI crypto [[p.15]].

Q: Which internal accelerator specializes in tensor-style operations?
- The NPU, e.g. AMD AI engines
- The FPU
- AES-NI
A: 1
Why: NPUs specialize in tensor-style operations; AMD AI engines are in consumer CPUs [[p.15]].

Q: Why do CPUs contain internal accelerators at all?
- Computationally intensive workloads need specialized compute elements
- To reduce the number of cores
- To replace the caches
A: 1
Why: Computationally intensive workloads lead to specialized compute elements in CPUs [[p.15]].
```

```mcq
Q: True for floating-point units in modern CPUs, according to the slides?
- Several units can be shared across cores
- Each core always has exactly one FPU
- FPUs were removed in favour of NPUs
A: 1
Why: "Several units shared across cores (not always 1:1!)" [[p.15]].
```

## 5 · Instruction sets

```keywords
cisc | CISC vs RISC | x86 vs Arm | CISC instructions are complex (micro-code), take variable time and save memory; RISC instructions take predictable time and need more memory, which is no longer an issue [[p.16]]. | Real chips are "not so different": a 72-core Arm Grace and a 24-core x86 Xeon both sit at 250 W [[p.17]].
riscv | RISC-V | RV32I / RV64I + M A F D C V | An open, royalty-free RISC ISA with a minimal integer base (no mul/div) and optional extensions; profiles like RVA23 fix standard combinations [[p.18]]. | Accelerators, NICs, storage controllers and even NVIDIA GPUs ship RISC-V cores [[pp.18–19]].
isa | ISA vs micro-architecture | what vs how | The ISA is the instruction set; the micro-architecture is how a chip implements it, from tiny controllers to wide superscalar OoO cores [[p.18]]. | A simple ISA does not mean a simple CPU: pipelining and speculation apply to RISC too [[pp.16, 18]].
grace | Arm server CPUs | NVIDIA Grace | Grace has 72 Arm Neoverse V2 cores and up to 480 GB LPDDR5X; a Superchip couples two chips (144 cores) via NVLink-C2C at 900 GB/s [[p.19]]. | Arm is now a real server option, so software can no longer assume x86 [[pp.19, 21]].
```

```mcq
Q: Which ISA can anyone implement or extend without a licence?
- RISC-V
- x86
- Arm
A: 1
Why: RISC-V is open and royalty-free; x86 is Intel/AMD only and Arm is licensed [[p.18]].

Q: Which RISC-V extension adds atomic instructions?
- M
- A
- C
A: 2
Why: M = mul/div, A = atomics, F/D = floating point, C = 16-bit compressed, V = vector [[p.18]].

Q: How many cores does the Grace CPU Superchip have, and how are its two chips linked?
- 72 cores, over PCIe
- 144 cores, coherently over NVLink-C2C at 900 GB/s
- 144 cores, over UCIe
A: 2
Why: The Superchip has 2 chips with 144 cores, coherently linked via NVLink-C2C at 900 GB/s [[p.19]].
```

```mcq
Q: Why can a CISC instruction take a variable number of cycles?
- It is complex and runs as micro-code
- It always needs a memory access
- It cannot be pipelined at all
A: 1
Why: CISC instructions are internally complex (micro-code) and also vary because of speculation under the hood [[p.16]].
```

## 6 · Use the keywords: the exam question

*For `for x in 0..N: if (x%2==0) do A else do B`, can a last-time predictor learn the pattern? Which predictor would work, and how?* [[p.21]] Try it on paper first, then open each step.

```steps
Step 1: Write the branch outcomes | The if alternates: taken, not taken, taken, not taken, … (T, N, T, N).
Step 2: Apply the last-time rule | It predicts the previous outcome. After T it predicts T but sees N; after N it predicts N but sees T. Every prediction is wrong: 0% accuracy [[p.13]].
Step 3: What would work | A predictor that uses history: remember the last outcome(s) of this branch and learn which outcome follows each history. After "T" comes "N" and after "N" comes "T", so it reaches ~100% after a short warm-up. Modern CPUs use exactly this kind of execution history [[p.13]].
Step 4: Alternative in software | Remove the branch: compute both paths as arithmetic and select with x%2, trading compute for no misprediction [[p.14]].
Key: State the outcome sequence → simulate the predictor for 3–4 iterations → give the accuracy → name a history-based predictor and say what it stores.
```

## 7 · Keyword recall drill

```recall
```

## 8 · True / False

```tf
T | In a subscalar CPU, one instruction finishes all its stages before the next one starts. | True. No implicit parallelism: one instruction at a time [[pp.5–6]].
F | Out-of-order execution means the CPU follows the program order strictly but faster. | False. It runs instructions when their inputs are ready, not in strict program order [[p.9]].
T | In the slide's example, r6 ← r7 * r8 may execute before r1 ← r2 / r3. | True. It is independent of the first two instructions [[p.9]].
F | Hyper-Threading is placed and controlled by the programmer, like NUMA pinning. | False. Multi-core and NUMA can be controlled from outside; Hyper-Threading is handled inside the CPU [[p.22]].
T | A branch prediction unit predicts both whether a branch is taken and its target address. | True [[p.13]].
T | Modern CPUs base branch predictions on a lot of execution history. | True. The 1-bit last-time predictor is only a toy example [[p.13]].
F | Branch-free code always does less work than the branching version. | False. It trades more compute for having no branches [[p.14]].
F | The RISC-V base ISA RV32I includes multiply and divide instructions. | False. Mul/div come with the M extension; the base is integer-only [[p.18]].
F | Because RISC-V is a simple ISA, RISC-V CPUs cannot use pipelining or speculation. | False. A simple ISA does not mean a simple CPU [[p.18]].
F | Every CPU core has its own private floating-point unit. | False. FPUs can be shared across cores, not always 1:1 [[p.15]].
T | Pipelining overlaps stages of different instructions. | True. It is the fundamental way to parallelize implicitly [[p.7]].
F | A CPU's branch predictor uses the same logic for loops, jumps and IFs. | False. CPUs predict different branch types with different logic [[p.13]].
T | Some AMD processors had neural-network-based branch predictors. | True [[p.13]].
F | RISC instructions in modern CPUs never use speculation. | False. Modern RISC CPUs also speculate [[p.16]].
T | CISC saves memory and is easier to compile to. | True [[p.16]].
F | RISC-V is a licensed ISA, like Arm. | False. It is an open, royalty-free standard that anyone may implement or extend [[p.18]].
T | NVIDIA GPUs contain 10–40 RISC-V microcontrollers per chip. | True. They manage power, clocks and security [[p.19]].
F | Programmers control Hyper-Threading from outside, like multi-core and NUMA execution. | False. Hyper-Threading is handled internally by the CPU [[p.22]].
```

## 9 · What is …?

```whatis
the job of each of the five instruction stages | Fetch the instruction from the cache, decode the operation and its inputs, execute it, access memory for inputs if needed, write results back to registers [[p.4]].
an n-way superscalar CPU | A core that issues up to n instructions in the same cycle, e.g. 4 on a 4-way CPU [[p.8]].
the difference between pipelining and superscalar execution | Pipelining overlaps different stages of successive instructions; superscalar issues several instructions in the same cycle [[pp.7–8]].
a 1-bit Branch History Table | One bit per branch holding its last outcome, updated after each execution; it implements the last-time predictor [[p.13]].
AES-NI | An Intel instruction-set extension that implements common cryptographic operations (partly) in hardware [[p.15]].
micro-code in a CISC CPU | The internal implementation of complex instructions as sequences of simpler steps, which makes their run time variable [[p.16]].
the role of RISC-V extensions and profiles | Extensions add features to the integer base (M mul/div, A atomics, F/D floats, C compressed, V vector); profiles such as RVA23 fix standard combinations for binary compatibility [[p.18]].
the GPU System Processor (GSP) | A RISC-V core inside NVIDIA GPUs that runs a large part of what used to be the graphics driver; 10–40 RISC-V microcontrollers manage power, clocks and security [[p.19]].
out-of-order execution | Executing instructions based on the availability of their input data rather than strictly in program order [[p.9]].
the two questions a Branch Prediction Unit answers | Will the branch at this address be taken, and if so, to which target address [[p.13]]?
an FPU | A floating-point unit; several can be shared across cores, not always 1:1 [[p.15]].
SIMD vector instructions | Data-parallel operations on vectors of data items [[p.15]].
RV32I / RV64I | The RISC-V base ISA: integer operations only, not even mul/div [[p.18]].
a RISC-V profile such as RVA23 | A standard combination of extensions for binary compatibility [[p.18]].
NVIDIA Grace | NVIDIA's Arm-based server CPU (2023) with 72 Neoverse V2 cores and up to 480 GB LPDDR5X per chip [[p.19]].
the summary condition for efficient execution on CPUs | The CPU must speculate correctly about behavior, through prefetching and branch prediction [[p.22]].
```

## 10 · Calculations

```calc
Q: A program has 100 instructions; every instruction needs 5 stages of 1 cycle. How many cycles does it take on a subscalar CPU, and on an ideal 5-stage pipeline? What is the speedup?
S: Subscalar: each instruction takes all 5 stages alone: 100 × 5 = **500 cycles** [[pp.5–6]]. Pipeline: the first instruction needs 5 cycles, then one finishes per cycle: 5 + (100 − 1) = **104 cycles** [[p.7]]. Speedup = 500 / 104 ≈ **4.8×**, close to the stage count.

Q: The slide shows 12 instructions on a 4-way superscalar CPU with 5 stages. Ideally, how many cycles until all 12 finish? Compare with a 1-wide pipeline.
S: 4 instructions enter per cycle, so the 12 enter in 12 / 4 = 3 cycles. The last group finishes 5 − 1 cycles later: 5 + (3 − 1) = **7 cycles** [[p.8]]. A 1-wide pipeline needs 5 + (12 − 1) = **16 cycles**, so ≈ **2.3×** faster, not 4×, because of the fill time.

Q: Using the slides' jmp example, a jump without prediction wastes 2 fetch slots and a correctly predicted jump at decode wastes 1. A pipelined program runs 1 000 instructions, of which 100 are taken jumps. Estimate the cycles in both cases.
S: Base pipeline: 5 + 999 = 1 004 cycles. Without prediction: + 100 × 2 = **1 204 cycles** [[p.11]]. With correct prediction at decode: + 100 × 1 = **1 104 cycles** [[p.12]]. Prediction removes about 100 cycles, ~8%.

Q: A loop runs 10 iterations and is executed many times. Its loop branch is taken 9 times, then not taken once at the exit. What accuracy does a last-time predictor reach on it?
S: Per run it mispredicts the exit (predicts taken, sees not taken) and the first iteration of the next run (predicts not taken, sees taken): 2 misses out of 10. Accuracy = 8 / 10 = **80%** [[p.13]].

Q: Grace C1 has 72 cores and up to 512 GB/s of memory bandwidth; the Xeon Gold 6542Y has 24 cores. Both are rated 250 W. Compute the memory bandwidth per Grace core and the cores per watt of each. Each Grace core has 4 × 128-bit SVE2 units: how many 32-bit float lanes is that per core?
S: Bandwidth per core: 512 / 72 ≈ **7.1 GB/s**. Cores per watt: 72 / 250 ≈ **0.29** vs 24 / 250 ≈ **0.10**, about 3× [[p.17]]. Lanes: 4 × 128 / 32 = **16 float lanes** per core [[p.17]].

Q: 20 instructions run on an ideal 5-stage pipeline. How many cycles?
S: The first takes 5 cycles, then one finishes per cycle: 5 + 19 = **24 cycles** (subscalar: 100) [[p.7]].
N: 24 | 0

Q: 20 instructions run on a subscalar CPU with 5 one-cycle stages. How many cycles?
S: 20 x 5 = **100 cycles**, one instruction at a time [[pp.5–6]].
N: 100 | 0

Q: 16 instructions on an ideal 4-way superscalar, 5-stage CPU. How many cycles until all finish?
S: 16 / 4 = 4 issue cycles; the last group finishes 4 cycles after it enters: 4 + 4 = **8 cycles** [[p.8]].
N: 8 | 0

Q: In `for x in 0..N: if x%2==0 then A else B`, the IF branch alternates taken, not taken. What accuracy does a last-time predictor reach?
S: It always predicts the previous outcome, which is always wrong: **0%** [[pp.13, 21]].
N: 0 | 0

Q: A Grace Superchip has 144 cores and two chips with up to 480 GB of LPDDR5X each. How much memory per core?
S: 2 x 480 / 144 ≈ **6.7 GB** per core [[p.19]].
N: 6.7 | 0.1
```

## 11 · Exam-style questions (written)

```exam
Explain | An n-way superscalar CPU can always execute n instructions in parallel. Is this statement true? Explain why [[p.21]].
Compare | CISC vs RISC: compare instruction timing, memory use and where each is used today, and argue why the slides call them "not so different" [[pp.16–17]].
Argue | Arm CPUs are spreading in server workloads. Explain what limitations, if any, applications need to overcome when running on Arm instead of x86 [[p.21]].
Transfer | A filter loop does `if (x[i] < t) count++` over random data. Explain why it runs slowly on a modern core and sketch a branch-free rewrite; what does the rewrite cost? [[pp.13–14]]
Explain | Explain why the CPU discards instructions 2 and 3 in the jmp example without branch prediction, and what prediction saves [[pp.11–12]].
Design | Sketch a branch predictor that learns the alternating `x%2==0` pattern, and explain how it works [[p.21]].
Compare | Compare an ISA and a micro-architecture, using RISC-V cores from tiny controllers to wide OoO cores [[p.18]].
Argue | "Efficient software should take advantage of all CPU features — at least, don't work against them." Argue with two examples [[p.22]].
```

## Read next

Primary source: the deck itself (`../lectures/Lecture_04_ExecInsideCPU.pdf`, pp.4–14 are the core). For depth on predictors, the predictor figure comes from Onur Mutlu's computer-architecture lectures (credited on p.13). Review with the cheat sheet.
