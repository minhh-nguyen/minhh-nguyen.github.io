---
kind: page
section: Lectures
course: FOMO
lecture: 02
topic: Main memory and caching
title: Lecture 02 — Main Memory and Caching
subtitle: SRAM and DRAM, virtual memory and the TLB, locality, cache internals, prefetching and coherence — and the best practices that follow.
win: You can explain why a DRAM access costs ~60 ns while an L1 hit costs ~4 cycles, predict TLB and cache behavior of a data structure, and name the fix. This is the base of lessons 0002 and 0009.
out: lectures/02-memory-cache.html
---

## 1. Learning goals

| Goal | Where it is tested |
| --- | --- |
| Compare SRAM and DRAM, and the DIMM → rank → chip → bank structure | lesson 0002, section 1 |
| Explain virtual memory, the TLB and huge pages | exam questions 3 and 5 [[p.36]] |
| Use temporal and spatial locality to predict cache behavior | lesson 0002, section 3 |
| Know when prefetching helps and when it cannot | exam question 4 [[p.36]] |
| Explain MESI-style coherence | exam question 2 [[p.36]] |

## 2. Memory technologies

Memory stores instruction codes and data; registers take ≤1 cycle, main memory tens of cycles over the system bus, external memory hundreds of cycles or more [[p.4]].
ROM-type memories are non-volatile; RAM is volatile and comes as SRAM or DRAM [[p.5]].
Static memories keep data while powered; dynamic memories lose content over time and need periodic refresh [[p.6]].
Access can be random, sequential, associative (by tag, as in TCAMs) or stack-based; organization can be uniform or NUMA [[p.7]].

| | SRAM | DRAM |
| --- | --- | --- |
| Cell | flip-flop, 2/4/6 transistors | capacitor + 1 transistor |
| Refresh | no | yes |
| Use | caches (on chip, 10s of MB) | main memory (10s of GB–TB) |

[[pp.8, 12, 17]]

### 2.1 DRAM organization

A bank holds data in rows and columns and is read row first, then column; a chip has several banks for capacity [[p.12]].
A rank is several chips accessed at the same addresses, which increases bandwidth; a DIMM holds ranks that can be accessed separately; servers have up to 16 DIMMs per CPU [[p.12]].
Nominal bandwidth per DIMM: DDR3 12–15 GB/s, DDR4 12–25 GB/s [[p.12]].
The row address drives a DRAM page onto the sense amplifiers; the column address selects a part of it onto the bus [[p.15]].

### 2.2 Why DRAM latency varies

A DRAM read passes several stages, and each can stall: queueing (A), the request to the memory controller (B), conversion to commands (C), the command to the DRAM (D), the access itself (E), and the transfer back (F) [[p.14]].
The access needs only a CAS if the row is open, RAS + CAS otherwise, or PRE + RAS + CAS if another row must be closed first [[p.14]].

```math
DRAM latency = A + B + C + D + E + F
```

[[p.14]]

### 2.3 HBM

HBM is DRAM in a 3D-stacked package with modest capacity; wider buses give high bandwidth; access granularity exceeds 512-bit cache lines; it sits on the same package as GPUs and accelerators [[p.16]].

## 3. Virtual memory

Each application sees a continuous address space owned only by it, which eases programming and improves security [[p.19]].
The cost: every access maps a process-specific virtual address to a physical one, done by the OS and the MMU, at page granularity, with the page table itself in memory [[p.19]].
Allocating memory touches no physical memory; a physical page is looked up or allocated when the address is first accessed [[p.20]].
The TLB, a content-addressable memory of 1000s of entries, caches parts of the page table; a TLB miss means extra memory reads [[p.20]].

Most OSes use 4 KB pages by default; huge pages (MBs or 1 GB) need fewer TLB entries and give physically contiguous memory (useful for DMA), but may fragment memory [[p.21]].

## 4. Caches

### 4.1 Locality

Temporal locality: recently used items are likely to be used again soon; spatial locality: items with nearby addresses are used close together in time [[p.23]].
In `for (i…) sum += array[i];`, `sum` shows temporal locality and the array spatial locality; the loop's code is temporal and its sequence of instructions spatial [[p.24]].

### 4.2 Managing a cache

Inclusivity: lower levels usually also hold the data of higher levels [[p.25]].
The replacement policy decides what to evict and can be a crucial optimization [[p.25]].
Modified data is written through immediately, or written back at replacement time [[p.25]].
Caching exists at every scale — responses, storage media, I/O drivers, CPU caches — with the same challenges: overhead, size, predictable structures and coherence [[p.26]].

### 4.3 Cache internals

Caches load and evict whole 64 B lines; write-back is not immediate, so lines become dirty [[p.29]].
Many memory addresses map to one or a few cache slots, which causes conflicts; cache coloring lays data out to avoid them [[p.30]].
Reads bring lines into L1; eviction moves them to larger levels; a dirty line evicted from the LLC is written to DRAM [[p.31]].
A non-allocating load reads without caching the line [[p.31]].

| Data size (2015 example) | Latency |
| --- | --- |
| ≤ 32 KB (L1) | ~5 cycles |
| ≤ 1 MB (L2) | ~10–19 cycles |
| ≤ 14 MB (L3) | ~40–95 cycles |
| beyond L3 (DRAM) | ~210–500 cycles |
| ~7 GB+, page table beyond L3 | ~600–740 cycles |

[[p.32]]

### 4.4 Prefetching

| Prefetcher | Pattern | Fetches |
| --- | --- | --- |
| next-line | miss a | a+1 |
| stream | miss a, a+1 | a+2, a+3 |
| stride | miss a, a+20 | a+40, a+60 |

[[p.27]]

Prefetching favors sequential access; pointer chasing defeats it, and real prefetchers stay simple because accuracy costs complexity [[p.27]].
For storage, transparent prefetching is not that useful because a wrong guess costs too much; prefetching by the application (overlapping compute and I/O) is a good idea [[p.28]].

## 5. Coherence across cores

If Core 1 has a dirty line and Core 2 wants it, the cores must coordinate on every memory access, e.g. with a snooping protocol over the interconnect [[p.33]].
Lines are tagged Modified, Exclusive, Shared or Invalid; before a read or write the intention is broadcast and states change locally and remotely [[p.33]].

## 6. Best practices

- Avoid random access across many pages (TLB bottleneck): reorganize data, e.g. a sorted array instead of a hash table for ranges, or use huge pages [[p.34]].
- Avoid pointer chasing, which cannot be prefetched: move parts of the pointed-to data up into the parent structure [[p.34]].
- Avoid working sets larger than the LLC: process in batches and combine [[p.34]].
- Use perf tools with CPU performance counters to find memory-hierarchy issues [[p.34]].

## 7. Exercises

The deck's exam-style questions [[p.36]]:

```exam
Argue | True or false: even though we can add transistors to a CPU, if they are not used directly as part of a core, they are not very useful.
Argue | True or false: in directory-based cache coherence, writes to a cache line in Exclusive state incur no coherence messaging overhead.
Transfer | Give an application or data structure that might suffer from excessive TLB misses.
Transfer | Give an application or data structure that benefits from prefetching in main memory.
Explain | What issue or issues do huge pages solve?
```

## 8. Quick check

```mcq
Q: Why does a DRAM read sometimes need PRE + RAS + CAS?
- Another row is open in the bank and must be closed first
- The TLB missed
- The cache line is dirty
A: 1
Why: E1 needs only CAS, E2 RAS + CAS, E3 PRE + RAS + CAS [[p.14]].

Q: Which access pattern can a stride prefetcher help?
- a, a+20, a+40, …
- Following next-pointers in a linked list
- Random keys in a hash table
A: 1
Why: Stride prefetching detects constant gaps; pointer chasing has none [[p.27]].

Q: Latency jumps to ~600–740 cycles for data sets of several GB. Why?
- The page-table entries no longer fit in the L3
- The L1 is too small
- The data is on SSD
A: 1
Why: The 2015 latency curve marks the step "PT > L3" around 7 GB [[p.32]].
```

## 9. Further reading

Slides: Lecture 02 Main Memory and Caching, pp.1–36. Practice: lesson 0002 and practice lesson 0009. Reference: numbers to know, glossary, slide checklist.
