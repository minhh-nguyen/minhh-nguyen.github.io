---
kind: cheat
course: FOMO
lecture: 07
topic: GPU Architecture and Execution
deck: GPUs
title: GPU Architecture and Execution
lesson_file: 0007-gpus.html
---

Page numbers are the numbers printed on the slides of `../lectures/Lecture_07_GPUs.pdf`.

## Why accelerators, and the generations

- Multi-core CPU scaling is slowing; accelerators (GPU/TPU/FPGA) trade latency for throughput; GPUs are now rack-scale, not just discrete cards [[p.2]]
- GPUs have plenty of on-device HBM and fast interconnects now, which used to be the limiting factor for Big Data workloads [[p.3]]

| GPU (year) | Arch. | SMs | CUDA cores | HBM | Mem. BW | Power |
| --- | --- | --- | --- | --- | --- | --- |
| V100 (2017) | Volta | 80 | 5,120 | 16/32 GB HBM2 | 0.9 TB/s | 300 W |
| A100 (2020) | Ampere | 108 | 6,912 | 40/80 GB HBM2e | ~2 TB/s | 400 W |
| H100 (2022) | Hopper | 132 | 16,896 | 80 GB HBM3 | 3.35 TB/s | 700 W |
| B200/GB300 (2024–) | Blackwell | 144–160 | 18,432–20,480 | 192–288 GB HBM3e | 8 TB/s | 1,400 W |

[[p.8]]

- NVLink 4 (Hopper): 50 GB/s per bidirectional link, 900 GB/s aggregate per GPU (1.8 TB/s on Blackwell); open alternative UALink 1.0 targets 200 Gbit/s/lane [[p.9]]
- CPU vs GPU: ≈10–100 cores / 0.5 TB/s DDR vs ≈10,000–30,000+ cores / 3.35–20 TB/s HBM — a ≈7–40× bandwidth gap in favor of the GPU [[p.10]]

## Execution model: SIMT, SM, grid/block/warp

- CPU threads: heavyweight, OS-scheduled (1–5 µs), each can run different code. GPU threads: lightweight, no OS involvement (<20 ns), scheduled in batches that run the same code — "a very wide SIMD" [[p.11]]
- SM = Streaming Multiprocessor: many lightweight scalar cores (FP64/FP32/INT32) + Tensor Cores (matrix ops) + SFUs, each with private local/scratchpad memory [[pp.7, 15–16]]
- Precision ladder on modern Tensor Cores: FP64 → FP32/TF32 → BF16/FP16 → FP8 → FP4; Tensor Cores were 1/4 of a V100 SM, now the majority of FLOPs [[p.16]]
- Grid = all threads one kernel launches; block = threads scheduled together on one SM; warp = smallest physically scheduled unit, always 32 threads [[p.19]]
- blockDim = threads per block (e.g. 256); blockIdx = which block (e.g. 0–3); threadIdx = index inside the block (0, 1, …) [[pp.20–21]]
- Scheduling: all threads of a block run on one SM; several blocks may share an SM; one or more warps advance per cycle (2/cycle on Volta, 4/cycle on Blackwell) [[p.22]]
- Branch divergence: if one thread in a warp enters a branch, all 32 "execute" it; diverging paths run sequentially, not in parallel [[p.23]]
- Physical execution: pre-Volta = strict lockstep (idle threads still scheduled); Volta onward = fine-grained scheduling that interleaves subsets of a warp [[pp.24–25]]

## Programming models

- CUDA (NVIDIA, de-facto standard) · ROCm/HIP (AMD, matured, officially supports PyTorch/vLLM/SGLang) · Triton (Python tile-level DSL, default `torch.compile` backend, targets NVIDIA/AMD/TPU) [[p.18]]
- Also: SYCL/oneAPI (heterogeneous incl. FPGAs); OpenCL (still used for embedded/FPGA, largely stagnant for GPGPU) [[p.18]]

## Latency hiding and memory access

- Costs: issuing a warp instruction ≈4 cycles; register-dependency latency ≈24 cycles; global (off-chip) memory access ≈400 cycles [[p.28]]
- Warps needed to hide a stall = stall cycles ÷ 4, scaled by how often that stall happens: 24/4 = 6 warps for register latency; 400/4 = 100 warps for memory, or ≈12.5 if only 1-in-8 instructions is a memory access [[p.28]]
- Sequential accesses by the threads of one warp coalesce into one 128-byte cache-line read (32 threads × 4 B) [[p.34]]. The stride is the gap between the elements one thread accesses: stride = grid size gives this pattern and is faster; stride 1 puts neighbouring threads several elements apart [[pp.31–34]]

## Getting data to the GPU

- GPU memory capacity < CPU; ad-hoc PCIe transfers are expensive (PCIe 6 ×16 ≈256 GB/s vs TB/s HBM) — cache input on the GPU and process it locally [[p.36]]
- Coherent CPU+GPU superchips (Grace Hopper / Vera Rubin): one address space over NVLink-C2C (900 GB/s → 1.8 TB/s), no explicit copies, up to 1 TB unified memory on GB300; discrete systems still need explicit PCIe copies. Locality still matters — "NUMA on steroids" [[p.37]]
- Run-to-finish: data fits in GPU memory → copy once, run all kernels, copy back. Batching: data > GPU memory → split into batches, overlap transfer and compute [[p.38]]
- Numbers to keep in mind: CPU BW / interconnect / GPU BW ≈ 0.5 / 0.9–1.8 / 3.35–20 TB/s; kernel-launch and PCIe-transfer overhead ≈10s of µs; rule of thumb — get the data onto the GPU efficiently, then keep it there [[p.41]]
- Consider the GPU when the workload is compute-heavy, bandwidth-sensitive, SIMD-friendly, and fits in GPU memory, or part of it can run on the GPU while the CPU keeps working. Prefer the CPU when data is too small, non-partitionable at large sizes, not SIMD-friendly, or highly latency-sensitive [[p.42]]

## Exam-style questions

This deck has no dedicated "Exam-style questions" slide; use the four written questions in [lesson 0007](../lessons/0007-gpus.html), section 11, instead.
