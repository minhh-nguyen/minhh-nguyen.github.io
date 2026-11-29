---
kind: page
section: Lectures
course: FOMO
lecture: 05
topic: Vectorized execution on CPUs
title: Lecture 05 — Vectorized Execution on CPUs
subtitle: SIMD registers and instructions, three ways to vectorize, dependencies, branches, and the memory wall.
win: You can say how many lanes a register has, decide whether a loop vectorizes, rewrite a reduction or a branch so it does, and tell when SIMD cannot pay off because of memory bandwidth. This is the base of lessons 0005 and 0010.
out: lectures/05-vectorization.html
---

## 1. Learning goals

| Goal | Where it is tested |
| --- | --- |
| Explain SIMD vs SISD and count lanes | lesson 0005, section 1 |
| Choose between auto-vectorization, hints and intrinsics | lesson 0005, section 2 |
| Find dependencies that block vectorization | lesson 0005, section 3 |
| Vectorize reductions and branches | lesson 0005, section 4 |
| Reason about the memory wall | lesson 0005, section 5 |

## 2. SIMD in a nutshell

Modern cores already pipeline, issue several instructions per cycle and execute out of order; instruction-set extensions add vectorized execution [[p.3]].
A scalar instruction processes one operation at a time; a vectorized instruction applies one operation to a vector of elements [[p.4]].
SIMD (single instruction, multiple data) instructions perform the same operation on multiple values simultaneously; SISD handles one item per instruction [[p.5]].
SISD loads each item into a register and adds; SIMD loads several items into wider registers and adds them all [[pp.6–12]].

x86 offers MMX, SSE and AVX; Arm offers NEON and SVE [[p.13]].
SSE (1999) uses 128-bit registers holding four 32-bit values [[p.14]].

| Year | Extension | Width | Single precision | Double precision |
| --- | --- | --- | --- | --- |
| 1997 | MMX | 64 bit | — | — |
| 1999 | SSE | 128 bit | x4 | — |
| 2001 | SSE2 | 128 bit | x4 | x2 |
| 2013 | AVX2 | 256 bit, 16 registers | ✓ | ✓ |
| 2017 | AVX-512 | 512 bit, 32 registers | x16 | x8 |

[[p.15]]

### 2.1 Instruction classes

| Class | Examples |
| --- | --- |
| Data movement | load into and store from SIMD registers |
| Arithmetic | ADD, SUB, MUL, DIV, SQRT, MAX, MIN |
| Bitwise | AND, OR, XOR, ANDN |
| Comparison / shuffle | ==, <, <=, >, >=, !=; rearrange data between registers |
| Miscellaneous | conversion between x86 and SIMD registers; cache control that bypasses the cache |

[[pp.16–17]]

## 3. Three ways to vectorize

| Choice | How | Trade-off |
| --- | --- | --- |
| Automatic | the compiler finds vectorizable loops | works for simple loops only, which are rare |
| Compiler hints | `restrict` (distinct arrays), `#pragma ivdep` (ignore dependencies) | correctness is up to the developer |
| Explicit | intrinsics such as `_mm256_mul_ps` | full control, potentially not portable |

[[pp.18–24]]

A loop written so that the addition is described as sequential is not eligible for auto-vectorization [[p.20]].
`restrict` is not standard C++ but works in most compilers [[p.22]].
The demo multiplies two float arrays with `_mm256_load_ps`, `_mm256_mul_ps` and `_mm256_store_ps`, 8 elements per iteration [[p.26]].

## 4. Where SIMD helps databases

SIMD speeds up table scans, joins, sorting and aggregation [[p.27]].
Scanning columnar data and producing a bit vector is a good match; efficiency drops if data is not dense, and end-to-end time also depends on the other operations in the query [[p.28]].

## 5. Challenges

### 5.1 Dependencies

A step is vectorizable only if it consists of independent parts that can run in parallel without RAW or WAR hazards [[p.30]].
SAXPY (`X[i] = a*X[i] + Y[i]`) vectorizes if X and Y do not overlap, which is not always the case [[pp.31–32]].
Sparse SAXPY (`X[K[i]] = a*X[K[i]] + Y[M[i]]`) still vectorizes if indices never collide, but scatter-gather access is much slower because it is not sequential [[p.34]].
The explicit SAXPY broadcasts a into all 8 lanes, loads 8 floats of X and Y, multiplies and adds, and stores X back [[pp.35–36]].

### 5.2 Reductions

`sum = sum + X[i] * Y[i]` has a loop-carried dependency that prevents vectorization [[p.38]].
Fix: compute 4 independent partial sums in an inner loop, then reduce them — the reduction fits in one SIMD operation [[pp.39–40]].
If n is not divisible by 4, split the loop at `split_point = n - (n%4)`: the clean part vectorizes, the rest runs fewer than 4 times [[p.43]].

### 5.3 Branches

`if (X[i] < 50) X[i] = 2*X[i];` does not vectorize because of the branch [[p.46]].
Predication removes it: `X[i] = ((X[i] < 50) + 1) * X[i];` [[p.47]].
In explicit SIMD, a vector comparison produces a mask of 1s and 0s, and AND-ing the data with the mask keeps or zeroes each lane [[p.49]].
Related intrinsics: `_mm256_blendv_epi8`, `_mm256_blend_epi32`, `_mm256_maskload_epi32`, `_mm256_maskstore_epi32` [[p.50]].

## 6. The memory wall

Peak SIMD utilization is only achievable if data is in cache; otherwise the computational intensity (FLOP/byte) must exceed what DRAM bandwidth allows [[p.52]].

| | 2010 (i7-960) | 2026 (Ryzen 9 9950X) |
| --- | --- | --- |
| Peak single-precision GFLOP/s | 102 | ~5 100 |
| DRAM bandwidth | 32 GB/s | ~90 GB/s |
| Bandwidth needed for peak | ~1.2 TB/s | ~61 TB/s |
| DRAM too slow by | ~38x | ~680x |

[[p.52]]

## 7. Summary

SIMD can boost performance but is hard to use; use intrinsics only if you know what you are doing and the code is highly non-trivial; otherwise write code the compiler can reason about and help it with pragmas [[p.53]].
The best choice for most: libraries for your domain; SIMD is of limited use if data does not fit in cache or computational intensity is very low [[p.53]].

## 8. Exercises

The deck has no exam slide; these questions come from the slides' own discussion points.

```exam
Explain | Why is `Z[i] = X[i] + Y[i]` over three pointers not auto-vectorized, and how does `restrict` change that [[pp.20–22]]?
Transfer | Vectorize the dot product for n = 1 003: give split_point and the work of each loop [[pp.39–43]].
Explain | How does a mask replace the branch in a conditional sum [[pp.47–49]]?
Argue | Is hand-vectorizing a scan over data in DRAM worth it on the 2026 CPU [[p.52]]?
```

## 9. Quick check

```mcq
Q: How many 32-bit floats fit in one AVX-512 register?
- 16
- 8
- 4
A: 1
Why: 512 / 32 = 16 [[p.15]].

Q: What does `#pragma ivdep` do?
- Tells the compiler to ignore loop dependencies
- Proves that there are no dependencies
- Declares the arrays distinct
A: 1
Why: The developer must make sure it is correct; `restrict` declares arrays distinct [[pp.22–23]].

Q: Which rewrite removes the branch in `if (X[i] < 50) X[i] = 2*X[i];`?
- X[i] = ((X[i] < 50) + 1) * X[i];
- X[i] = 2*X[i] < 50;
- if (X[i] >= 50) continue;
A: 1
Why: Predication multiplies by 1 or 2 from the 0/1 condition [[p.47]].
```

## 10. Further reading

Slides: Lecture 05 Vectorized Execution on CPUs, printed pp.1–53. Practice: lesson 0005 and practice lesson 0010. Reference: numbers to know, glossary, slide checklist.
