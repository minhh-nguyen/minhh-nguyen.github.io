---
kind: page
section: Lectures
course: PMPP
lecture: 07
topic: Alternatives to CUDA
title: Lecture 07 — Alternatives to CUDA
subtitle: Four families of compute programming models beyond CUDA (language extensions, abstraction libraries, directives, compute shaders), and how to judge their performance portability.
win: You can put any GPU programming model into one of the four categories, say what each costs and buys, and judge (dis)advantages with performance portability in mind.
out: lectures/07-alternatives-to-cuda.html
---

## 1. Learning goals

| Goal | Where it is tested |
| --- | --- |
| Categorize the alternatives to CUDA | sections 3–6; quick check |
| Gain an overview of each model | the tables per section |
| Judge the (dis)advantages of each | exercises |

[[pp.2, 40]]

## 2. Why look beyond CUDA

CUDA is for NVIDIA GPUs only; NVIDIA is not the only GPU vendor, and not all manycore processors are GPUs [[p.4]].
The deck shows vendors such as Intel, AMD, Apple, Graphcore and PEZY, and the Khronos and OpenMP standards bodies [[p.4]].

```figure
Categories of compute programming models [[p.5]]
flowchart TB
  C["compute programming models"] --> L["language extensions: OpenCL, HIP, SYCL"]
  C --> A["abstraction libraries: Kokkos, RAJA, alpaka"]
  C --> D["directive-based models: OpenMP, OpenACC"]
  S["compute shaders: Vulkan, DirectX, Metal, WebGPU, Slang"]
```

### 2.1 Performance portability

| Term | Meaning |
| --- | --- |
| Portability | the code runs on multiple platforms |
| Performance portability | the code performs well on them without changes, i.e., no platform-specific tuning |

[[p.6]]

Native code allows the newest features and the best tuning; higher abstraction levels give the runtime flexibility to adapt to the hardware [[p.6]].
In practice performance portability is frequently far from ideal [[p.7]].

The slide compares speedups of five kernels (CG, EP, FT, IS, MG) written in OpenCL, OpenACC and CUDA: CUDA is highest on every kernel (up to 175.1), OpenCL comes close on most (up to 159.2), and OpenACC is far lower on several (values such as 1.1, 5.1 and 9.5) [[p.7]].

## 3. Language extensions

### 3.1 OpenCL

OpenCL is very similar to the CUDA programming model, with different naming, types and keywords [[p.9]].
Its kernel language is C-based, not C++-based: OpenCL 2.2 introduced OpenCL C++, and OpenCL 3.0 replaced it with the community-developed "C++ for OpenCL" [[p.9]].
Kernels compile with a separate compiler (clang) to the SPIR-V intermediate language; OpenCL 2.1/2.2 require SPIR-V, 3.0 removed that requirement, and NVIDIA supports only OpenCL C, no ILs [[p.9]].
There is no single-source compilation model [[p.9]].

<pre><code>kernel void saxpy(float a, global float const * x, global float * y, ulong n) {
    size_t idx = get_global_id(0);
    if (idx &lt; n) y[idx] += a * x[idx];
}</code></pre>

[[p.9]]

The kernel launch is similar to the CUDA Driver API; even the C++ API needs a long host program, and the official C API is longer still [[p.10]].
The global work size is given in number of items, not work groups, and must be a multiple of the work-group size [[p.10]].

| Should you use OpenCL? | |
| --- | --- |
| For | mature; no specialized compiler; most support for exotic platforms such as FPGAs |
| Against | started by Apple, then deprecated by Apple; NVIDIA supports only the required features, and OpenCL 3.0 makes many optional |

[[p.10]]

### 3.2 HIP

HIP is an open-source, C++-based language by AMD that targets NVIDIA (nvcc) and AMD GPUs/APUs (hipcc) [[p.11]].
It is very similar to CUDA and its runtime API: `cudaMalloc` → `hipMalloc`, `cudaMemcpy` → `hipMemcpy`, and `hipify` translates CUDA to HIP [[p.11]].
Some features are unavailable, e.g., dynamic parallelism and some intrinsics; official ROCm support varies by GPU, ROCm version and OS, and unsupported setups may still work [[p.11]].

| AMD hardware | Detail |
| --- | --- |
| Architectures | RDNA (graphics), CDNA (compute), UDNA (unreleased unified architecture) |
| Wavefronts | 64 wide (vs 32-thread warps on NVIDIA) |
| Cache | additional L3 (Infinity Cache) |
| Consequence | optimal block and grid sizes differ; code optimal on AMD may be worse on NVIDIA, and vice versa |

[[p.12]]

### 3.3 Libraries: CUDA, ROCm, HIP

CUDA and ROCm are platforms with compilers, tools and libraries; HIP libraries wrap the corresponding cuX/rocX libraries and are limited to their common functionality [[p.13]].

| Area | CUDA / ROCm / HIP |
| --- | --- |
| Parallel primitives | CUB / hipCUB; thrust / rocThrust |
| Linear algebra | cuBLAS / rocBLAS / hipBLAS; cuSPARSE / rocSPARSE / hipSPARSE; cuSOLVER / rocSOLVER / hipSOLVER; cuTENSOR / hipTensor |
| Other math | cuRAND / rocRAND / hipRAND; cuFFT / rocFFT / hipFFT |
| Multi-GPU / multi-node | NCCL / RCCL; NVSHMEM / rocSHMEM |

[[p.13]]

For CPUs there are vendor math libraries (Intel MKL, AOCL, Arm Performance Libraries) and FFTW; for SYCL, UXL generic SYCL and Codeplay portFFT; UXL oneMath wraps vendor and SYCL libraries portably [[p.14]].

### 3.4 SYCL

SYCL has a single-source compilation model in "pure" C++17 with no special keywords, but it needs a specialized compiler that compiles lambdas and functors to GPU code, so it cannot be a pure C++ library [[p.15]].
Implementations: Intel oneAPI DPC++/C++ (`icpx -fsycl`), AdaptiveCpp (`acpp`), and specialized ones such as triSYCL (FPGA, manycore DSP, MLIR), neoSYCL (vector processor) and SimSYCL (simulated hardware) [[p.15]].

| | Intel oneAPI DPC++/C++ | AdaptiveCpp |
| --- | --- | --- |
| Maturity | most mature implementation | community-driven |
| Backends | CPU, GPU; plugins for AMD, NVIDIA, Altera FPGAs | CPU (OpenMP), CUDA (nvcc, nvc++), HIP, OpenCL, generic JIT |
| Binaries | one binary per platform: portable code, not portable binaries | portable binaries; also SYCL and C++17 parallel algorithms; generic backend supports a portable CUDA dialect (PCUDA) |

[[p.16]]

## 4. Abstraction libraries

Abstraction libraries such as Kokkos and RAJA support several backends, e.g., CUDA, HIP and OpenMP [[p.18]].
They use templates and macros that may expand to CUDA/HIP keywords, so they are not pure C++ libraries and must be compiled with a CUDA or HIP compiler [[p.18]].

| Library | Key points |
| --- | --- |
| Kokkos | Linux Foundation project, part of the High-Performance Software Foundation; math kernels, debugging and profiling tools; `parallel_for` policies for dimensions, team size (block size) and scratch (shared) memory; `View` layouts (C or Fortran, padding) |
| RAJA | by the LLNL ASC program, usually with CHAI (data movement) and Umpire (memory allocation); focus on loop transformations: change iteration patterns, permute loop nests, without changing loop code |
| alpaka | relatively new, closer to CUDA than the others; one binary with several backends possible |

[[p.19]]

## 5. Directive-based models

Directive-based code starts as regular serial code, then optional pragma directives are added; it stays compilable without support [[p.21]].

| | OpenMP | OpenACC |
| --- | --- | --- |
| Since | CPU parallelization since 1997 (Fortran) / 1998 (C++); target offloading since OpenMP 4.0 (2013) | announced in 2011 |
| Style | explicit transformations; the user stays responsible for correctness | describes what is parallelizable; less verbose; needs a more sophisticated compiler |
| SAXPY directive | `#pragma omp target teams distribute parallel for map(x[0:n], y[0:n])` | `#pragma acc parallel loop copyin(x[0:n]) copy(y[0:n])` |
| Compilers | oneAPI (icpx, ifx), NVIDIA HPC SDK (nvc++, nvfortran), ROCm LLVM (clang, flang), GNU | NVIDIA HPC SDK, GNU |

[[pp.21–22]]

## 6. Compute shaders

Compute programming models focus on compute only; compute shaders extend graphics APIs with compute, which integrates compute into graphics pipelines [[p.26]].
Uses: compute-based culling and LOD, custom microtriangle rasterization (UE5 Nanite), ray tracing without hardware or driver support, non-gameplay physics (leaves, grass, particles) [[p.26]].
Using them for non-graphics compute resembles using vertex and pixel shaders for compute in 2003 (lecture 02) [[p.26]].

| Compute shaders for pure compute | |
| --- | --- |
| Advantages | one binary for GPUs of all vendors; no vendor-specific debuggers or profilers needed; vendor tools still available for tuning |
| Disadvantages | no non-GPU accelerators; complex setup; APIs and tools often OS-specific; advanced vendor tool features behind NDAs; no ecosystem of compute libraries; graphics paradigms (buffers, surfaces, textures instead of pointers; uniforms and binding locations instead of kernel arguments) |

[[p.27]]

| API | What it is | For | Against |
| --- | --- | --- | --- |
| Vulkan | explicit, low-level, cross-platform; Khronos royalty-free standard; native Android API since 2025; shaders as SPIR-V | one SPIR-V binary on NVIDIA, AMD, Intel and mobile; fine control of allocation, queues, sync; headless use; extensions for pointers and double precision | not on Apple; huge boilerplate; steep learning curve; varying extensions need fallbacks |
| DirectX (Direct3D 12) | Microsoft's proprietary low-level API for Windows and Xbox; HLSL → DXIL, SPIR-V from Shader Model 7 | mature drivers; GPU work graphs; fine control; good Windows tooling (PIX) | boilerplate; complexity; Windows and Xbox only, little use in HPC or servers |
| Metal | Apple's proprietary API on all Apple OSes; Metal Shading Language (C++-like); Metal Performance Shaders | first-class access on Apple; unified memory; Xcode tools | Apple-only; needs MSL or a transpiler |
| WebGPU | cross-platform, web-first, with native implementations (wgpu, webgpu.h); W3C candidate recommendation draft; WGSL only | runs in browsers everywhere; validation and sandboxing; good for teaching and prototyping | young ecosystem; less low-level tuning; lowest-common-denominator features; 77% availability (January 2026) |

[[pp.28–36]]

DirectX GPU work graphs are a GPU-driven dataflow model: nodes enqueue other nodes, so irregular, data-dependent work needs no CPU dispatch loop; SpMV with work graphs is up to 7x faster than rocSPARSE [[p.31]].
Work graphs give on-GPU dataflow like dynamic parallelism, which HIP and SYCL lack [[p.32]].

### 6.1 Shader languages and Slang

```figure
Shader languages and their compilers [[p.37]]
flowchart LR
  HLSL -->|DXC| DXIL
  HLSL -->|"DXC, glslang"| SPIRV["SPIR-V"]
  GLSL -->|glslang| SPIRV
  WGSL -->|Naga| SPIRV
  WGSL -->|Naga| HLSL
  HLSL -->|"DXC + Metal Shader Converter"| MSL
  WGSL -->|Naga| MSL
  SPIRV -->|Naga| WGSL
  SPIRV -->|"SPIRV-Cross"| MSL
```

Vulkan and DirectX accept binary SPIR-V and/or DXIL; Metal and WebGPU accept only text MSL or WGSL [[p.37]].
Most shading languages allow very little abstraction or modularization; one language and toolchain would be better than separate HLSL/MSL/WGSL variants [[p.37]].

Slang is an HLSL-compatible Khronos-standard shading language with modules, generics, interfaces, reflection, specialization and capabilities; it cross-compiles to SPIR-V or DXIL, MSL or WGSL, and C++ or CUDA host code [[p.38]].
Slang supports automatic differentiation: forward mode for few inputs and many outputs, backward mode for many inputs and few outputs, plus user-defined derivatives [[p.39]].
SlangPy (`pip install slangpy`) gets started in under 10 lines instead of 1000 or more, with NumPy and PyTorch integration [[p.39]].

## 7. Exercises

```exam
Compare | Place OpenCL, HIP, SYCL, Kokkos, OpenMP and Vulkan in the four categories, and name one advantage of each [[pp.5–36]].
Explain | Why is portable code not the same as performance-portable code? Use the speedup table [[pp.6–7]].
Argue | Should a team porting a CUDA code base to AMD GPUs choose HIP or SYCL [[pp.11–16]]?
Argue | When would you use a compute shader API instead of a compute programming model [[pp.26–27]]?
```

## 8. Quick check

```mcq
Q: Which category does OpenACC belong to?
- Directive-based models
- Language extensions
- Compute shaders
A: 1
Why: OpenMP and OpenACC add pragma directives to serial code [[pp.21–22]].

Q: What does performance portability require?
- Good performance on several platforms without platform-specific changes
- That the code compiles on several platforms
- The newest vendor features
A: 1
Why: Code should perform well without changes, i.e., no platform-specific tuning [[p.6]].

Q: How wide is an AMD wavefront?
- 64
- 32
- 16
A: 1
Why: Wavefronts are 64 wide, so optimal block and grid sizes differ from NVIDIA [[p.12]].

Q: Which tool translates CUDA code to HIP?
- hipify
- hipcc
- Naga
A: 1
Why: hipify can translate CUDA → HIP [[p.11]].

Q: Why can SYCL not be a pure C++ library?
- Its lambdas and functors must be compiled to GPU code by a specialized compiler
- It uses special keywords
- It has no C++17 support
A: 1
Why: SYCL is pure C++17 without keywords, but needs a compiler that turns lambdas into GPU code [[p.15]].

Q: Which API is unavailable on Apple devices?
- Vulkan
- Metal
- WebGPU
A: 1
Why: Vulkan's disadvantages include that it is unavailable on Apple devices [[p.29]].

Q: Which shader input does WebGPU accept?
- Text WGSL only
- Binary SPIR-V
- DXIL
A: 1
Why: WebGPU uses WGSL and supports no SPIR-V or other intermediate representations [[p.35]].
```

## 9. Further reading

Slides: Lecture 07 Alternatives to CUDA, pp.1–41.
