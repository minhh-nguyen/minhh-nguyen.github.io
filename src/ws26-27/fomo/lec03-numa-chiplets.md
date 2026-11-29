---
kind: page
section: Lectures
course: FOMO
lecture: 03
topic: NUMA and chiplets
title: Lecture 03 — NUMA and Chiplets
subtitle: Why CPUs went parallel, what non-uniform memory access costs, and how chiplets bring NUMA inside one socket.
win: You can name the levels of hardware parallelism, estimate local vs remote memory cost, read numactl output, and explain what chiplets change for caches, coherence and software placement. This is the base of lessons 0003 and 0009.
out: lectures/03-numa-chiplets.html
---

## 1. Learning goals

| Goal | Where it is tested |
| --- | --- |
| Explain Moore's law, Dennard scaling and the switch to multicore | lesson 0003, section 1 |
| Classify implicit and explicit parallelism | lesson 0003, section 1 |
| Quantify NUMA latency and bandwidth | exam question 3 [[p.28]] |
| Explain why chiplets exist and how they are packaged | exam questions 1–2 [[p.28]] |
| Decide placement and data structures on chiplet CPUs | exam question 4 [[p.28]] |

## 2. Why CPUs went parallel

Moore's law: transistor counts double about every two years; Dennard scaling: as transistors shrink, power density stays constant [[p.4]].
Moore's law needs Dennard scaling to be practical [[p.4]].
Around 2005 Dennard scaling stopped; switching to multicore kept Moore's law alive [[p.3]].
In 42 years of trend data, transistor counts keep rising while single-thread performance, frequency and power flatten after 2005 and the number of cores rises [[p.5]].

### 2.1 Levels of hardware parallelism

| Level | Kind | Who exploits it |
| --- | --- | --- |
| Instruction and data parallelism | implicit, vertical | hardware, (almost) free lunch |
| Simultaneous multithreading | implicit | hardware |
| Multicores | explicit, horizontal | the programmer, with effort |
| Multi-socket multicores | explicit | the programmer |
| Distributed systems | explicit | the programmer, over machines |

[[pp.6–9]]

## 3. NUMA: non-uniform memory access

In a multi-socket machine each CPU has its own memory; local access is faster than remote [[p.10]].
Coherence across cores uses snooping on one chip; across NUMA regions and with CXL devices it uses directory-based coherence, which costs resources and latency [[pp.11–12]].
PCIe by itself is not cache-coherent [[p.12]].

Threads communicate through memory: on the same core via L1/L2, on the same CPU via L3, on different CPUs via main memory [[p.13]].
Coordination cost scales superlinearly with the number of cores and sockets [[p.13]].

| Path | Latency | Bandwidth |
| --- | --- | --- |
| Same core | <5 ns | — |
| Local DRAM | ~80 ns | 60–90 GB/s |
| Remote DRAM | ~160 ns | 20–30 GB/s |
| Rule of thumb | 1:2 | 2:1 to 3:1 |

[[pp.14–15]]

### 3.1 Linux and NUMA

By default processes are scheduled randomly across CPUs, and physical memory is allocated on first touch — a problem if the process moves [[p.16]].
`numactl -H` shows nodes, their CPUs, size, free memory and distances (10 local, 21 remote in the example); `numactl --cpunodebind=0 --membind=0 someapp` pins a process [[p.16]].

## 4. Chiplets

Caches take a very large part of a 2015 die; the MMU and TLB are also significant [[p.17]].
Today's packages combine several dies: AMD's MI300 joins an I/O die, accelerator dies, CPU dies and 8 HBM3 stacks with 3D hybrid bonding and a 2.5D silicon interposer [[p.18]].

### 4.1 Why chiplets

Moore's law slows and die area is limited to ~800–850 mm²; yield falls exponentially with die size, because one defect can lose the whole die [[p.19]].
Chiplets build the CPU from several small dies in one package: one defect discards one small die, so yield improves; AMD Zen (2017) popularized this, now also Intel, Apple, Arm vendors and RISC-V startups [[p.19]].

### 4.2 Packaging and interconnects

| Packaging | Example |
| --- | --- |
| 2D multi-chip module | several dies on a substrate, seen by the OS as one CPU |
| 2.5D silicon bridge | Intel EMIB |
| 3D stacking | Intel Foveros, AMD V-Cache |

[[p.20]]

Die-to-die links include AMD Infinity Fabric (~100+ GB/s per link) and the open UCIe standard, "PCIe for chiplets" [[p.20]].
To software it looks like one CPU, but underneath it is a micro-network [[p.20]].

### 4.3 Caches and coherence

A "shared LLC" on a datasheet is the sum of per-chiplet LLCs: a "64 MB L3" can be 2 x 32 MB, so a thread has 32 MB near and 32 MB far (~2x) [[p.21]].
Across chiplets snooping is too expensive, so coherence is directory-based: a home node per line, point-to-point messages, latency by hop count [[p.22]].
Cross-die line transfer costs more than 2x on-die latency, and directory traffic slows even local hits slightly [[p.22]].

### 4.4 Sub-NUMA inside one socket

Distant-chiplet memory or LLC access behaves like NUMA-far; interleaved vs localized placement changes effective bandwidth [[p.23]].
Vendors expose this: AMD L3 domains as NUMA nodes, Intel sub-NUMA clustering (SNC) on Sapphire Rapids [[p.23]].
NUMA now exists at several scales — core cluster → chiplet → socket — so DBMS and runtimes must become chiplet-aware [[p.23]].

### 4.5 Heterogeneity and 3D stacking

Chiplets mix dies from different process nodes: compute on the newest node, I/O and memory controllers on cheaper mature nodes; UCIe even mixes vendors [[p.24]].
The "one homogeneous x86 box" assumption no longer holds: asymmetric cores and accelerator chiplets appear in one part [[p.24]].
AMD 3D V-Cache bonds an SRAM die on the compute chiplet: L3 grows from 32 to 96 MB per chiplet — stacking adds capacity, not speed [[p.25]].

## 5. What software should do

- Discover the topology: lscpu, hwloc [[p.26]].
- Place threads and their data within one CCD/LLC domain; shard data structures and buffer pools per chiplet [[p.26]].
- Avoid cross-die locks: use hierarchical or combining locks instead of one global spinlock [[p.26]].
- Measure with topology in mind: perf c2c for coherence traffic, per-CCD IPC variance [[p.26]].

Chiplets bring yield, efficiency and specialization, but complicate the memory hierarchy [[p.27]].

## 6. Exercises

The deck's exam-style questions [[p.28]]:

```exam
Argue | True or false: chiplets have changed how the internals of a CPU core work.
Explain | Give at least two reasons, each with a short explanation, why 3D stacking is not typically used to stack compute dies.
Transfer | Name two possible sources of NUMA effects on modern servers.
Argue | A large hash table (about half the LLC): is it chiplet-partitionable? Why or why not?
```

## 7. Quick check

```mcq
Q: numactl -H shows distances 10 and 21. What does that suggest?
- Remote access costs about twice local access
- Remote access is 21 ns
- Node 1 has 21 cores
A: 1
Why: Distances are relative; the deck's rule of thumb for latency is 1:2 [[pp.14, 16]].

Q: Why is snooping replaced by directories across chiplets?
- Broadcast over the die-to-die fabric is too expensive
- Directories need no extra hardware
- Chiplets have no caches
A: 1
Why: Snooping assumes a fast broadcast medium on one die [[p.22]].

Q: What does 3D V-Cache add?
- L3 capacity
- L3 speed
- More cores
A: 1
Why: Stacking adds capacity, not speed [[p.25]].
```

## 8. Further reading

Slides: Lecture 03 NUMA and Chiplets, pp.1–28. Practice: lesson 0003 and practice lesson 0009. Reference: numbers to know, glossary, slide checklist.
