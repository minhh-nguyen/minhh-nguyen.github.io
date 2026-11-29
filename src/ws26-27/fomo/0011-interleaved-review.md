---
kind: page
section: Practice lessons
course: FOMO
lecture: 01–07
topic: Interleaved review
title: Interleaved review, lectures 01–07
subtitle: One win: retrieve each lecture's core idea when the questions arrive mixed, as in the exam. Answer before you look.
win: You can answer mixed questions from all seven lectures without knowing which lecture they come from.
out: lessons/0011-interleaved-review.html
---

## 1. Mixed questions

```mcq
Q: An NVMe SSD with 10 µs latency should deliver 500 K IOPS. Queue depth?
- 5
- 50
- 500
A: 1
Why: Little's Law: 5·10⁵ × 10⁻⁵ = 5 [[L01 p.30]].

Q: Which prefetcher helps a scan with a constant gap of 20 elements?
- Stride
- Next-line only
- None can
A: 1
Why: Stride prefetching: miss a, a+20 → fetch a+40, a+60 [[L02 p.27]].

Q: What does Amdahl's law say about adding cores to a 50% parallel program?
- The speedup can never exceed 2x
- The speedup grows with the cores
- It depends on the cache size
A: 1
Why: 1 / (1 − 0.5) = 2 [[L06 p.8]].

Q: Why do GPUs keep many warps in flight?
- To hide memory latency by switching to a ready warp
- To save power
- Because each warp needs its own SM
A: 1
Why: A warp runs while another stalls on global memory [[L07 p.27]].

Q: A ZNS SSD avoids which cost of a conventional SSD?
- Garbage collection and write amplification within a zone
- PCIe transfers
- The file system
A: 1
Why: Zones are written sequentially and reset, so no GC is needed within a zone [[L01 p.38]].

Q: Which loop cannot be vectorized directly?
- sum = sum + X[i] * Y[i]
- Z[i] = X[i] * Y[i] with restrict pointers
- X[i] = a * X[i] + Y[i] without overlap
A: 1
Why: The accumulator is a loop-carried dependency [[L05 p.38]].

Q: A thread runs on node 1, its memory was first touched on node 0. What does each access cost?
- Remote latency, about 2x local
- The same as local
- An SSD access
A: 1
Why: First touch places memory on node 0; remote costs ~160 vs ~80 ns [[L03 pp.14, 16]].

Q: Which statement about out-of-order execution is right?
- It runs instructions when their inputs are ready
- It changes the program's results
- It is controlled by the OS
A: 1
Why: OoO follows data availability, not strict program order [[L04 p.9]].

Q: Which wait is cheapest?
- Uncontended futex lock, ~20 ns
- Context switch, ~1–10 µs
- Network RPC, ~50–1000 µs
A: 1
Why: The cost-of-coordination ladder [[L06 p.6]].

Q: What does a dirty cache line mean?
- Modified in the cache, not yet written to DRAM
- Corrupted data
- A line evicted from L1
A: 1
Why: Write-back is not immediate, so lines become dirty [[L02 p.29]].

Q: Why do chiplets improve yield?
- One defect discards only a small die
- Smaller dies run faster
- They need no interposer
A: 1
Why: Yield falls exponentially with die size [[L03 p.19]].

Q: When is a GPU NOT the ideal choice?
- The workload is highly latency-sensitive
- The workload is compute-heavy and fits in GPU memory
- The workload is SIMD-friendly and compute-bound
A: 1
Why: The rules of thumb list latency-sensitive work as a poor fit [[L07 p.42]].
```

## 2. Mixed calculations

```calc
Q: HDD, a = 10 ms, 0.1 ms per block: 20 random blocks. Time in ms?
S: 20 × 10.1 = **202 ms** [[L01 p.21]].
N: 202 | 0

Q: Average access: 90% at 4 cy, 9% at 10 cy, 1% at 200 cy. Cycles?
S: 3.6 + 0.9 + 2 = **6.5** [[L01 p.6]].
N: 6.5 | 0.05

Q: AVX2 float32 lanes?
S: 256 / 32 = **8** [[L05 p.15]].
N: 8 | 0

Q: Amdahl: p = 0.9, s = 9. Speedup?
S: 1 / (0.1 + 0.1) = **5x** [[L06 p.8]].
N: 5 | 0

Q: Warps to hide a 24-cycle register latency, 4 cycles per instruction?
S: **6** [[L07 p.28]].
N: 6 | 0

Q: Remote scan of 40 GB at 20 GB/s. Seconds?
S: **2 s** [[L03 p.15]].
N: 2 | 0
```

## 3. Explain in one minute

```exam
Explain | Why sequential beats random access, on HDDs and beyond [[L01 p.21]].
Explain | Why a datasheet's "shared L3" may not behave as one cache [[L03 p.21]].
Explain | Why moving fewer bytes beat 32 cores in the disk example [[L06 p.18]].
Explain | Why GPU-resident data is the rule of thumb [[L07 p.41]].
```

Back to the FOMO course page for the lessons, lectures and references.
