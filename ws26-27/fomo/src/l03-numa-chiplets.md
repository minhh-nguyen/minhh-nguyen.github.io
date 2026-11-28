---
kind: cheat
course: FOMO
lecture: 03
topic: NUMA and Chiplets
deck: Chiplets
title: NUMA and Chiplets
lesson_file: 0003-numa-and-chiplets.html
---

Keywords, one line each. Page numbers refer to `../lectures/Lecture_03_Chiplets.pdf`. Slides 17–18 are die photos.

## Numbers to memorise

| What | Value | p. |
| --- | --- | --- |
| latency: same core / same socket / other socket | <5 ns / ~80 ns / ~160 ns (1:2) | 14 |
| bandwidth: local / remote | 60–90 / 20–30 GB/s (2:1–3:1) | 15 |
| numactl distances | 10 local, 21 remote | 16 |
| max die area | ~800–850 mm² | 19 |
| Infinity Fabric link | ~100+ GB/s | 20 |
| cross-chiplet L3 / line transfer | ~2x / >2x on-die | 21–22 |
| V-Cache L3 per chiplet | 32 → 96 MB (64 → 128 MB in newer parts) | 25 |

## Keywords

| Keyword | One line | p. |
| --- | --- | --- |
| Moore's law | Transistor count doubles about every 2 years; still going | 4–5 |
| Dennard scaling | Constant power density as transistors shrink; ended ~2005 → multicore | 3–4 |
| vertical / implicit | ILP, data parallelism, SMT inside a core; the hardware does it | 6–7 |
| horizontal / explicit | Multicore, multi-socket, distributed; the software must use it | 7–9 |
| NUMA | Per-socket DRAM; remote is slower | 10 |
| directory coherence | Centralised or distributed; costs resources and latency; used across NUMA regions and for CXL; PCIe is not coherent | 12 |
| communication path | Same core → L1/L2, same CPU → L3, other CPU → DRAM; coordination cost grows superlinearly | 13 |
| first touch | Page placed on the toucher's node; processes scheduled anywhere by default | 16 |
| numactl | `-H` shows topology; `--cpunodebind --membind` pins | 16 |
| chiplet / die / tile | Modular block with a defined interface; AMD Zen 2017, Intel, Apple Ultra, Arm | 19 |
| yield | Falls exponentially with die size; with chiplets you discard one small die | 19 |
| MCM | Several dies in one socket, seen by the OS as one CPU | 20 |
| 2D / 2.5D / 3D | Substrate + SerDes (Infinity Fabric) / bridge (EMIB) / stacking (Foveros, V-Cache) | 20 |
| UCIe | Open D2D standard, "PCIe for chiplets", enables multi-vendor packages | 20, 24 |
| "shared" LLC | Sum of per-CCD L3s; near + far | 21 |
| home node | Where a line's directory entry lives; latency = hop count | 22 |
| sub-NUMA | NUMA within a socket; AMD L3-as-NUMA-node, Intel SNC; scales: cluster → chiplet → socket | 23 |
| heterogeneity | Mixed nodes and vendors; big + small cores; CXL accelerator chiplets | 24 |
| 3D V-Cache | Stacked SRAM; capacity, not speed; asymmetric parts | 25 |
| software response | lscpu/hwloc; thread + data on one CCD; shard per chiplet; hierarchical locks; perf c2c | 26 |

## Exam-style questions from the deck [[p.28]]

1. T/F: chiplets have changed how the internals of a CPU core work.
2. Two reasons why 3D stacking is not typically used for stacking compute dies.
3. Two possible sources of NUMA effects on modern servers.
4. Hash table of about half the LLC: chiplet-partitionable? Why or why not?
