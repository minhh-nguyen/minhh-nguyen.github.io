# CUDA / PMPP Resources

## Knowledge

### Primary (course material)

- [Lecture 01 — Preliminaries and Introduction](../slides/01-Programming_Massively_Parallel_Processors-Introduction.pdf)
  Motivation: Moore's law, power limits, Amdahl, CPU vs throughput-oriented architecture, bandwidth numbers.
- [Lecture 02 — The CUDA Programming Model](../slides/02-Programming_Massively_Parallel_Processors-Programming_Model.pdf)
  Kernels, built-in variables, grid/block/thread hierarchy, host/device/managed memory, RAII helper, launch configuration, OpenCL mapping.
- [Lecture 03 — Memory Spaces and Synchronization](../slides/03-Programming_Massively_Parallel_Processors-Memory_Spaces_and_Synchronization.pdf)
  Memory spaces, shared memory, `__syncthreads()`, parallel reduction, warps, divergence, coalescing, floating point.
- [Lecture 04 — Synchronization Across Blocks](../slides/04-Programming_Massively_Parallel_Processors-Synchronization_across_Blocks.pdf)
  Kernel launch as a join, grid-stride, kernel fusion, atomics and contention, streams/events, cooperative groups, graphs.
- [Lecture 05 — Scans, Sorting, and Synopsis](../slides/05-Programming_Massively_Parallel_Processors-Scans_Sorting_and_Synopsis.pdf)
  Inclusive/exclusive scan, Hillis–Steele, Blelloch, partition, stream compaction, sorting networks, merge path, bank conflicts.
- [Lecture 06 — Final Project Topics](../slides/06-Programming_Massively_Parallel_Processors-Final_Project_Topics.pdf)
  Implicit geometry, marching cubes, implicit complexes, discretization and refinement.

### Reference documentation (authoritative)

- [CUDA C++ Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/)
  The standard reference. Look up exact API semantics: atomics, memory model, streams, cooperative groups.
- [CUDA C++ Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/)
  Use for "why is it slow": coalescing, occupancy, bank conflicts, launch sizing. The "Shared Memory and Memory Banks" section backs lesson 0008 §6.
- [CUB documentation](https://nvidia.github.io/cccl/cub/)
  Block/device reduce, scan, sort primitives. Useful for cross-checking your own algorithm.
- [Thrust documentation](https://nvidia.github.io/cccl/thrust/)
  STL-like algorithms on device.

### Books

- Hwu, Kirk, El Hajj — *Programming Massively Parallel Processors*, 5th ed. (4th is fine), DOI [10.1016/C2024-0-03956-2](https://doi.org/10.1016/C2024-0-03956-2)
  Chapters 1–3 for model and memory, 6 for performance, 11–13 for scan/sort, later chapters for patterns.
- Hijma et al. — *Optimization Techniques for GPU Programming*, ACM Computing Surveys 55(11), 2023, DOI [10.1145/3570638](https://doi.org/10.1145/3570638)
  Survey of optimisation techniques; good for the profiling part of the course.

### Learning science (how the review routine is designed)

- Roediger &amp; Karpicke — *Test-Enhanced Learning*, Psychological Science 17(3), 2006, DOI [10.1111/j.1467-9280.2006.01693.x](https://doi.org/10.1111/j.1467-9280.2006.01693.x)
  Retrieval practice beats re-reading for long-term retention. Use for: why lesson 0009 asks you to write before revealing.
- Dunlosky et al. — *Improving Students' Learning With Effective Learning Techniques*, Psychological Science in the Public Interest 14(1), 2013, DOI [10.1177/1529100612453266](https://doi.org/10.1177/1529100612453266)
  Rates practice testing and distributed practice as high utility. Use for: spacing and interleaving decisions.

### Papers referenced by the slides

- Hillis &amp; Steele — *Data Parallel Algorithms*, DOI [10.1145/7902.7903](https://doi.org/10.1145/7902.7903)
  Origin of the Hillis–Steele scan.
- Higham — *The Accuracy of Floating Point Summation*, DOI [10.1137/0914050](https://doi.org/10.1137/0914050)
  Why pairwise summation has error `O(ε log n)`.
- Green et al. — *GPU merge path: a GPU merging algorithm*, DOI [10.1145/2304576.2304621](https://doi.org/10.1145/2304576.2304621)
- Ju et al. — *Adaptive grid generation for discretizing implicit complexes*, DOI [10.1145/3658215](https://doi.org/10.1145/3658215)
  The paper the final project asks you to read.
- Batcher — *Sorting networks and their applications*, DOI [10.1145/1468075.1468121](https://doi.org/10.1145/1468075.1468121)

### Online long-form

- [GPU Gems 3, ch. 39 — Parallel Prefix Sum (Scan) with CUDA](https://developer.nvidia.com/gpugems/gpugems3/part-vi-gpu-computing/chapter-39-parallel-prefix-sum-scan-cuda)
- [GPU Gems 2, ch. 46 — Improved GPU Sorting](https://developer.nvidia.com/gpugems/gpugems2/part-vi-simulation-and-numerical-algorithms/chapter-46-improved-gpu-sorting)
- [NVIDIA Technical Blog](https://developer.nvidia.com/blog) — architecture deep dives, e.g. Blackwell SM breakdown.

### C++ background

- [cppreference.com](https://cppreference.com/) — the only acceptable online C++ reference.
- [learncpp.com](https://www.learncpp.com/) — chapters 0–2, 4, 5, 10–13; templates in 11.6–11.10 and 13.13–13.15.

## Wisdom (communities)

- [NVIDIA Developer Forums — CUDA](https://forums.developer.nvidia.com/c/accelerated-computing/cuda/12)
  Answers from NVIDIA engineers; best for driver/toolkit behaviour.
- [Stack Overflow — tag `cuda`](https://stackoverflow.com/questions/tagged/cuda)
  Concrete compile/runtime errors. Check answer dates and toolkit versions.
- [r/CUDA](https://www.reddit.com/r/CUDA/)
  Useful for design opinions, not for API facts.
- Course Moodle: <https://moodle.tu-darmstadt.de/course/view.php?id=48725> — slides, exercises, forums, project group selection.
- Lichtenberg cluster documentation (HRZ) — module names, SLURM partitions, account `kurs00108`.

## Gaps

- No official course forum link beyond Moodle; the Q&amp;A uses Partici.fi per-session links that expire.
- No past exam papers available yet — will need to ask the user or the teaching assistant.
- No profiling material yet (Nsight Compute / Nsight Systems) — needed for the December profiling exercise.
