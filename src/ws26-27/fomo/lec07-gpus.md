---
kind: page
section: Lectures
course: FOMO
lecture: 07
topic: GPUs
title: Lecture 07 — GPUs
subtitle: GPGPU architecture, inside a streaming multiprocessor, the CUDA execution model, warps and latency hiding, memory access patterns, and getting data to the GPU.
win: You can draw a GPGPU and one SM, map grid, block, warp and thread to an array index, compute how many warps hide a latency, pick the stride that coalesces, and decide whether a workload is worth offloading. This is the base of lessons 0007 and 0010.
out: lectures/07-gpus.html
---

## 1. Learning goals

The lecture has four parts: GPGPU architectures, execution in a GPU, memory access in GPUs, and data transfer to the GPU [[p.4]].

| Goal | Where it is tested |
| --- | --- |
| Explain why accelerators enter datacenters | lesson 0007, section 1 |
| Draw the GPGPU memory hierarchy and one SM | lesson 0007, section 1; quick check below |
| Map grid, block, warp and thread to an array index | lesson 0007, sections 2–3 |
| Compute warps needed for latency hiding | lesson 0007, calculations |
| Choose access patterns that coalesce | lesson 0007, section 4 |
| Decide run-to-finish vs batching, and when to offload | lesson 0007, section 5 |

## 2. Why GPUs

The trend is new compute architectures: multi-core, multi-socket, big.LITTLE, GPU/APUs, TPUs, FPGAs and ASICs [[p.2]].
Multi-core scaling may be at its end; accelerators (GPUs, TPUs, FPGAs) are the alternative to improve performance [[p.2]].
GPUs turned from discrete accelerators into rack-scale systems [[p.2]].
AI is changing the hardware in datacenters: in NVIDIA's revenue breakdown up to Q4 FY25, the data-center segment grows to the largest by far [[p.3]].
Beyond AI, modern GPUs have plenty of on-device memory (HBM) and fast interconnects; the lack of these two used to limit their usefulness for Big Data [[p.3]].

## 3. GPGPU architectures

### 3.1 From graphics pipeline to GPGPU

The original GPU design was based on the graphics pipeline and was not flexible enough [[p.6]].
General-purpose GPUs (GPGPUs) target the general-purpose workloads of CPUs with a unified execution model [[p.6]].
Their design is inspired by CPUs, but focuses on throughput, not latency [[p.6]].

```figure
CPU vs GPGPU: few large cores with big control and cache, against many small cores [[p.6]]
flowchart LR
  subgraph CPU["CPU: latency"]
    direction TB
    C1["Control (large)"] --- C2["4 ALUs"] --- C3["Cache (large)"]
  end
  subgraph GPU["GPGPU: throughput"]
    direction TB
    G1["many rows of small cores"] --- G2["each row: tiny control + tiny cache"]
  end
```


### 3.2 A typical GPGPU architecture

A GPU has multiple GPU processors, the streaming multiprocessors (SMs) [[p.7]].

| Level | What it is | Bandwidth on the slide |
| --- | --- | --- |
| Registers | per SM | — |
| L1 cache and local memory | per SM; local memory is a scratchpad of a few KBs, private and not coherent | — |
| Shared L2 cache | one for all SMs; shared and coherent | — |
| Global memory | GPU memory: less capacity than the CPU's, but high bandwidth | ~200–700 GB/s from L2 |
| Host memory | CPU memory, reached over the interconnect | ~16 GB/s (PCIe), ~80 GB/s (NVLink) |

[[p.7]]

The narrow link is the one to CPU memory: limited bandwidth to host memory [[p.7]].

```figure
A typical GPGPU architecture [[p.7]]
flowchart TB
  subgraph SMs["Streaming multiprocessors (SMs)"]
    direction LR
    SM1["SM: registers, L1 cache, local memory"]
    SM2["SM: registers, L1 cache, local memory"]
    SM3["SM: registers, L1 cache, local memory"]
  end
  L2["Shared L2 cache: shared, coherent"]
  GM["Global memory: less capacity than CPU, high BW"]
  HM["Host memory (CPU)"]
  SMs <--> L2
  L2 <-->|"~200–700 GB/s"| GM
  GM <-->|"~16 GB/s PCIe, ~80 GB/s NVLink"| HM
```

The bandwidths on this figure are an older generation; the numbers for current GPUs are in the next table [[pp.7–8]].

### 3.3 NVIDIA GPUs since 2017

| GPU | Arch. | SMs | CUDA cores | HBM memory | Mem. BW |
| --- | --- | --- | --- | --- | --- |
| V100 (2017) | Volta | 80 | 5,120 | 16/32 GB HBM2 | 0.9 TB/s |
| A100 (2020) | Ampere | 108 | 6,912 | 40/80 GB HBM2e | ~2 TB/s |
| H100 (2022) | Hopper | 132 | 16,896 | 80 GB HBM3 | 3.35 TB/s |
| B200/GB300 (2024–) | Blackwell | 144–160 | 18,432–20,480 | 192–288 GB HBM3e | 8 TB/s |

[[p.8]]

AMD now produces GPUs with similar specs [[p.8]].
Per-GPU power consumption keeps increasing: 300 W (V100) → 400 W (A100) → 700 W (H100) → 1,400 W (GB300) → ~2,500 W (AMD MI450X) [[p.8]].

### 3.4 Multi-GPU and NVLink

| Link | Bandwidth |
| --- | --- |
| NVLink 4 (Hopper), one link | 50 GB/s, bidirectional |
| Hopper GPU, 18 NVLink links | 900 GB/s per GPU (1,800 GB/s for Blackwell) |
| NVLink 6 (Rubin) | 3.6 TB/s per GPU; 72 GPUs in one all-to-all rack fabric, ~260 TB/s aggregate |
| UALink 1.0 (2025), open alternative | 200 Gbit/s per lane, up to 1,024 accelerators per pod |

[[p.9]]

With NVLink 6 the rack behaves like one big GPU [[p.9]].
NVLink is mainly for GPU↔GPU; CPU↔GPU goes over NVLink-C2C [[p.9]].
UALink is backed by AMD, Intel, AWS, Google, Meta and Microsoft; its 2.0 spec came in April 2026 [[p.9]].

### 3.5 CPU vs GPU

| | CPU | GPU |
| --- | --- | --- |
| Cores | ≈10–100s | ≈10,000–30,000s (20,480 on GB300) |
| Memory bandwidth | ≈0.5 TB/s (DDR per socket) | ≈3.35–20 TB/s (HBM) |
| Memory capacity | 0.5–8 TB | 0.1–0.4 TB per GPU (20–30 TB per rack) |

[[p.10]]

The memory bandwidth gap is now ≈7–40x in favor of the GPU, which makes GPU-resident processing even more attractive [[p.10]].
But the execution models of GPUs and CPUs are very different [[p.10]].

| CPU execution model | GPU execution model |
| --- | --- |
| relatively heavyweight threads, 1–5 µs to schedule | lightweight threads, no OS involvement, < 20 ns to schedule |
| each thread executed and managed by the OS explicitly | threads scheduled in batches (grid, blocks, warps) |
| each thread can run different code | for now, all threads in a batch run the same code: think of a very wide SIMD |

[[p.11]]

The deck then asks: what was the idea of SIMD [[p.12]]?

## 4. Inside a streaming multiprocessor

The SMs are the "multiple GPU processors" of the architecture figure; each has its own registers, L1 cache and local memory [[p.14]].

### 4.1 The V100 SM

The slide shows one quarter of a Tesla V100 SM [[p.15]]:

| Part of one quarter | What it does |
| --- | --- |
| L0 instruction cache | holds the instructions of this quarter |
| Warp scheduler (32 thread/clk) | picks a warp to run |
| Dispatch unit (32 thread/clk) | sends the warp's instruction to the units |
| Register file, 16,384 x 32-bit | the registers of the threads on this quarter |
| FP64, INT, FP32 units | scalar cores |
| 2 Tensor Cores | matrix operations |
| LD/ST units | loads and stores |
| SFU | special function unit |

[[p.15]]

```figure
One quarter of a V100 SM (the SM has four) [[p.15]]
flowchart TB
  L0["L0 instruction cache"] --> WS["Warp scheduler, 32 thread/clk"] --> DU["Dispatch unit, 32 thread/clk"] --> RF["Register file 16,384 × 32-bit"]
  RF --> FP64["8 FP64"]
  RF --> INT["16 INT32"]
  RF --> FP32["16 FP32"]
  RF --> TC["2 Tensor Cores: D = A×B + C"]
  RF --> LDST["8 LD/ST"]
  RF --> SFU["1 SFU"]
```


The whole SM has 64 cores for scalar operations, each doing an FP64, FP32 and INT32 op simultaneously [[p.15]].
80 SMs per GPU give 5,120 cores in total [[p.15]].
Each SM has 8 Tensor Cores for matrix operations [[p.15]]:

```math
D = (A × B) + C
```

[[p.15]]

### 4.2 The SM in 2026

The SM basics are unchanged: many lightweight cores, and each SM has 4 warp schedulers (Volta through Blackwell), each issuing one warp instruction per cycle [[p.16]].
A modern SM = scalar INT/FP cores + Tensor Cores (matrix engines) + SFUs [[p.16]].
Tensor Cores now dominate AI workloads: a quarter of the V100 SM then, the majority of FLOPs today [[p.16]].

| Precision ladder |
| --- |
| FP64 → FP32/TF32 → BF16/FP16 → FP8 → FP4 (NVFP4/MXFP4) |

[[p.16]]

For data systems this means quantization also reaches non-AI kernels: numeric data types and compression [[p.16]].

## 5. Programming GPUs

| Before AI | Today (2026) |
| --- | --- |
| OpenCL: the industry standard; compiles for CPU, GPU, DSP, (FPGA); supported by various GPUs | OpenCL: still exists for embedded/FPGA targets, but largely stagnant for GPGPU |
| CUDA: for NVIDIA devices, tuned to NVIDIA internals; widely used because NVIDIA dominates | CUDA: the de-facto standard, tuned to NVIDIA internals |
| | ROCm/HIP (AMD): open stack, matured rapidly; PyTorch, vLLM, SGLang officially supported |
| | Triton: Python-embedded DSL, tile-level programming; default GPU backend of torch.compile; NVIDIA, AMD and TPU backends |
| | SYCL/oneAPI: single-source C++ for heterogeneous hardware, including FPGAs |

[[pp.17–18]]

With Triton, many new custom kernels are no longer written in CUDA C++ [[p.18]].
The following slides use CUDA terminology [[p.17]].

## 6. Execution in a GPU

### 6.1 Grid, block, warp

| Unit | Meaning |
| --- | --- |
| Grid | the bulk of threads launched on a device by a kernel |
| Block | a group of threads executed together on one SM (e.g., 512 threads) |
| Warp | the smallest physically scheduled unit of threads, always 32 threads; not explicitly declared |

[[p.19]]

```figure
Grid, block, warp [[pp.19–22]]
flowchart LR
  K["Kernel launch"] --> G["Grid: all threads of the kernel"]
  G --> B["Block: e.g. 512 threads, runs on one SM"]
  B --> W["Warp: 32 threads, scheduled by hardware"]
  W --> T["Thread: one index"]
```


Ideally the total number of threads equals the problem size:

```math
#blocks × #threads per block ≥ problem size
```

[[p.19]]

### 6.2 Logical execution model

A kernel is a function that is executed by parallel threads in a grid [[p.20]].

<pre><code>__global__ void vectorAdd(const float* A, const float* B, float* C, int N) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx &lt; N) {
        C[idx] = A[idx] + B[idx];
    }
}

vectorAdd&lt;&lt;&lt;blocksPerGrid, threadsPerBlock&gt;&gt;&gt;(d_A, d_B, d_C, N);</code></pre>

[[p.20]]

| Name | Meaning |
| --- | --- |
| First launch parameter | number of blocks in the grid (e.g., 4) |
| Second launch parameter | number of threads in each block (e.g., 256) |
| `blockDim` | number of threads per block in each dimension (e.g., 256) |
| `blockIdx` | index of the block in the grid (e.g., 0, 1, 2, 3 for 4 blocks) |
| `threadIdx` | index of the thread inside its block: 0, 1, … |

[[p.20]]

Example: N = 1024, blockDim = 256, 4 blocks (blockIdx = 0, 1, 2, 3) [[p.21]].
Thread 0 in block 0 accesses element 0, thread 1 in block 0 accesses element 1 [[p.21]].
For thread 0 in block 1 the slide writes element 257; the formula `idx = blockIdx.x * blockDim.x + threadIdx.x` gives 1 x 256 + 0 = 256 [[pp.20–21]].

### 6.3 Scheduling

All threads in a block are scheduled to run on one SM [[p.22]].
More than one block can be scheduled per SM, depending on the number of threads in the block and its resource demands [[p.22]].
Each cycle, one or more warps of a block that has active threads are advanced on the SM [[p.22]].
A Volta SM can advance 2 warps per cycle; Blackwell can advance 4 [[p.22]].

### 6.4 Warps and branching

Within a warp, all threads execute the same instructions, even if not needed [[p.23]].
If one thread enters a branch, all threads have to "execute" it: this is branch divergence [[p.23]].
All 32 threads take one code path, so branching threads are effectively executed sequentially [[p.23]].

<pre><code>if (threadIdx.x &lt; 4) { A; B; } else { X; Y; }
Z;</code></pre>

[[pp.24–25]]

| Architecture | What happens with the code above |
| --- | --- |
| Pre-Volta: lock-step execution | the warp diverges: `A; B;` run while the other threads do nothing, then `X; Y;`, then the warp reconverges for `Z;` |
| Volta and newer: fine-grained warp scheduling | the scheduler picks subsets of threads and interleaves them: `A;`, `X;`, `B;`, `Y;`, `Z;` … with no reconvergence point |

[[pp.24–25]]

```figure
Pre-Volta lock-step: the warp runs both paths, then reconverges [[p.24]]
flowchart LR
  I["if (threadIdx.x < 4)"] --> D(["diverge"])
  D --> AB["A; B; threads 0–3, the rest idle"]
  AB --> XY["X; Y; threads 4–31, the rest idle"]
  XY --> R(["reconverge"]) --> Z["Z; all 32 threads"]
```


All 32 threads of a warp execute in parallel [[p.24]].
The deck asks what the benefits of fine-grained scheduling are [[p.25]].

```figure
Volta and newer: the scheduler interleaves subsets of the warp [[p.25]]
flowchart LR
  D(["diverge"]) --> A["A; (0–3)"] --> X["X; (4–31)"] --> B["B; (0–3)"] --> Y["Y; (4–31)"] --> Z1["Z; (0–3)"] --> Z2["Z; (4–31)"]
```


## 7. Memory access in GPUs

### 7.1 Warps and latency hiding

The high latency of global memory causes stalls in GPUs [[p.27]].
A CPU core is a low-latency processor: it runs threads T1, T2, T3, T4 one after another, with a context switch between them [[p.27]].
A GPU SM is a high-throughput processor: warps W1–W4 overlap, and while one waits for data another is processed [[p.27]].
Idea: the GPU has many outstanding warps so that one warp runs while another stalls [[p.27]].

```figure
Latency hiding: a CPU core switches threads, an SM keeps many warps in flight [[p.27]]
flowchart TB
  subgraph CPU["CPU core: low-latency processor"]
    direction LR
    T1["T1 runs"] --> S1(["context switch"]) --> T2["T2 runs"] --> S2(["context switch"]) --> T3["T3 runs"]
  end
  subgraph SM["GPU SM: high-throughput processor"]
    direction LR
    W1["W1 waits for data"] -.-> W2["W2 processes"] -.-> W3["W3 processes"] -.-> W4["W4 ready"]
  end
```


```math
warps per block = ceil(threadsPerBlock / 32)
```

[[p.27]]

| Event | Cost | Warps to hide it |
| --- | --- | --- |
| Scheduling one warp instruction | 4 cycles | — |
| Register load / read-write latency | 24 cycles | 24/4 = 6 warps |
| Global (off-chip) memory access | ≈400 cycles | 400/4 = 100 warps |
| Memory access every 8th instruction | — | 100/8 ≈ 12.5 warps |

[[p.28]]

The number of warps can only be influenced implicitly, by the number of threads per block [[p.28]].
In a compute-intensive read-modify-write kernel run as 1 block on a V100, compute rises with the number of warps and peaks with more than 16 warps per block [[p.29]].
The V100 SM has 4 warp schedulers; with too few warps there are not enough to hide memory latency [[p.29]].

### 7.2 Memory access per thread

Launching too many threads can reduce occupancy or even exceed the hardware limit, so the problem size is often larger than the number of threads in the grid [[p.30]].
Idea: one thread accesses more than one element in a loop [[p.30]].

<pre><code>__global__ void vectorAddGridStride(const float* A, const float* B, float* C, int N) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    int stride = blockDim.x * gridDim.x;
    for (int i = idx; i &lt; N; i += stride) {
        C[i] = A[i] + B[i];
    }
}</code></pre>

[[p.30]]

Example: 1,024 threads (32 threads per block = blockDim, 32 blocks = gridDim), and an array of N = 1,000,000 elements [[p.30]].
Each thread handles i = idx, idx + 1024, idx + 2048, … [[p.30]].
The stride (here 1,024) is the gap in memory between consecutive elements that one thread accesses [[p.30]].

```figure
Grid-stride loop: 1,024 threads cover N = 1,000,000 elements [[p.30]]
flowchart LR
  T["thread idx"] --> E0["element idx"] --> E1["idx + 1024"] --> E2["idx + 2048"] --> E3["… while i < N"]
```


### 7.3 Which stride is better?

Example: table_length 1024, grid_size 256 [[pp.31–33]].

| Stride | Thread 0 accesses | Thread 1 accesses |
| --- | --- | --- |
| 1 | 0, 1, 2, 3 | 4, 5, 6, 7 |
| grid_size | 0, 256, 512, 768 | 1, 257, 513, 769 |

[[pp.31–33]]

Memory access patterns are one of the most important concerns in GPUs [[p.34]].
Performance is best if the "in-flight" accesses, the parallel accesses of the threads in one warp, are sequential [[p.34]].
Sequential accesses can be coalesced into one 128-byte read, the GPU cache line size [[p.34]].
Example: 32 threads in a warp each access 4 bytes (a float) sequentially = 128 bytes, so 1 memory access is enough if memory is aligned [[p.34]].

| Variant in the benchmark | Run time at the largest table |
| --- | --- |
| original, grid_stride | lowest, ≈0.57 ms |
| stride 1, 4 iterations per thread | ≈0.9 ms |
| stride 1, 8 iterations per thread | highest, ≈2.1 ms |

[[p.34]]

```figure
Run time vs table_length (largest table ≈ 2^22) [[p.34]]
xychart-beta
  x-axis ["original", "grid_stride", "stride 1, loop 4", "stride 1, loop 8"]
  y-axis "run time (ms)" 0 --> 2.5
  bar [0.57, 0.57, 0.9, 2.1]
```


Stride = grid_size is the better choice: in each step, neighbouring threads of a warp read neighbouring elements [[p.34]].

## 8. Data transfer to the GPU

### 8.1 Limits

GPU memory capacity is smaller than CPU memory, so not all data fits: process hot data GPU-resident [[p.36]].
Ad-hoc data transfers are expensive: PCIe is slower than HBM (256 GB/s for PCIe 6 x16 vs TB/s) [[p.36]].
But PCIe speed is now comparable to the memory speed of a CPU core [[p.36]].
Instead, cache input data in GPU memory and process it locally as much as possible [[p.36]].

### 8.2 Coherent CPU+GPU superchips

Grace Hopper and Vera Rubin superchips put an Arm CPU and a GPU on one coherent NVLink-C2C fabric [[p.37]].
C2C bandwidth is 900 GB/s (GH200) → 1.8 TB/s (VR200), 7–14x PCIe Gen5/6 [[p.37]].
CPU and GPU share one physical/virtual address space, so their threads access DDR and HBM concurrently without explicit copies [[p.37]].
GB300 has up to 1 TB of unified memory (288 GB HBM + DDR) [[p.37]].

| Memory model | How data moves |
| --- | --- |
| Discrete (classic) | explicit copies over PCIe; cache data on the GPU |
| Coherent | unified memory, no explicit data movement; locality still matters (HBM vs DDR bandwidth asymmetry, "like NUMA on steroids") |

[[p.37]]

### 8.3 Data sizes and execution model

| Data size | Model |
| --- | --- |
| GPU-resident (< GPU memory) | run-to-finish: copy the complete input (if not yet on the GPU), execute all kernels, copy the output back; limited by the size of GPU global memory |
| In host memory (> GPU memory) | batching: split the data into batches and run the kernel on each batch, which needs multiple runs and copies between CPU and GPU |

[[p.38]]

Batching needs overlap of data transfer and compute [[p.38]].

### 8.4 SAXPY: CPU vs GPU

SAXPY computes `Y[i] = a*X[i] + Y[i]` [[p.39]].

| Version | How it works |
| --- | --- |
| CPU, not vectorised | a plain loop over i |
| CPU vectorised | AVX intrinsics: `_mm256_loadu_ps`, `_mm256_fmadd_ps`, `_mm256_storeu_ps`, 8 floats per step |
| GPU (CUDA) | `tid = blockIdx.x * blockDim.x + threadIdx.x`; each thread with tid < n computes one element |

[[p.39]]

The kernel's comment: for 1000-element vectors, call it with at least 2 blocks of 512 threads [[p.39]].
Kernel arguments are in constant memory and can be accessed and cached on every SM [[p.39]].

```figure
SAXPY in three versions [[p.39]]
flowchart LR
  A["CPU scalar: for i: X[i] = a*X[i] + Y[i]"] --> B["CPU AVX: 8 floats per step with _mm256_fmadd_ps"] --> C["GPU: one thread per element, tid = blockIdx.x*blockDim.x + threadIdx.x"]
```


Both CPU variants are still single-threaded [[p.40]].
CPU SIMD is ~5x faster than scalar CPU at small sizes and ~2.5x at large ones [[p.40]].
The GPU kernel alone is fastest, but this version has no overlap of transfer and compute, so end-to-end it is about as slow as the scalar CPU [[p.40]].

### 8.5 Numbers to have in mind

| Number | Value |
| --- | --- |
| CPU memory / interconnect / GPU memory bandwidth | 0.5 / 0.9–1.8 / 3.35–20 TB/s (C2C for coherent systems) |
| PCIe 5 / PCIe 6 (bidirectional) | 63 GB/s / 256 GB/s |
| Kernel call overhead (ad hoc) / PCIe transfer latency | ≅ 10s of µs |

[[p.41]]

Bandwidth: if the data is in CPU memory, processing bandwidth is limited by the interconnect, unless the system is coherent; then LPDDR bandwidth is the ceiling [[p.41]].
Latency: if the CPU work does not take much longer than the copy, kernel and synchronization overhead, offloading gains nothing [[p.41]].
Rule of thumb: get the data onto the GPU efficiently and keep it there [[p.41]].

### 8.6 Rules of thumb

| Consider a GPU when | A GPU might not be ideal when |
| --- | --- |
| the workload is compute-heavy, bandwidth-sensitive, and intermediate data fits in GPU memory | data is too small and the work is not compute-heavy |
| the workload is already compute-bound on the CPU and SIMD-friendly | (intermediate) data is very large and the work cannot be partitioned |
| part of the work can be offloaded while the CPU continues | compute is not SIMD-friendly (heterogeneous operations, fine-grained synchronization) |
| | the workload is highly latency-sensitive |

[[p.42]]

The cost of offloading has decreased with coherent interconnects [[p.42]].

## 9. Exercises

The deck has no exam slide; these questions follow its discussion points.

```exam
Explain | What was the idea of SIMD, and how does the GPU execution model extend it [[pp.11–12]]?
Explain | Draw one quarter of a V100 SM and say what each unit does [[p.15]].
Explain | What are the benefits of fine-grained warp scheduling over lock-step execution [[pp.24–25]]?
Compare | Which stride is better, 1 or the grid size, and why [[pp.31–34]]?
Argue | Why does the end-to-end GPU SAXPY barely beat the CPU, and what would fix it [[pp.38, 40]]?
Argue | Does a coherent superchip remove the need to think about data placement [[p.37]]?
```

## 10. Quick check

```mcq
Q: How many warps hide a 400-cycle memory latency if one warp instruction takes 4 cycles?
- 100
- 6
- 32
A: 1
Why: 400 / 4 = 100 [[p.28]].

Q: What is the local memory of an SM in the typical GPGPU architecture?
- A scratchpad of a few KBs, private and not coherent
- A shared, coherent cache for all SMs
- The HBM global memory
A: 1
Why: Local memory is a few-KB scratchpad private to its SM; the L2 is the shared, coherent level [[p.7]].

Q: How many warp schedulers does one SM have from Volta to Blackwell?
- 4
- 1
- 32
A: 1
Why: Each SM has 4 warp schedulers, each issuing one warp instruction per cycle [[p.16]].

Q: What does a V100 Tensor Core compute?
- D = (A × B) + C on matrices
- One scalar FP64 add
- Special functions such as sine
A: 1
Why: Tensor Cores do matrix operations D = (A × B) + C [[p.15]].

Q: With blockDim = 256, which element does thread 3 of block 2 access in vectorAdd?
- 515
- 259
- 768
A: 1
Why: idx = blockIdx.x * blockDim.x + threadIdx.x = 2 × 256 + 3 = 515 [[p.20]].

Q: How many warps does a block of 100 threads have?
- 4
- 3
- 100
A: 1
Why: ceil(100 / 32) = 4 [[p.27]].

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

## 11. Further reading

Slides: Lecture 07 GPUs, pp.1–43. Practice: lesson 0007 and practice lesson 0010. Reference: numbers to know, glossary, slide checklist.
