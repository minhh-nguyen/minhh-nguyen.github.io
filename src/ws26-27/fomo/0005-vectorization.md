---
kind: lesson
course: FOMO
lecture: 05
topic: Vectorized Execution on CPUs
deck: Vectorization
lesson: 0005
title: SIMD vectorization, in 16 keywords
subtitle: Learn when one instruction can work on many values, how to get the compiler to do it, and why memory often stops it.
win: You can explain why a dot-product loop does not vectorize, restructure it with partial sums and a remainder loop, and judge with the memory-wall numbers on Vectorization p.52 whether SIMD will pay off.
minutes: 40
cheat: l05-vectorization.html
next: 0006-concurrency-parallelism.html
next_title: Concurrency and parallelism
---

Page numbers are the numbers printed on the slides (from slide 26 on, they are one higher than the PDF page).

## 1 · Scalar vs SIMD

```keywords
simd | SIMD | single instruction, multiple data | A vectorized instruction applies one operation to a vector of data items at once; a scalar (SISD) instruction handles one item [[pp.4–5]]. | It is a CPU instruction-set extension on top of pipelining, superscalar and OoO execution [[p.3]].
sse | SSE | 128-bit registers | Intel's Streaming SIMD Extensions (1999) use 128-bit registers that hold four 32-bit values, and one operation works on all four [[p.14]]. | Register width ÷ element width = number of lanes.
avx | AVX2 / AVX-512 | 16 × 256-bit / 32 × 512-bit | AVX2 has 16 vector registers of 256 bits; AVX-512 has 32 of 512 bits [[p.15]]. | Wider registers mean more lanes per instruction: 8 or 16 floats.
arm | NEON / SVE | Arm SIMD | Arm's SIMD extensions are NEON and the Scalable Vector Extension; x86 has MMX, SSE and AVX [[p.13]]. | Intrinsics written for one family do not run on the other.
```

```mcq
Q: How many 32-bit floats fit in one AVX2 register?
- 4
- 8
- 16
A: 2
Why: AVX2 registers are 256 bits; 256 / 32 = 8. Four is SSE (128 bits), sixteen is AVX-512 [[pp.14–15]].

Q: How many vector registers does AVX2 have, and how wide are they?
- 16 registers of 256 bits
- 32 registers of 512 bits
- 8 registers of 128 bits
A: 1
Why: AVX2 has 16 256-bit registers; AVX-512 has 32 512-bit registers [[p.15]].

Q: Which SIMD extensions do Arm CPUs offer?
- MMX and SSE
- NEON and SVE
- AVX and AVX-512
A: 2
Why: x86 has MMX, SSE and AVX; Arm has NEON and the Scalable Vector Extension (SVE) [[p.13]].
```

```mcq
Q: Which instruction class can move data from a SIMD register straight to memory, bypassing the CPU cache?
- Cache control instructions
- Shuffle instructions
- Bitwise instructions
A: 1
Why: Cache control moves data directly from SIMD registers to memory, bypassing the cache [[p.17]].
```

## 2 · Getting SIMD into your code

```keywords
auto | auto-vectorization | choice 1 | The compiler finds loops whose body it can rewrite as vector operations, such as c[i] = a[i] + b[i] [[pp.18–19]]. | It works only for "simple loops", which are rare in most applications [[p.19]].
alias | pointer aliasing | X, Y, Z may overlap | If pointers might point to the same address, the compiler must assume the additions happen one after the other and will not vectorize [[p.20]]. | It is the most common reason a simple-looking loop stays scalar.
restrict | restrict | compiler hint | The restrict keyword tells the compiler that the arrays are distinct memory locations [[p.22]]. | Not in the C++ standard, but supported by most compilers [[p.22]].
ivdep | pragma ivdep | compiler hint | Tells the compiler to ignore loop dependencies for the vectors in the loop [[p.23]]. | The compiler no longer checks: correctness is up to you [[p.23]].
intrin | intrinsics | explicit vectorization | Functions such as _mm256_load_ps and _mm256_mul_ps let you load SIMD registers and run vector instructions yourself [[pp.24, 26]]. | Full control, but potentially not portable [[p.24]].
```

```mcq
Q: Why is `void add(int *X, int *Y, int *Z)` with `Z[i] = X[i] + Y[i]` not auto-vectorized?
- The loop has too few iterations
- The pointers might point to the same address
- Integer additions have no SIMD version
A: 2
Why: Possible aliasing forces the compiler to treat the additions as sequential [[p.20]].

Q: What does the `restrict` keyword tell the compiler?
- That the arrays are distinct locations in memory
- To ignore all loop dependencies
- To use AVX-512 registers
A: 1
Why: restrict says the arrays do not overlap; ivdep is the pragma that ignores dependencies [[pp.22–23]].

Q: According to the slides, which loops does automatic vectorization handle?
- Almost all loops in real applications
- Only simple loops, which are rare in most applications
- Only loops with branches
A: 2
Why: The compiler works for simple loops only, which are rare in most applications [[p.19]].
```

```mcq
Q: You add `#pragma ivdep` to a loop that really has a dependency. What happens?
- The compiler vectorizes it anyway and results may be wrong
- The compiler detects the dependency and refuses
- The CPU serialises the vector lanes at run time
A: 1
Why: ivdep tells the compiler to ignore dependencies; making sure that is correct is up to the developer [[p.23]].
```

## 3 · Dependencies decide

```keywords
dep | data dependency | RAW · WAR | A step is vectorizable only if it consists of independent steps that can run in parallel without data hazards such as read-after-write and write-after-read [[p.30]]. | "The keyword is dependency" [[p.30]].
lcd | loop-carried dependency | sum = sum + X[i]·Y[i] | Each iteration needs the sum from the previous one, so the dot product cannot be vectorized directly; fix it with independent partial sums, then reduce them to one value [[pp.38–40]]. | The reduction itself fits in a single SIMD operation [[p.40]].
tail | remainder loop | n not divisible by width | Run the vector loop up to split_point = n − (n % 4) and finish the rest with a scalar loop that runs fewer than 4 times [[pp.41–43]]. | Without it, the vector loop would read past the end of the arrays.
```

```mcq
Q: What blocks direct vectorization of `sum = sum + X[i] * Y[i]`?
- A loop-carried dependency on sum
- Pointer aliasing between X and Y
- The multiplication of two floats
A: 1
Why: Every iteration reads the sum written by the previous one [[p.38]].

Q: Which two hazards must a vectorizable step avoid?
- RAW and WAR
- Cache misses and TLB misses
- Branch misses and page faults
A: 1
Why: A step is vectorizable only if its parts run in parallel without data hazards such as RAW and WAR [[p.30]].

Q: After the vector loop, how are the 4 partial sums turned into one value?
- They are reduced, which also fits in a single SIMD operation
- They are discarded
- Each is written to memory and re-read scalar
A: 1
Why: Step 2 reduces the partial sums to one value; this fits in a single SIMD reduce [[p.40]].
```

```mcq
Q: With 4 partial sums and n = 1 003, how many iterations does the scalar remainder loop run?
- 1
- 4
- 3
A: 3
Why: split_point = 1 003 − (1 003 % 4) = 1 000, so the remainder loop runs i = 1 000, 1 001, 1 002 [[p.43]].
```

## 4 · Hard cases: indirect access and branches

```keywords
sparse | sparse SAXPY | X[K[i]] = a·X[K[i]] + Y[M[i]] | The indices come from arrays K and M, so two iterations might write the same element of X [[pp.33–34]]. | It is still vectorizable if you can guarantee the compiler that there are no collisions [[p.34]].
pred | predication | masks · blend | Replace a branch inside the loop by computing a 0/1 condition and using it arithmetically, e.g. X[i] = ((X[i] < 50) + 1) * X[i] [[p.47]]. | With SIMD, a vector compare produces a mask, and AND, blend or masked load/store apply it per lane [[pp.49–50]].
```

```mcq
Q: The loop `if (X[i] < 50) X[i] = 2*X[i];` does not vectorize. Why?
- The branch prevents vectorization
- rand() values are not aligned
- Doubling needs a shuffle instruction
A: 1
Why: The branching instruction prevents vectorization; the fix is predication [[p.46]].

Q: Why are scatter-gather operations in sparse SAXPY slow?
- Their memory access is not sequential
- They need AVX-512
- They always cause RAW hazards
A: 1
Why: Fetching X and Y indirectly through K and M is scatter-gather, which is much slower because access is not sequential [[p.34]].

Q: After a vector comparison yields a mask, how does the explicit branching code zero the other lanes?
- It logically ANDs xs with the mask
- It jumps over those lanes
- It reloads them from memory
A: 1
Why: AND-ing xs with the mask gives either 0 or the actual value in each element [[p.49]].
```

```mcq
Q: In explicit SIMD, what does a vector comparison such as xs > condition produce?
- A single true/false flag for the whole vector
- A vector of 1s and 0s, one per lane
- The index of the first matching element
A: 2
Why: The comparison produces a mask; AND-ing xs with it keeps the value or gives 0 in each lane [[p.49]].
```

## 5 · Where SIMD pays off

```keywords
colscan | columnar scan | filter → bit vector | Scanning and filtering a column with a simple comparison is a good match for SIMD: scan the column, produce a bit vector [[p.28]]. | Dense input gave 8.4×, sparse input only 2.7×, and the whole TPC-H Q6 query 1.4×, because other operations also take time [[p.28]].
wall | memory wall | FLOP/byte | Peak SIMD throughput is only reached if the data is in cache; otherwise the computational intensity (FLOP per byte) must exceed what DRAM bandwidth can deliver [[p.52]]. | In 2026, DRAM is ~680× too slow to feed a Ryzen 9 9950X at peak (2010: ~38×) [[p.52]].
```

```mcq
Q: A SIMD filter is 8.4× faster on dense input, but the full TPC-H Q6 query only 1.4×. Why?
- The filter is only part of the query's time
- SIMD is disabled for TPC-H queries
- Q6 uses sparse input everywhere
A: 1
Why: End-to-end results also depend on the other operations in the query [[p.28]].

Q: Which data layout matches SIMD scans and filters well?
- Columnar data, producing a bit vector
- Linked lists of rows
- Hash tables with chaining
A: 1
Why: Scanning and filtering columnar data is a good match for SIMD: scan the column, produce a bit vector [[p.28]].

Q: By how much is DRAM too slow for the peak SIMD rate of the 2026 Ryzen 9 9950X?
- ~38x
- ~680x
- ~2x
A: 2
Why: Peak needs ~61 TB/s but DRAM gives ~90 GB/s: ~680x; the 2010 i7-960 was ~38x [[p.52]].
```

```mcq
Q: When is SIMD on a CPU of limited use, according to the summary?
- When the code uses floating point
- When data doesn't fit in cache or intensity is low
- When the loop has more than 1 000 iterations
A: 2
Why: "Usefulness of SIMD limited on CPUs if data doesn't fit in cache or computational intensity is very low" [[p.53]].
```

## 6 · Use the keywords: the exam question

_Vectorize `for (i=0; i<n; i++) sum = sum + X[i] * Y[i];` for AVX2 (8 floats per register) with n = 1 003. Why doesn't it vectorize as written, and how do you restructure it?_ [[pp.37–43]] Try it on paper first, then open each step.

```steps
Step 1: Find the blocker | sum is read and written every iteration: a loop-carried dependency [[p.38]].
Step 2: Break the dependency | Keep 8 independent partial sums, one per lane; the inner loop over j = 0..7 has no dependency and maps to one vector multiply and add per step [[p.39]].
Step 3: Handle the remainder | split_point = 1 003 − (1 003 % 8) = 1 000. The vector loop runs 1 000 / 8 = 125 times; a scalar loop handles i = 1 000…1 002 (3 elements) [[p.43]].
Step 4: Reduce | Add the 8 partial sums into one value; this fits in a single SIMD reduce operation [[p.40]].
Step 5: Check if it pays | A dot product does 2 FLOPs per 8 bytes read: if X and Y come from DRAM, the memory wall, not the SIMD width, sets the speed [[pp.52–53]].
Key: Name the dependency → partial sums → split point and remainder → reduction → memory-bound or compute-bound?
```

## 7 · Keyword recall drill

```recall

```

## 8 · True / False

```tf
T | SSE registers are 128 bits wide and hold four 32-bit values. | True [[p.14]].
F | AVX-512 provides 16 vector registers of 512 bits. | False. AVX-512 has 32 registers of 512 bits; AVX2 has 16 of 256 bits [[p.15]].
F | Auto-vectorization handles most loops in real applications. | False. It works for simple loops only, which are rare [[p.19]].
F | The restrict keyword is part of the C++ standard. | False. It is not standard C++ but works in most compilers [[p.22]].
F | With pragma ivdep, the compiler proves the loop has no dependencies before vectorizing. | False. It ignores them; correctness is up to the developer [[p.23]].
F | Code written with intrinsics is portable across all CPU families. | False. Intrinsics are potentially not portable [[p.24]].
T | A loop-carried dependency on an accumulator prevents direct vectorization. | True [[p.38]].
T | Sparse SAXPY can still be vectorized if the indices are guaranteed not to collide. | True [[p.34]].
T | Predication turns a branch into arithmetic on a 0/1 condition. | True [[p.47]].
T | Peak SIMD utilization is only achievable when the data is in cache. | True [[p.52]].
T | A vectorized instruction applies one operation to multiple data items at a time. | True [[p.4]].
F | Intel introduced SSE in 2010. | False. SSE was first introduced in 1999 [[p.14]].
T | SIMD instruction sets include comparison and shuffle instructions. | True. They compare items and move data between SIMD registers [[p.17]].
F | Auto-vectorization can always vectorize a loop whose additions are written as sequential. | False. The slides' loop is not eligible because the addition is described as sequential [[p.20]].
T | Plain SAXPY vectorizes only if the memory regions of X and Y do not overlap. | True. This is not always the case [[p.32]].
F | In the dot product with split_point, the scalar remainder loop can run 4 or more times. | False. It runs fewer than 4 times [[p.43]].
T | _mm256_blend_epi32 takes an 8-bit integer mask instead of a vector. | True [[p.50]].
F | In 2010, the i7-960 needed about 61 TB/s to reach its peak. | False. It needed ~1.2 TB/s; 61 TB/s is for the 2026 Ryzen 9 9950X [[p.52]].
```

## 9 · What is …?

```whatis
the difference between SIMD and SISD | SISD processes one data item per instruction; SIMD performs the same operation on multiple values with one instruction [[p.5]].
the three ways to use SIMD extensions | Automatic vectorization by the compiler, compiler hints (restrict, pragmas), and explicit vectorization with intrinsics [[p.18]].
a read-after-write (RAW) hazard | A later step reads a value that an earlier step writes, so the two cannot run in parallel [[p.30]].
broadcasting in the explicit SAXPY | Setting all 8 floats of a vector register to the scalar a, so it can be multiplied with 8 elements of X at once [[p.36]].
_mm256_blendv_epi8 | An intrinsic that combines the values of two vectors, choosing per element according to a mask vector [[p.50]].
masked load and store | _mm256_maskload_epi32 / _mm256_maskstore_epi32 load or store a SIMD block and apply a mask in the same step [[p.50]].
the SIMD instruction classes | Data movement (load/store), arithmetic (ADD, MUL, SQRT, MIN, MAX…), bitwise, comparison and shuffle, conversion, and cache control [[pp.16–17]].
the slides' recommended choice for most developers | Use libraries for your domain; use intrinsics only for non-trivial code when you know what you're doing; otherwise write compiler-friendly code with pragmas [[p.53]].
SIMD | Single instruction, multiple data: instructions that perform the same operation on multiple values simultaneously [[p.5]].
data movement instructions in SIMD | Moving data in and out of vector registers, e.g. LOAD [[p.16]].
conversion instructions in SIMD | Instructions that transform data between x86 and SIMD registers [[p.17]].
#pragma ivdep | A hint that tells the compiler to ignore loop dependencies; the developer must make sure this is correct [[p.23]].
explicit vectorization | Using CPU intrinsics to load data into SIMD registers and run vectorized instructions by hand [[p.24]].
the database operations SIMD speeds up | Table scans, joins, sorting and aggregation [[p.27]].
SAXPY | Single-precision a·X plus Y: Z = a·X + Y with vectors X, Y and a scalar a [[p.31]].
split_point in the dot product | n − (n % 4): the end of the clean part that vectorizes; the rest is a short scalar loop [[p.43]].
```

## 10 · Calculations

```calc
Q: How many lanes does one register give for 32-bit floats in SSE, AVX2 and AVX-512? How many 16-bit integers fit in one AVX-512 register?
S: Lanes = register bits ÷ element bits. SSE: 128 / 32 = **4**; AVX2: 256 / 32 = **8**; AVX-512: 512 / 32 = **16** [[pp.14–15]]. 16-bit integers in AVX-512: 512 / 16 = **32**.

Q: The demo multiplies two float arrays of n = 1 000 000 elements (c[i] = a[i] * b[i]). How many multiply instructions does the scalar loop execute, and how many does the AVX2 loop with i += 8 execute?
S: Scalar: one per element, **1 000 000**. AVX2: one _mm256_mul_ps per 8 elements, 1 000 000 / 8 = **125 000**, i.e. 8× fewer [[p.26]].

Q: A dot product with 4 partial sums runs on n = 1 003 elements. Compute split_point, the number of vector iterations and the number of scalar remainder iterations.
S: split_point = 1 003 − (1 003 % 4) = 1 003 − 3 = **1 000**. Vector iterations: 1 000 / 4 = **250**. Remainder: **3** scalar iterations (i = 1 000, 1 001, 1 002) [[p.43]].

Q: Using the memory-wall table, how many FLOPs per byte must a kernel perform so that DRAM bandwidth does not limit it, in 2010 (102 GFLOP/s, 32 GB/s) and in 2026 (~5 100 GFLOP/s, ~90 GB/s)?
S: Needed intensity = peak FLOP/s ÷ bandwidth. 2010: 102 / 32 ≈ **3.2 FLOP/byte**. 2026: 5 100 / 90 ≈ **57 FLOP/byte** [[p.52]]. The bar rose ~18× in 16 years.

Q: Single-precision SAXPY (X[i] = a·X[i] + Y[i]) reads X[i] and Y[i] and writes X[i], 4 bytes each, and does 2 FLOPs per element. What is its intensity, and is it compute-bound or memory-bound on the 2026 CPU?
S: Bytes per element: 3 × 4 = 12. Intensity = 2 / 12 ≈ **0.17 FLOP/byte**, far below the ~57 needed [[pp.32, 52]]. It is **memory-bound**: on data from DRAM, wider SIMD barely helps [[p.53]].

Q: How many 64-bit doubles fit in one AVX-512 register?
S: 512 / 64 = **8** [[p.15]].
N: 8 | 0

Q: A dot product with 4 partial sums runs on n = 2 050. What is split_point?
S: 2 050 − (2 050 % 4) = 2 050 − 2 = **2 048** [[p.43]].
N: 2048 | 0

Q: For n = 2 050 with 4 partial sums, how many scalar remainder iterations run?
S: 2 050 % 4 = **2** [[p.43]].
N: 2 | 0

Q: The AVX2 demo loop handles 8 floats per iteration. How many iterations for n = 4 096?
S: 4 096 / 8 = **512** iterations, each with 2 loads, 1 multiply, 1 store [[p.26]].
N: 512 | 0

Q: Peak 102 GFLOP/s, DRAM 32 GB/s (2010). By how much is DRAM too slow, given the slide's ~1.2 TB/s needed?
S: 1 200 / 32 ≈ **38x** [[p.52]].
N: 38 | 1
```

## 11 · Exam-style questions (written)

```exam
Explain | Explain why the compiler refuses to auto-vectorize `Z[i] = X[i] + Y[i]` over three pointer arguments, and give two ways to make it vectorize [[pp.20–23]].
Compare | Compare auto-vectorization, compiler hints and intrinsics in terms of effort, control, correctness risk and portability [[pp.18–24]].
Argue | Should you hand-vectorize a filter over a 100 GB column that lives in DRAM? Argue with the memory-wall numbers [[p.52]].
Transfer | Sketch how to vectorize `if (x[i] > t) y[i] = 3*x[i]; else y[i] = x[i];` with masks, and name the instructions you would use [[pp.47–50]].
Explain | Explain why the dot-product loop cannot be vectorized directly, and how partial sums fix it [[pp.38–40]].
Compare | Compare a branch inside a loop with predication: what does each cost, and which vectorizes [[pp.46–47]]?
Argue | A SIMD filter is fast, but the full query barely speeds up. Argue why end-to-end results depend on the other operations [[p.28]].
Transfer | Sparse SAXPY indexes X through K. What must you guarantee before vectorizing, and what does it cost at run time [[p.34]]?
```

## Read next

Primary source: the deck (`../lectures/Lecture_05_Vectorization.pdf`, slides 30–50 are the core). The slides recommend the Intel Intrinsics Guide (https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html) and the masking chapter of Algorithmica (https://en.algorithmica.org/hpc/simd/masking/) [[p.50]]. Review with the cheat sheet.
