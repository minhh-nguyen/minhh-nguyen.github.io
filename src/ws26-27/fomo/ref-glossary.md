---
kind: page
section: Reference
course: FOMO
lecture: 01–07
topic: Glossary
title: Glossary
subtitle: Every keyword of lessons 0001–0007 with its definition and slide, grouped by lecture.
out: reference/glossary.html
---

## 1. Lecture 01 · Storage

| Term | Definition |
| --- | --- |
| memory hierarchy (Registers → L1/L2/L3 → DRAM → SSD/HDD) | Each level down is bigger, slower and cheaper: 1 cycle, ~4, ~10, ~30–60, then DRAM ~60 ns, then storage at µs–ms [[L01 p.6]]. |
| software-managed (DRAM ↔ storage) | Hardware moves data into the caches for you. Moving data between DRAM and storage is done by software: the OS or your program [[L01 p.8]]. |
| seek time (1–20 ms) | Time for the arm to move the head to the right track [[L01 p.20]]. |
| rotational delay (0–10 ms) | Waiting for the block you want to spin under the head [[L01 p.20]]. |
| transfer time (<1 ms / 4 KB) | The time to actually read or write the block's bytes [[L01 p.20]]. |
| sequential vs random access (n·(a+t) vs a+n·t) | `n random = n·(a + t)`, but `n sequential = a + n·t` [[L01 p.21]]. |
| channels (internal parallelism) | An SSD is many flash chips behind a controller, connected in parallel channels. Latency is 10–100s of µs, bandwidth several GB/s [[L01 p.22]]. |
| erase-before-write | Flash cannot be overwritten in place. The erase unit is bigger than the write unit [[L01 p.23]]. |
| garbage collection (GC) | To free a block, the SSD copies the pages that are still valid somewhere else, then erases the block [[L01 p.23]]. |
| write amplification (physical ÷ logical, ≥1) | Data physically written divided by data logically written, always at least 1 [[L01 p.23]]. |
| FTL (flash translation layer) | Firmware in the SSD that maps logical addresses to physical ones. It hides GC and wear leveling from the host [[L01 p.24]]. |
| ZNS (zoned namespaces) | The device is split into zones. Each zone is written sequentially and reset (erased) before it is rewritten [[L01 p.38]]. |
| IOPS | I/O operations per second. An HDD manages ~100–200; an NVMe SSD hundreds of thousands to millions [[L01 p.27]]. |
| NVMe queue pair (SQ + CQ, doorbell) | A submission queue (SQ) plus a completion queue (CQ) in host memory, rung with a doorbell register. NVMe allows 64 K queues x 64 K commands, typically one queue pair per core, so no locks are needed. The old AHCI/SATA interface had 1 queue x 32 [[L01 pp.27, 29]]. |
| Little's Law (L = λ·W) | Queue depth = IOPS x latency. Slide example: 1 M IOPS x 10 µs = 10 [[L01 p.30]]. |
| io_uring / libaio / SPDK (kernel bypass) | A syscall and an interrupt cost about as much as a ~10 µs device access. Two ways out: an async kernel API (io_uring with user-space buffers, or libaio), or bypassing the kernel entirely (SPDK: user-space driver, no file system) [[L01 pp.31–32]]. |

## 2. Lecture 02 · Memory and Caches

| Term | Definition |
| --- | --- |
| SRAM (static RAM) | Each bit is a flip-flop made of several transistors. It keeps its value as long as the chip has power [[L02 pp.6, 8]]. |
| DRAM (dynamic RAM) | Each bit is a capacitor with 1 transistor. The charge leaks, so DRAM needs periodic refresh; an access selects the row first, then the column [[L02 pp.6, 8, 12]]. |
| HBM (high bandwidth memory) | DRAM stacked in 3D on the same package as the processor, with very wide buses and an access unit of more than 512 bits [[L02 p.16]]. |
| virtual memory | Each process sees its own contiguous address space as if nothing else were running. When you allocate memory, no physical memory is touched until the first access [[L02 pp.19–20]]. |
| MMU / page table | The MMU (memory management unit, in the CPU hardware) works with the OS to translate addresses one page at a time. The page table is itself stored in memory [[L02 p.19]]. |
| TLB (translation lookaside buffer) | A small associative cache of recent page-table entries, 1000s of entries, usually in several levels. On a TLB miss the CPU has to walk the page table with extra memory reads [[L02 pp.20–21]]. |
| huge pages (2 MB / 1 GB) | Pages much larger than the default 4 KB, so one TLB entry covers far more memory. They are also physically contiguous, which DMA needs [[L02 p.21]]. |
| temporal locality | Data used recently is likely to be used again soon. Example: `sum` in a loop, or the loop's own instructions [[L02 pp.23–24]]. |
| spatial locality | Data at nearby addresses tends to be used close together in time. Example: `array[i]`, `array[i+1]` [[L02 pp.23–24]]. |
| cache line (64 B) | The unit the cache loads and evicts. Lines are always moved whole, and DRAM is efficient at moving whole blocks like this [[L02 p.29]]. |
| write-back vs write-through | Write-through sends each write to the next level immediately. Write-back only marks the line dirty and writes it out when it is evicted. CPU caches use write-back; a dirty line is written to DRAM when it leaves the LLC [[L02 pp.25, 29, 31]]. |
| replacement policy / inclusivity / coloring | When the cache is full, a policy picks which line to evict; in an inclusive cache, the lower levels usually also hold the data of the higher ones [[L02 p.25]]. Many addresses map to the same one or few cache slots, so when those addresses are used together they evict each other; laying out data to avoid that is called cache coloring [[L02 p.30]]. |
| hardware prefetching | The hardware loads data before you ask for it. Next-line: a miss on `a` fetches `a+1`. Stream: misses on `a, a+1` fetch `a+2, a+3`. Stride: misses on `a, a+20` fetch `a+40, a+60` [[L02 p.27]]. |
| pointer chasing | Following `node->next`: the next address is only known after the current load finishes [[L02 pp.27, 34]]. |
| MESI / snooping | Each cache line is tagged Modified, Exclusive, Shared or Invalid. Before reading or writing, a core broadcasts its intention over the interconnect, and the line's state changes both locally and in the other cores' caches. Real CPUs use more states (MOESI, MESIF) [[L02 p.33]]. |
| working set vs LLC | The working set is the data a program touches repeatedly. If it is larger than the last-level cache, most accesses go to DRAM [[L02 p.34]]. |

## 3. Lecture 03 · NUMA and Chiplets

| Term | Definition |
| --- | --- |
| Moore's law | The number of transistors on a chip doubles roughly every two years [[L03 p.4]]. |
| Dennard scaling | As transistors shrink, their power density stays constant, so power grows only with chip area [[L03 p.4]]. |
| implicit vs explicit parallelism (vertical vs horizontal) | Implicit (vertical): instruction/data parallelism and SMT inside one core, done by the hardware, an "(almost) free lunch". Explicit (horizontal): multicore, multi-socket and distributed systems, where "you must work hard to exploit it" [[L03 pp.6–9]]. |
| SMT (simultaneous multithreading) | Several hardware threads share the execution cycles of one core [[L03 p.6]]. |
| NUMA (non-uniform memory access) | In a multi-socket machine, each CPU has its own local DRAM. Reaching the other socket's DRAM is slower [[L03 p.10]]. |
| directory-based coherence | A directory records which caches hold each line. It can be centralised or distributed, and it costs extra hardware and latency. It is used across NUMA regions and for CXL devices, because PCIe on its own is not cache-coherent [[L03 p.12]]. |
| 1:2 latency, 2:1–3:1 bandwidth | Communication latency: same core <5 ns, same socket ~80 ns, other socket ~160 ns, about 1:2 local to remote. Bandwidth: local 60–90 GB/s vs remote 20–30 GB/s, about 2:1 to 3:1 [[L03 pp.14–15]]. |
| first-touch allocation | Linux places a physical page on the NUMA node of the thread that touches it first; by default, processes are scheduled on any CPU and can move [[L03 p.16]]. |
| chiplet (die, tile, CCD) | A modular silicon block with a defined interface. Several chiplets are packaged together and look like one CPU. AMD Zen popularised it in 2017; Intel, Apple (an Ultra is 2 Max chips) and Arm vendors now do the same [[L03 p.19]]. |
| yield | The fraction of manufactured dies that work. It falls exponentially with die size, and a single defect can make a whole monolithic die unusable; dies are also limited to ~800–850 mm² [[L03 p.19]]. |
| I/O die / mixed process nodes | The compute dies use the newest, expensive process node. I/O, memory controllers and analog parts use an older, cheaper node [[L03 pp.19, 24]]. |
| 2D · 2.5D · 3D packaging | 2D: an MCM on a substrate, with SerDes links such as AMD Infinity Fabric (~100+ GB/s per link). 2.5D: a silicon bridge between dies (Intel EMIB). 3D: dies stacked on top of each other (Foveros, V-Cache) [[L03 p.20]]. |
| "shared" LLC | A datasheet's "64 MB shared L3" is really the sum of the per-chiplet L3s, e.g. 2 x 32 MB. A thread has 32 MB near and 32 MB far, and the far part costs ~2x [[L03 p.21]]. |
| sub-NUMA (chiplet-scale NUMA, SNC) | The NUMA effects seen between sockets reappear inside one socket. AMD can report each L3 as a NUMA node, and Intel SNC (Sapphire Rapids) reports each die cluster as its own node. Cross-die coherence uses a directory with a home node per line, and a cross-die line transfer costs >2x on-die [[L03 pp.22–23]]. |
| 3D V-Cache | An SRAM die bonded on top of a compute chiplet, which grows its L3 from 32 to 96 MB or more [[L03 p.25]]. |
| topology-aware placement | Discover the topology (`lscpu`, `hwloc`); keep each thread and its data on the same CCD (L3 domain); shard data structures and buffer pools per chiplet; replace one global spinlock with hierarchical or combining locks; measure coherence traffic with `perf c2c` [[L03 p.26]]. |

## 4. Lecture 04 · Code Execution on a CPU

| Term | Definition |
| --- | --- |
| instruction stages (fetch · decode · execute · mem · write) | An instruction is fetched from the cache, decoded into an operation and its inputs, executed, reads memory if needed, and writes its result back to registers [[L04 p.4]]. |
| subscalar CPU (no implicit parallelism) | The CPU runs one instruction at a time, so each instruction takes all five stages before the next one starts [[L04 pp.5–6]]. |
| pipelining (overlapping stages) | Different instructions are in different stages at the same time: while one executes, the next decodes and a third is fetched [[L04 p.7]]. |
| superscalar CPU (n-way) | The core issues several instructions in the same cycle, e.g. 4 per cycle on a 4-way superscalar CPU [[L04 p.8]]. |
| out-of-order execution (OoO) | The core executes an instruction as soon as its input data is available, not strictly in program order [[L04 p.9]]. |
| data dependency (r4 ← r1 + r5 needs r1) | An instruction that reads a register written by an earlier one must wait for it; an independent instruction such as r6 ← r7 * r8 may run in parallel or even first [[L04 p.9]]. |
| Hyper-Threading (SMT) | Modern CPUs build Hyper-Threading on superscalar and OoO execution to keep the core's resources busy [[L04 pp.8–9]]. |
| branch penalty (wasted pipeline slots) | A jump is only resolved in its execute stage; without prediction, the instructions fetched behind it are thrown away and the target is fetched late [[L04 p.11]]. |
| branch prediction unit (BPU) | Hardware that guesses whether the branch at an address is taken and, if so, the target address; CPUs use different logic for loops, jumps and IFs [[L04 p.13]]. |
| last-time predictor (1-bit BHT) | A one-bit Branch History Table entry per branch predicts the branch's last outcome and is updated after each execution [[L04 p.13]]. |
| branch-free code (trade compute for branches) | Rewrite an if into arithmetic that always runs, e.g. m += mdelta instead of if (month changed) m++ [[L04 p.14]]. |
| internal accelerators (FPU · SIMD · AES-NI · NPU) | CPUs contain specialised units for heavy workloads: floating-point units, vector (SIMD) instructions, crypto instructions such as Intel AES-NI, and NPUs for tensor operations [[L04 p.15]]. |
| CISC vs RISC (x86 vs Arm) | CISC instructions are complex (micro-code), take variable time and save memory; RISC instructions take predictable time and need more memory, which is no longer an issue [[L04 p.16]]. |
| RISC-V (RV32I / RV64I + M A F D C V) | An open, royalty-free RISC ISA with a minimal integer base (no mul/div) and optional extensions; profiles like RVA23 fix standard combinations [[L04 p.18]]. |
| ISA vs micro-architecture (what vs how) | The ISA is the instruction set; the micro-architecture is how a chip implements it, from tiny controllers to wide superscalar OoO cores [[L04 p.18]]. |
| Arm server CPUs (NVIDIA Grace) | Grace has 72 Arm Neoverse V2 cores and up to 480 GB LPDDR5X; a Superchip couples two chips (144 cores) via NVLink-C2C at 900 GB/s [[L04 p.19]]. |

## 5. Lecture 05 · Vectorized Execution on CPUs

| Term | Definition |
| --- | --- |
| SIMD (single instruction, multiple data) | A vectorized instruction applies one operation to a vector of data items at once; a scalar (SISD) instruction handles one item [[L05 pp.4–5]]. |
| SSE (128-bit registers) | Intel's Streaming SIMD Extensions (1999) use 128-bit registers that hold four 32-bit values, and one operation works on all four [[L05 p.14]]. |
| AVX2 / AVX-512 (16 × 256-bit / 32 × 512-bit) | AVX2 has 16 vector registers of 256 bits; AVX-512 has 32 of 512 bits [[L05 p.15]]. |
| NEON / SVE (Arm SIMD) | Arm's SIMD extensions are NEON and the Scalable Vector Extension; x86 has MMX, SSE and AVX [[L05 p.13]]. |
| auto-vectorization (choice 1) | The compiler finds loops whose body it can rewrite as vector operations, such as c[i] = a[i] + b[i] [[L05 pp.18–19]]. |
| pointer aliasing (X, Y, Z may overlap) | If pointers might point to the same address, the compiler must assume the additions happen one after the other and will not vectorize [[L05 p.20]]. |
| restrict (compiler hint) | The restrict keyword tells the compiler that the arrays are distinct memory locations [[L05 p.22]]. |
| pragma ivdep (compiler hint) | Tells the compiler to ignore loop dependencies for the vectors in the loop [[L05 p.23]]. |
| intrinsics (explicit vectorization) | Functions such as _mm256_load_ps and _mm256_mul_ps let you load SIMD registers and run vector instructions yourself [[L05 pp.24, 26]]. |
| data dependency (RAW · WAR) | A step is vectorizable only if it consists of independent steps that can run in parallel without data hazards such as read-after-write and write-after-read [[L05 p.30]]. |
| loop-carried dependency (sum = sum + X[i]·Y[i]) | Each iteration needs the sum from the previous one, so the dot product cannot be vectorized directly; fix it with independent partial sums, then reduce them to one value [[L05 pp.38–40]]. |
| remainder loop (n not divisible by width) | Run the vector loop up to split_point = n − (n % 4) and finish the rest with a scalar loop that runs fewer than 4 times [[L05 pp.41–43]]. |
| sparse SAXPY (X[K[i]] = a·X[K[i]] + Y[M[i]]) | The indices come from arrays K and M, so two iterations might write the same element of X [[L05 pp.33–34]]. |
| predication (masks · blend) | Replace a branch inside the loop by computing a 0/1 condition and using it arithmetically, e.g. X[i] = ((X[i] < 50) + 1) * X[i] [[L05 p.47]]. |
| columnar scan (filter → bit vector) | Scanning and filtering a column with a simple comparison is a good match for SIMD: scan the column, produce a bit vector [[L05 p.28]]. |
| memory wall (FLOP/byte) | Peak SIMD throughput is only reached if the data is in cache; otherwise the computational intensity (FLOP per byte) must exceed what DRAM bandwidth can deliver [[L05 p.52]]. |

## 6. Lecture 06 · Concurrency and Parallelism on CPUs

| Term | Definition |
| --- | --- |
| parallelism taxonomy (ILP · SIMD · threads · NUMA · distributed) | Each level is extracted by someone different (hardware, compiler, programmer, OS, frameworks), coordinated differently (registers, masks, locks, messages) and bounded by something different (dependencies, memory wall, Amdahl, remote latency, network) [[L06 p.5]]. |
| coordination cost (grows with granularity) | Coordinating gets more expensive the coarser the level, from registers inside a core to messages between machines [[L06 p.6]]. |
| Amdahl's law (Speedup = 1 / ((1 − p) + p/s)) | With p the parallelized fraction and s the parallelism factor, T_new = T(1 − p) + T·p/s [[L06 p.8]]. |
| redesign the data movement (read less · overlap · cache) | Read only the needed bytes (columnar, projection pushdown), overlap I/O with compute so T = max(T_io, T_scan), and keep the data cached [[L06 p.17]]. |
| processes vs threads (shared address space) | A process has one or more threads; threads share the memory address space and switch with less overhead [[L06 p.20]]. |
| context switch (dispatch cost) | The OS may switch a core to another thread when a process exits, a thread blocks on I/O or a semaphore, a thread is created, or an interrupt occurs [[L06 p.21]]. |
| system call cost (orders of magnitude) | Processes use system calls for I/O and OS features; a system call costs orders of magnitude more than a function call [[L06 p.22]]. |
| IPC (messages · shared memory) | Processes synchronize through message protocols or a shared memory region; threads of one process share memory and can read and write the same variables [[L06 p.25]]. |
| what we can assume (cache-line atomicity · dependent order) | Loads and stores are atomic at cache-line level and dependent instructions stay ordered; everything else can interleave in unexpected ways because of OoO execution and compiler reordering [[L06 p.27]]. |
| semaphore / mutex (software, sleeping) | Locks provided by software or the OS; a waiting thread typically sleeps until it may proceed [[L06 p.28]]. |
| hardware atomics and fences (CAS · fetch-and-add · spinning) | Compare-and-swap, fetch-and-add and atomic logical operations come from hardware; waiters typically spin. Fences ensure an instruction does not pass earlier loads [[L06 p.28]]. |
| futex (fast userspace mutex) | Try the lock in user space with test-and-set; only if that fails, ask the kernel to queue the thread; on unlock, ask the kernel to wake a waiter [[L06 p.31]]. |
| reader/writer lock (shared reads, exclusive writes) | Readers access concurrently; writers get exclusive access, e.g. many balance queries vs few money transfers [[L06 p.33]]. |
| copy-on-write (lockless reads) | With one level of indirection, readers read without locks; a writer copies the data, modifies the copy, then atomically swaps the pointer in the parent [[L06 p.34]]. |
| dataflow / pipeline pattern (stages + FIFO buffers) | Split the work into stages, each parallel or sequential, and pass batches through circular FIFO buffers; used for PCIe devices, disks and networking [[L06 p.35]]. |
| NUMA and synchronization (latency vs bandwidth) | Locking is latency-sensitive, so lock-heavy code suffers on NUMA; pipelines send batches, which is bandwidth-sensitive [[L06 p.38]]. |

## 7. Lecture 07 · GPU Architecture and Execution

| Term | Definition |
| --- | --- |
| accelerators (GPUs/TPUs/FPGAs) (throughput over latency) | Multi-core CPU scaling is slowing, so datacenters add accelerators that trade latency for throughput; GPUs have grown from discrete cards into rack-scale systems [[L07 p.2]]. |
| GPGPU (general-purpose GPU) | The graphics pipeline was redesigned into a unified, general-purpose execution model: CPU-inspired, but tuned for throughput, not latency [[L07 p.6]]. |
| CPU vs GPU, by the numbers (~100 cores vs ~20,000 cores) | CPUs have tens to about 100 cores and ≈0.5 TB/s of DDR memory; GPUs have 10,000–30,000+ cores and 3.35–20 TB/s of HBM [[L07 p.10]]. |
| lockstep thread batches (SIMT) (all threads, same instruction) | GPU threads are scheduled in batches (grid/block/warp); for now, all threads in a batch run the same code — "a very wide SIMD" [[L07 p.11]]. |
| Streaming Multiprocessor (SM) (scalar cores + Tensor Cores) | A GPU is built from many SMs, each with private local/scratchpad memory and many lightweight cores plus Tensor Cores for matrix ops [[L07 pp.7, 16]]. |
| grid / block / warp (32 threads per warp) | Grid = all threads a kernel launches; block = threads scheduled together on one SM; warp = the smallest physically scheduled unit, always 32 threads [[L07 p.19]]. |
| CUDA / ROCm / Triton (GPU programming APIs) | CUDA is NVIDIA's de-facto standard, tuned to NVIDIA internals; ROCm/HIP is AMD's maturing open alternative; Triton is a Python-embedded DSL that is the default GPU backend of `torch.compile` across vendors [[L07 pp.17–18]]. |
| blockDim / blockIdx / threadIdx (a thread's address in the grid) | blockDim = threads per block, blockIdx = which block, threadIdx = the thread's index inside its own block; together they give a thread's global id [[L07 p.20]]. |
| branch divergence (threads take different paths) | If even one thread in a warp enters a branch, all 32 threads "execute" it; a warp whose threads disagree runs its paths sequentially instead of in parallel [[L07 p.23]]. |
| fine-grained warp scheduling (interleave instead of lockstep) | From Volta onward, the scheduler can pick and interleave subsets of a warp's threads instead of running the whole warp in strict lockstep [[L07 p.25]]. |
| latency hiding with warps (enough warps per block) | Scheduling a warp instruction costs 4 cycles; register-dependency latency is ≈24 cycles; a global memory access is ≈400 cycles. While one warp stalls, another warp can run [[L07 p.28]]. |
| memory coalescing / stride (sequential beats strided) | If the 32 threads of a warp access sequential, aligned addresses (stride 1), the accesses coalesce into one 128-byte cache-line read; a large stride needs one read per thread instead [[L07 p.34]]. |
| PCIe bottleneck (256 GB/s vs TB/s HBM) | The PCIe bus (≈256 GB/s on PCIe 6) is far slower than GPU HBM, so ad-hoc transfers are expensive; the fix is to cache data on the GPU and process it locally [[L07 p.36]]. |
| coherent CPU+GPU superchips (one address space, no explicit copies) | Superchips such as Grace Hopper / Vera Rubin put CPU and GPU on one coherent NVLink-C2C fabric (900 GB/s → 1.8 TB/s), so both can access DDR and HBM without explicit copies [[L07 p.37]]. |
| run-to-finish vs batching (does the data fit in GPU memory?) | If the input fits in GPU memory: copy once, run all kernels, copy the result back (run-to-finish). If it does not fit: split into batches and overlap transfer with compute [[L07 p.38]]. |
