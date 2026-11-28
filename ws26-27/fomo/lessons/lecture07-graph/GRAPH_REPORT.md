# Graph Report - lecture  (2026-11-28)

## Corpus Check
- 1 files · ~0 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 36 nodes · 45 edges · 7 communities (5 shown, 2 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Offloading and Data Transfer
- CUDA and GPU Programming APIs
- Streaming Multiprocessor and Memory
- Interconnects and Superchips
- GPGPU and Memory Access
- Warps and Branch Divergence
- Other GPU APIs

## God Nodes (most connected - your core abstractions)
1. `PCIe Data Transfer Bottleneck` - 6 edges
2. `Lecture 7: GPUs` - 5 edges
3. `Streaming Multiprocessor (SM)` - 5 edges
4. `Warp` - 5 edges
5. `GPU Memory Hierarchy` - 4 edges
6. `High Bandwidth Memory` - 4 edges
7. `General-Purpose GPU (GPGPU)` - 3 edges
8. `NVIDIA GPU Architectures (Volta, Ampere, Hopper, Blackwell)` - 3 edges
9. `NVLink` - 3 edges
10. `GPU Execution Model` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Lecture 7: GPUs` --references--> `GPU Execution Model`  [EXTRACTED]
  Lecture_07_GPUs.pdf → Lecture_07_GPUs.pdf  _Bridges community 4 → community 0_
- `Streaming Multiprocessor (SM)` --conceptually_related_to--> `General-Purpose GPU (GPGPU)`  [EXTRACTED]
  Lecture_07_GPUs.pdf → Lecture_07_GPUs.pdf  _Bridges community 4 → community 2_
- `NVIDIA GPU Architectures (Volta, Ampere, Hopper, Blackwell)` --conceptually_related_to--> `Streaming Multiprocessor (SM)`  [EXTRACTED]
  Lecture_07_GPUs.pdf → Lecture_07_GPUs.pdf  _Bridges community 2 → community 3_
- `Warp Scheduling` --conceptually_related_to--> `Streaming Multiprocessor (SM)`  [EXTRACTED]
  Lecture_07_GPUs.pdf → Lecture_07_GPUs.pdf  _Bridges community 2 → community 5_
- `High Bandwidth Memory` --conceptually_related_to--> `GPU Memory Hierarchy`  [EXTRACTED]
  Lecture_07_GPUs.pdf → Lecture_07_GPUs.pdf  _Bridges community 2 → community 0_

## Hyperedges (group relationships)
- **CUDA Execution Model** — lecture_07_gpus_kernel, lecture_07_gpus_grid_block_warp, lecture_07_gpus_warp, lecture_07_gpus_warp_scheduling, lecture_07_gpus_streaming_multiprocessor [EXTRACTED 1.00]
- **CPU-GPU Data Movement Strategies** — lecture_07_gpus_pcie_transfer, lecture_07_gpus_run_to_finish, lecture_07_gpus_batched_execution, lecture_07_gpus_transfer_compute_overlap, lecture_07_gpus_coherent_superchip [INFERRED 0.85]

## Communities (7 total, 2 thin omitted)

### Community 0 - "Offloading and Data Transfer"
Cohesion: 0.29
Nodes (5): Batched Execution Model, CPU vs. GPU, GPU Execution Model, High Bandwidth Memory, SIMD

### Community 1 - "CUDA and GPU Programming APIs"
Cohesion: 0.33
Nodes (6): CUDA, CUDA Grid and Block Hierarchy, CUDA Kernel, ROCm/HIP, SAXPY CPU vs. GPU Comparison, Triton

### Community 2 - "Streaming Multiprocessor and Memory"
Cohesion: 0.33
Nodes (5): GPU Memory Hierarchy, Low-Precision Number Formats (Quantization), Run-to-Finish Model, Streaming Multiprocessor (SM), Tensor Cores

### Community 3 - "Interconnects and Superchips"
Cohesion: 0.40
Nodes (4): NUMA, NVIDIA GPU Architectures (Volta, Ampere, Hopper, Blackwell), NVLink, UALink

### Community 5 - "Warps and Branch Divergence"
Cohesion: 0.67
Nodes (3): Fine-Grained Warp Scheduling (Volta and newer), Warp, Warp Scheduling

## Knowledge Gaps
- **8 isolated node(s):** `UALink`, `Low-Precision Number Formats (Quantization)`, `OpenCL`, `ROCm/HIP`, `Triton` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 9 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PCIe Data Transfer Bottleneck` connect `Offloading and Data Transfer` to `CUDA and GPU Programming APIs`, `Interconnects and Superchips`, `GPGPU and Memory Access`?**
  _High betweenness centrality (0.299) - this node is a cross-community bridge._
- **What connects `UALink`, `Low-Precision Number Formats (Quantization)`, `OpenCL` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Streaming Multiprocessor (SM)` connect `Streaming Multiprocessor and Memory` to `Interconnects and Superchips`, `GPGPU and Memory Access`, `Warps and Branch Divergence`?**
  _High betweenness centrality (0.238) - this node is a cross-community bridge._
- **Why does `Warp` connect `Warps and Branch Divergence` to `CUDA and GPU Programming APIs`, `Streaming Multiprocessor and Memory`, `GPGPU and Memory Access`?**
  _High betweenness centrality (0.194) - this node is a cross-community bridge._