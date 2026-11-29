---
kind: page
section: Practice lessons
course: FOMO
lecture: 02
topic: Memory cost model
title: What does one access cost?
subtitle: One win: put a number on a memory access — cache level, TLB, DRAM, remote NUMA node or far chiplet.
win: You can compute average access time from hit rates, count cache lines and TLB entries, and estimate the slowdown of remote and far-chiplet accesses.
out: lessons/0009-memory-cost-model.html
---

## 1. The ladder of latencies

| Where the data is | Latency |
| --- | --- |
| L1 | ~4 cycles (≈5 in the 2015 curve) |
| L2 | ~10 cycles |
| L3 | ~30–60 cycles |
| Local DRAM | ~100–200 cycles, ~60–80 ns |
| Remote DRAM (other socket) | ~160 ns |

[[L01 p.6]] [[L02 p.32]] [[L03 p.14]]

## 2. Average access time

Multiply each level's latency by the share of accesses it serves, then add.

```steps
Step 1: 90% L1 (4 cy), 7% L2 (10 cy), 2% L3 (40 cy), 1% DRAM (200 cy). | 3.6 + 0.7 + 0.8 + 2 = 7.1 cycles [[L01 p.6]].
Step 2: Which term dominates? | DRAM: 1% of accesses give 2 of the 7.1 cycles.
Step 3: DRAM share rises to 5% (taken from L1). | 3.44 + 0.7 + 0.8 + 10 = 14.94 cycles, about 2x slower.
Key: A few percent of DRAM misses decide the average; that is why locality matters [[L02 p.23]].
```

## 3. Lines and pages

Caches move whole 64 B lines [[L02 p.29]]; the OS maps 4 KB pages by default, huge pages are MBs or 1 GB [[L02 p.21]].

```steps
Step 1: Scan 10⁶ int64 values. Lines loaded? | 8 MB / 64 B = 125 000 lines [[L02 p.29]].
Step 2: Misses per element without prefetching? | 1 in 8 = 12.5% [[L02 p.24]].
Step 3: Pages touched with 4 KB pages, and with 2 MB pages? | 8 MB / 4 KB = 2 048; 8 MB / 2 MB = 4 [[L02 p.21]].
Key: Sequential scans use every byte of a line; random probes use 8 of 64 bytes and may miss the TLB too.
```

**Common trap.** Pointer chasing cannot be prefetched, so each hop pays the full DRAM latency [[L02 pp.27, 34]].

## 4. NUMA and chiplets

Remote latency is about 2x local (1:2) and remote bandwidth about a half to a third (2:1 to 3:1) [[L03 pp.14–15]].
On a 2-chiplet CPU with "64 MB L3", a thread sees 32 MB near and 32 MB far, at ~2x the latency [[L03 p.21]].

```steps
Step 1: 10⁸ misses, half local (80 ns), half remote (160 ns). Time? | 10⁸ × 120 ns = 12 s [[L03 p.14]].
Step 2: All local? | 10⁸ × 80 ns = 8 s, so remote placement costs 1.5x.
Key: Placement is free performance: bind threads and memory to the same node (numactl) [[L03 p.16]].
```

## 5. Exercises

```calc
Q: 95% L1 (4 cy), 4% L2 (10 cy), 1% DRAM (200 cy). Average in cycles?
S: 3.8 + 0.4 + 2 = **6.2 cycles** [[L01 p.6]].
N: 6.2 | 0.05

Q: 80% L1 (4 cy), 10% L2 (10 cy), 5% L3 (40 cy), 5% DRAM (200 cy). Average in cycles?
S: 3.2 + 1 + 2 + 10 = **16.2 cycles** [[L01 p.6]].
N: 16.2 | 0.05

Q: How many 64 B lines does a 1 MB array span?
S: 2²⁰ / 2⁶ = **16 384** lines [[L02 p.29]].
N: 16384 | 0

Q: How many 4 KB pages does a 16 GB table need?
S: 16·2³⁰ / 2¹² = 2²² = **4 194 304** pages [[L02 p.21]].
N: 4194304 | 0

Q: How many 1 GB huge pages does a 16 GB table need?
S: **16** [[L02 p.21]].
N: 16 | 0

Q: A linked list of 10⁵ nodes, every hop a DRAM miss at 80 ns. Traversal time in ms?
S: 10⁵ × 80 ns = **8 ms** [[L02 p.34]].
N: 8 | 0

Q: 2·10⁸ misses: 75% local (80 ns), 25% remote (160 ns). Time in s?
S: Average 100 ns × 2·10⁸ = **20 s** [[L03 p.14]].
N: 20 | 0

Q: Scan 30 GB from remote memory at 20 GB/s. Time in s?
S: 30 / 20 = **1.5 s** [[L03 p.15]].
N: 1.5 | 0

Q: Same scan from local memory at 60 GB/s. Time in s?
S: 30 / 60 = **0.5 s** [[L03 p.15]].
N: 0.5 | 0

Q: A thread's working set of 48 MB on 2 x 32 MB L3 fills the near L3 first; near hits 40 ns, far 80 ns. Average L3 hit latency in ns?
S: 32/48 near, 16/48 far: 26.7 + 26.7 ≈ **53 ns** [[L03 p.21]].
N: 53 | 1
```

## 6. Quick check

```mcq
Q: Which data structure suffers most from TLB misses?
- A large hash table probed at random keys
- A sequentially scanned array
- A small array that fits in L1
A: 1
Why: Random access across many pages is a TLB bottleneck [[L02 p.34]].

Q: Your working set is 3x the LLC. What do the slides suggest?
- Process in batches that fit the cache, then combine
- Add more threads
- Turn off the prefetcher
A: 1
Why: Avoid working sets larger than the LLC; extra work may be worth it [[L02 p.34]].
```

Next: practice lesson 0010 · Lecture 02 and 03 notes · lessons 0002 and 0003.
