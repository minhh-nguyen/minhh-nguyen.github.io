---
kind: page
section: Lectures
course: FOMO
lecture: 07
topic: GPUs
title: Lecture 07 — GPUs
subtitle: GPGPU architecture, the SIMT execution model, warps and latency hiding, memory access patterns, and getting data to the GPU.
win: You can compare CPU and GPU execution, compute how many warps hide a latency, pick the stride that coalesces, and decide whether a workload is worth offloading. This is the base of lessons 0007 and 0010.
out: lectures/07-gpus.html
---

## 1. Learning goals

The lecture has four parts: GPGPU architectures, execution in a GPU, memory access in GPUs, and data transfer to the GPU [[p.4]].

| Goal | Where it is tested |
| --- | --- |
| Explain why accelerators enter datacenters | lesson 0007, section 1 |
| Map grid, block, warp and thread | lesson 0007, sections 2–3 |
| Compute warps needed for latency hiding | lesson 0007, calculations |
| Choose access patterns that coalesce | lesson 0007, section 4 |
| Decide run-to-finish vs batching, and when to offload | lesson 0007, section 5 |

## 2. Why GPUs

Multi-core scaling may be at its end; accelerators (GPUs, TPUs, FPGAs) are the alternative, and GPUs turned from discrete accelerators into rack-scale systems [[p.2]].
Beyond AI, modern GPUs have plenty of HBM and fast interconnects — the two things that used to limit them for Big Data [[p.3]].
GPGPUs moved from a fixed graphics pipeline to a unified execution model for general workloads: inspired by CPUs, but focused on throughput, not latency [[p.6]].

A GPU has many SMs with small private local memory (scratchpad, a few KBs, not coherent), a shared GPU memory with less capacity than the CPU's but high bandwidth, and limited bandwidth to CPU memory [[p.7]].

| GPU | SMs | CUDA cores | Memory | Bandwidth |
| --- | --- | --- | --- | --- |
| V100 (2017, Volta) | 80 | 5 120 | 16/32 GB HBM2 | 0.9 TB/s |
| A100 (2020, Ampere) | 108 | 6 912 | 40/80 GB HBM2e | ~2 TB/s |
| H100 (2022, Hopper) | 132 | 16 896 | 80 GB HBM3 | 3.35 TB/s |
| B200/GB300 (2024–, Blackwell) | 144–160 | 18 432–20 480 | 192–288 GB HBM3e | 8 TB/s |

[[p.8]]

Per-GPU power grew from 300 W (V100) to 1 400 W (GB300) and ~2 500 W (AMD MI450X) [[p.8]].
Hopper has 18 NVLink links of 50 GB/s for 900 GB/s per GPU; NVLink 6 (Rubin) gives 3.6 TB/s per GPU and 72 GPUs in one rack fabric; UALink 1.0 is the open alternative [[p.9]].

| | CPU | GPU |
| --- | --- | --- |
| Cores | 10–100s | 10 000–30 000s |
| Memory bandwidth | ≈0.5 TB/s DDR per socket | ≈3.35–20 TB/s HBM |
| Memory capacity | 0.5–8 TB | 0.1–0.4 TB per GPU |
| Threads | heavyweight, OS-managed, 1–5 µs to schedule, each its own code | lightweight, no OS, <20 ns, scheduled in batches running the same code |

[[pp.10–11]]

The memory bandwidth gap is now ≈7–40x in favor of the GPU [[p.10]].

## 3. Execution in a GPU

A V100 SM has 64 scalar cores (each FP64, FP32 and INT32 at once) and 8 Tensor Cores; 80 SMs give 5 120 cores [[p.15]].
From Volta to Blackwell each SM has 4 warp schedulers issuing one warp instruction per cycle; Tensor Cores now provide the majority of FLOPs, with a precision ladder from FP64 down to FP4 [[p.16]].

| API | Notes |
| --- | --- |
| CUDA | NVIDIA, de-facto standard, tuned to NVIDIA internals |
| ROCm/HIP | AMD's open stack; PyTorch, vLLM, SGLang supported |
| Triton | Python DSL, tile-level; default backend of torch.compile |
| SYCL/oneAPI, OpenCL | heterogeneous C++; OpenCL largely stagnant for GPGPU |

[[pp.17–18]]

### 3.1 Grid, block, warp

A grid is the bulk of threads a kernel launches; a block is a group of threads executed together on one SM; a warp is the smallest physically scheduled unit, always 32 threads, never declared [[p.19]].
Ideally `#blocks x #threads per block ≥ problem size` [[p.19]].
A kernel launch takes the number of blocks and the threads per block; inside, `blockDim`, `blockIdx` and `threadIdx` give each thread its position [[p.20]].

All threads of a block run on one SM; several blocks can share an SM; each cycle one or more warps advance — 2 per cycle on Volta, 4 on Blackwell [[p.22]].
Within a warp all threads execute the same instructions; if one thread takes a branch, all go through it — branch divergence serializes the paths [[p.23]].
Before Volta warps ran in lock-step; from Volta on, the scheduler can interleave subsets of a warp's threads [[pp.24–25]].

## 4. Latency hiding and memory access

Global memory latency stalls warps; the GPU keeps many warps in flight and runs another while one waits; warps per block = ceil(threads per block / 32) [[p.27]].

| Event | Cost |
| --- | --- |
| Issue one warp instruction | 4 cycles |
| Register read-write latency | 24 cycles → 24/4 = 6 warps |
| Global memory access | ≈400 cycles → 400/4 = 100 warps |
| Memory access every 8th instruction | 100/8 ≈ 12.5 warps |

[[p.28]]

The number of warps can only be influenced implicitly through threads per block [[p.28]].
On a V100, a compute-intensive kernel reaches maximum throughput with more than 16 warps per block; too few warps cannot hide memory latency [[p.29]].

When the problem is larger than the grid, each thread loops over several elements; the stride is the gap between consecutive elements one thread touches [[p.30]].
Best performance comes when the in-flight accesses of a warp are sequential: they coalesce into one 128-byte read, e.g. 32 threads x 4 bytes [[p.34]].

## 5. Getting data to the GPU

GPU memory is smaller than CPU memory, and ad-hoc transfers are expensive: PCIe 6 x16 gives 256 GB/s against TB/s of HBM; so cache input data in GPU memory and process locally [[p.36]].
Coherent superchips (Grace Hopper, Vera Rubin) link CPU and GPU by NVLink-C2C at 900 GB/s to 1.8 TB/s, 7–14x PCIe Gen5/6, with one address space; locality still matters, "like NUMA on steroids" [[p.37]].

| Data size | Model |
| --- | --- |
| fits in GPU memory | run-to-finish: copy input, run all kernels, copy output |
| larger than GPU memory | batching: copy and process batches; overlap transfer and compute |

[[p.38]]

In the SAXPY benchmark, CPU SIMD is ~5x faster than scalar CPU at small sizes and ~2.5x at large ones; the GPU kernel alone is fastest, but end-to-end with copies and no overlap it is about as slow as the scalar CPU [[p.40]].

| Number to keep in mind | Value |
| --- | --- |
| CPU memory / interconnect / GPU memory bandwidth | 0.5 / 0.9–1.8 / 3.35–20 TB/s |
| PCIe 5 / PCIe 6 | 63 GB/s / 256 GB/s |
| Kernel call or PCIe transfer latency | ≅ 10s of µs |

[[p.41]]

Get the data onto the GPU efficiently and keep it there [[p.41]].

### 5.1 When to use a GPU

| Consider a GPU when | Avoid it when |
| --- | --- |
| compute-heavy, bandwidth-sensitive, data fits in GPU memory | data is small and work is light |
| already compute-bound on CPU and SIMD-friendly | intermediate data is huge and not partitionable |
| part of the work can be offloaded while the CPU continues | compute is not SIMD-friendly (heterogeneous ops, fine-grained sync) |
| | the workload is highly latency-sensitive |

[[p.42]]

## 6. Exercises

The deck has no exam slide; these questions follow its discussion points.

```exam
Explain | What was the idea of SIMD, and how does SIMT extend it [[pp.11–12]]?
Explain | What are the benefits of fine-grained warp scheduling over lock-step execution [[p.25]]?
Compare | Which stride is better, 1 or the grid size, and why [[pp.31–34]]?
Argue | Why does the end-to-end GPU SAXPY barely beat the CPU, and what would fix it [[pp.38, 40]]?
```

## 7. Quick check

```mcq
Q: How many warps hide a 400-cycle memory latency if one warp instruction takes 4 cycles?
- 100
- 6
- 32
A: 1
Why: 400 / 4 = 100 [[p.28]].

Q: Which access pattern coalesces?
- Consecutive threads read consecutive 4-byte elements
- Each thread reads 4 consecutive elements
- Threads read random addresses
A: 1
Why: Sequential in-flight accesses of a warp form one 128-byte read [[p.34]].

Q: The input is larger than GPU memory. Which model applies?
- Batching, overlapping transfer and compute
- Run-to-finish
- No GPU can be used
A: 1
Why: Data larger than GPU memory is processed in batches [[p.38]].
```

## 8. Further reading

Slides: Lecture 07 GPUs, pp.1–43. Practice: lesson 0007 and practice lesson 0010. Reference: numbers to know, glossary, slide checklist.
