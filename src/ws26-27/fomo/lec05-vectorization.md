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

```figure
SISD vs SIMD addition [[pp.6–12]]
flowchart LR
  subgraph SISD["SISD: one item per register, one add each"]
    direction TB
    a1["a0 + b0"] --> a2["a1 + b1"] --> a3["a2 + b2"] --> a4["a3 + b3"]
  end
  subgraph SIMD["SIMD: wide registers, one add for all lanes"]
    direction TB
    v["[a0 a1 a2 a3] + [b0 b1 b2 b3] = [c0 c1 c2 c3]"]
  end
```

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
The demo multiplies two float arrays, scalar and with AVX intrinsics, 8 elements per iteration [[p.26]]:

<pre><code>void sisd(int n, float* a, float* b, float* c) {
    for (int i = 0; i &lt; n; i++) c[i] = a[i] * b[i];
}
void simd(int n, float* a, float* b, float* c) {
    for (int i = 0; i &lt; n; i += 8) {
        __m256 as = _mm256_load_ps(a + i);
        __m256 bs = _mm256_load_ps(b + i);
        __m256 cs = _mm256_mul_ps(as, bs);
        _mm256_store_ps(c + i, cs);
    }
}</code></pre>

[[p.26]]

The deck compares the generated assembly on Compiler Explorer (godbolt.org) [[p.26]].

## 4. Where SIMD helps databases

SIMD speeds up table scans, joins, sorting and aggregation [[p.27]].
Scanning columnar data and producing a bit vector is a good match; efficiency drops if data is not dense, and end-to-end time also depends on the other operations in the query [[p.28]].

## 5. Challenges

### 5.1 Dependencies

A step is vectorizable only if it consists of independent parts that can run in parallel without RAW or WAR hazards [[p.30]].
SAXPY (`X[i] = a*X[i] + Y[i]`) vectorizes if X and Y do not overlap, which is not always the case [[pp.31–32]].
Sparse SAXPY (`X[K[i]] = a*X[K[i]] + Y[M[i]]`) still vectorizes if indices never collide, but scatter-gather access is much slower because it is not sequential [[p.34]].
The explicit SAXPY broadcasts a into all 8 lanes, loads 8 floats of X and Y, multiplies and adds, and stores X back [[pp.35–36]].

```figure
Explicit SIMD SAXPY, 8 floats per iteration [[pp.35–36]]
flowchart LR
  B["broadcast a into all 8 lanes (_mm256_set1_ps)"] --> L["load 8 floats of X and Y (_mm256_loadu_ps)"] --> F["a·xs + ys (_mm256_fmadd_ps)"] --> S["store back into X (_mm256_storeu_ps)"]
```

### 5.2 Reductions

`sum = sum + X[i] * Y[i]` has a loop-carried dependency that prevents vectorization [[p.38]].
Fix: compute 4 independent partial sums in an inner loop, then reduce them — the reduction fits in one SIMD operation [[pp.39–40]].
If n is not divisible by 4, split the loop at `split_point = n - (n%4)`: the clean part vectorizes, the rest runs fewer than 4 times [[p.43]].

<pre><code>partial_sums[4] = {0, 0, 0, 0};
int split_point = n - (n % 4);
for (i = 0; i &lt; split_point; i += 4)          // vectorizes
    for (j = 0; j &lt; 4; j++)
        partial_sums[j] += X[i+j] * Y[i+j];
for (i = split_point; i &lt; n; i++)             // runs fewer than 4 times
    partial_sums[i % 4] += X[i] * Y[i];
for (j = 0; j &lt; 4; j++) sum += partial_sums[j];</code></pre>

[[p.43]]

The explicit SIMD dot product sets 8 products to 0, loads 8 floats of X and Y per step, accumulates with `_mm256_fmadd_ps`, then sums the 8 lanes [[p.44]].

```figure
Breaking the loop-carried dependency of the dot product [[pp.38–43]]
flowchart LR
  D["sum += X[i]*Y[i]: each step needs the previous sum"] --> P["4 independent partial sums: vectorizable inner loop"] --> R["reduce the 4 partial sums: one SIMD reduce"]
  P --> T["n % 4 leftover elements: scalar loop, fewer than 4 runs"] --> R
```

### 5.3 Branches

`if (X[i] < 50) X[i] = 2*X[i];` does not vectorize because of the branch [[p.46]].
Predication removes it: `X[i] = ((X[i] < 50) + 1) * X[i];` [[p.47]].
In explicit SIMD, a vector comparison produces a mask of 1s and 0s, and AND-ing the data with the mask keeps or zeroes each lane [[p.49]].

```figure
Removing a branch with a mask [[p.49]]
flowchart LR
  X["xs = load 8 ints"] --> C["mask = xs > condition (_mm256_cmpgt_epi32): 1s and 0s"] --> A["xs AND mask: value or 0 per lane"] --> S["partial_sums += xs"]
```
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

```figure
The memory wall: how much faster DRAM would need to be for peak SIMD [[p.52]]
xychart-beta
  x-axis ["2010 i7-960", "2026 Ryzen 9 9950X"]
  y-axis "DRAM too slow by (x)" 0 --> 700
  bar [38, 680]
```

GPUs improve on this memory bottleneck by using HBM, in a later lecture [[p.52]].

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

Q: How many 32-bit floats does one AVX2 256-bit register hold?
- 8
- 4
- 16
A: 1
Why: 256 bits / 32 bits = 8; the demo processes 8 elements per iteration [[pp.15, 26]].

Q: What does #pragma ivdep tell the compiler?
- To ignore loop dependencies for the vectors in the loop
- That two arrays never overlap
- To unroll the loop 4 times
A: 1
Why: ivdep tells the compiler to ignore loop dependencies; correctness is up to the developer [[p.23]].

Q: Which hazard types make a step non-vectorizable?
- RAW and WAR data hazards
- Cache misses
- Branch mispredictions only
A: 1
Why: A step is vectorizable only if its parts run in parallel without RAW or WAR hazards [[p.30]].

Q: n = 10 with 4 partial sums. How many iterations does the leftover scalar loop run?
- 2
- 4
- 0
A: 1
Why: split_point = 10 − 10 % 4 = 8, so the leftover loop runs for i = 8, 9 [[p.43]].

Q: Why does the memory wall limit SIMD?
- DRAM bandwidth is far below what peak SIMD throughput needs
- SIMD registers are too small
- Compilers cannot emit SIMD code
A: 1
Why: In 2026 peak needs ~61 TB/s but DRAM gives ~90 GB/s, ~680x too slow [[p.52]].
```

## 10. Further reading

Slides: Lecture 05 Vectorized Execution on CPUs, printed pp.1–53. Practice: lesson 0005 and practice lesson 0010. Reference: numbers to know, glossary, slide checklist.
