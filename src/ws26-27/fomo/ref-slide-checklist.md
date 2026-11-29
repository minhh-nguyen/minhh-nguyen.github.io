---
kind: page
section: Reference
course: FOMO
lecture: 01–07
topic: Slide checklist
title: Slide checklist
subtitle: Every examinable slide range of lectures 01–07, what it says, and where this site covers it. Tick a range off when you can explain it without notes.
out: reference/slide-checklist.html
---

## 1. Lecture 01 · Storage

| Pages | Content | Covered in |
| --- | --- | --- |
| 3–10 | hierarchy: latency, capacity, management, interconnect, units moved | lesson 0001 §1, Lecture 01 §2 |
| 13–15 | single core → multicore → multi-socket; local vs remote memory | Lecture 01 §2.2, Lecture 03 |
| 16–17 | purposes of storage; when storage performance matters | Lecture 01 §3 |
| 19–21 | HDD anatomy, seek + rotation + transfer, random vs sequential | lesson 0001 §2, practice 0008 |
| 22–25 | SSD internals, erase-before-write, GC, WA, wear leveling, controller, SSD vs HDD | lesson 0001 §3 |
| 27–31 | AHCI vs NVMe, queues, doorbells, MSI-X, bandwidth, Little's Law, software cost | lesson 0001 §4, practice 0008 |
| 32–33 | POSIX I/O, libaio, io_uring, SPDK; OS vs app-managed storage | Lecture 01 §6.1, §7 |
| 35–39 | NVMe-oF, CXL, ZNS, computational storage | Lecture 01 §5.2, §6.2 |
| 41–53 | OS view: file system parts, superblock, bitmap, inodes, buffer cache | Lecture 01 §7 |
| 55–59 | serialization, CSV vs Parquet, Parquet vs Arrow, parsing cost | Lecture 01 §8 |
| 61 | exam-style questions | Lecture 01 §9 |

[[L01 pp.1–61]]

## 2. Lecture 02 · Main memory and caching

| Pages | Content | Covered in |
| --- | --- | --- |
| 4–8 | memory types, volatility, access modes, cells | Lecture 02 §2 |
| 9–15 | SRAM vs DRAM, DRAM organization, read stages, row and column access | lesson 0002 §1, Lecture 02 §2.1–2.2 |
| 16–17 | HBM; cache, main memory, virtual memory | lesson 0002 §1 |
| 19–21 | virtual memory, MMU, TLB, huge pages | lesson 0002 §2, practice 0009 |
| 23–26 | locality, inclusivity, replacement, write-through vs write-back | lesson 0002 §3–4 |
| 27–28 | hardware prefetching; prefetching for storage | lesson 0002 §4 |
| 29–32 | cache lines, conflicts and coloring, multi-level cache, latency curve | Lecture 02 §4.3 |
| 33 | coherence, MESI, snooping | lesson 0002 §5 |
| 34–35 | best practices for caches and TLBs | Lecture 02 §6 |
| 36 | exam-style questions | Lecture 02 §7 |

[[L02 pp.1–36]]

## 3. Lecture 03 · NUMA and chiplets

| Pages | Content | Covered in |
| --- | --- | --- |
| 3–9 | Moore, Dennard, types of hardware parallelism | lesson 0003 §1 |
| 10–16 | NUMA, coherence across sockets, latency and bandwidth ratios, numactl | lesson 0003 §2, practice 0009 |
| 17–20 | die layout, why chiplets, packaging and interconnects | lesson 0003 §3 |
| 21–23 | chiplet cache layout, directory coherence, sub-NUMA | lesson 0003 §4 |
| 24–26 | heterogeneity, 3D V-Cache, what software should do | Lecture 03 §4.5, §5 |
| 28 | exam-style questions | Lecture 03 §6 |

[[L03 pp.1–28]]

## 4. Lecture 04 · Code execution on a CPU

| Pages | Content | Covered in |
| --- | --- | --- |
| 4–9 | stages, subscalar, pipelining, superscalar, OoO | lesson 0004 §1–2, practice 0010 |
| 10–14 | branches, prediction, removing branches | lesson 0004 §3 |
| 15 | internal accelerators | lesson 0004 §4 |
| 16–19 | CISC vs RISC, RISC-V, NVIDIA's RISC-V and Grace | lesson 0004 §5 |
| 21 | exam-style questions | Lecture 04 §8 |
| 22 | summary | Lecture 04 §7 |

[[L04 pp.1–22]]

## 5. Lecture 05 · Vectorization (printed page numbers)

| Pages | Content | Covered in |
| --- | --- | --- |
| 3–17 | SIMD vs SISD, SSE/AVX, instruction classes | lesson 0005 §1 |
| 18–26 | auto-vectorization, restrict, ivdep, intrinsics, demo | lesson 0005 §2 |
| 27–28 | vectorized database operations | lesson 0005 §5 |
| 30–36 | dependencies, SAXPY, sparse SAXPY, explicit SAXPY | lesson 0005 §3–4 |
| 37–44 | dot product, partial sums, split_point | lesson 0005 §3 |
| 45–50 | branches, predication, masks, blend and mask intrinsics | lesson 0005 §4 |
| 52–53 | memory wall, summary | lesson 0005 §5, practice 0010 |

[[L05 pp.1–53]]

## 6. Lecture 06 · Concurrency and parallelism (printed page numbers)

| Pages | Content | Covered in |
| --- | --- | --- |
| 5–6 | taxonomy, cost of coordination | lesson 0006 §1, Lecture 06 §2 |
| 8–18 | Amdahl, disk example, redesign, runtime breakdown | lesson 0006 §1, practice 0010 |
| 20–23 | processes, threads, scheduling, context switches, syscalls | lesson 0006 §2 |
| 25–31 | synchronization, guarantees, mechanisms, lock choice, futex | lesson 0006 §3–4 |
| 33–38 | reader/writer, copy-on-write, pipelines, NUMA and sync | lesson 0006 §5 |
| 40 | exam-style questions | Lecture 06 §7 |

[[L06 pp.1–40]]

## 7. Lecture 07 · GPUs

| Pages | Content | Covered in |
| --- | --- | --- |
| 2–11 | trends, GPGPU, architecture, GPU table, NVLink, CPU vs GPU | lesson 0007 §1 |
| 14–18 | inside an SM, Tensor Cores, programming models | lesson 0007 §2–3 |
| 19–25 | grid, block, warp, scheduling, divergence, warp scheduling | lesson 0007 §2–3 |
| 27–34 | latency hiding, stride loops, coalescing | lesson 0007 §4, practice 0010 |
| 36–42 | data transfer, superchips, run-to-finish vs batching, numbers, rules of thumb | lesson 0007 §5 |

[[L07 pp.1–43]]
