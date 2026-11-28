# Graph Report - lecture  (2026-11-28)

## Corpus Check
- 1 files · ~0 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 27 nodes · 30 edges · 5 communities
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Dependencies and CPU Parallelism
- SIMD Extensions and Compiler Support
- Branches, Masking and Intrinsics
- Memory Wall
- Vectorized Database Operations

## God Nodes (most connected - your core abstractions)
1. `SIMD` - 9 edges
2. `Vectorized Execution` - 6 edges
3. `Memory Wall` - 4 edges
4. `Lecture 5: Vectorized Execution on CPUs (FOMO)` - 3 edges
5. `Automatic Compiler Vectorization` - 3 edges
6. `Explicit Vectorization with Intrinsics` - 3 edges
7. `Vectorized Database Operations` - 3 edges
8. `Data Dependency (RAW/WAR Hazards)` - 3 edges
9. `SIMD Masking and Blending` - 3 edges
10. `Branches in Loops` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Lecture 5: Vectorized Execution on CPUs (FOMO)` --references--> `Memory Wall`  [EXTRACTED]
  Lecture_05_Vectorization.pdf → Lecture_05_Vectorization.pdf  _Bridges community 0 → community 3_
- `SIMD` --implements--> `Vectorized Execution`  [EXTRACTED]
  Lecture_05_Vectorization.pdf → Lecture_05_Vectorization.pdf  _Bridges community 0 → community 1_
- `Explicit Vectorization with Intrinsics` --implements--> `SIMD`  [EXTRACTED]
  Lecture_05_Vectorization.pdf → Lecture_05_Vectorization.pdf  _Bridges community 1 → community 2_
- `Memory Wall` --conceptually_related_to--> `SIMD`  [EXTRACTED]
  Lecture_05_Vectorization.pdf → Lecture_05_Vectorization.pdf  _Bridges community 1 → community 3_
- `Vectorized Database Operations` --references--> `SIMD`  [EXTRACTED]
  Lecture_05_Vectorization.pdf → Lecture_05_Vectorization.pdf  _Bridges community 1 → community 4_

## Hyperedges (group relationships)
- **Ways to Use SIMD Extensions** — lecture_05_vectorization_auto_vectorization, lecture_05_vectorization_compiler_hints, lecture_05_vectorization_intrinsics [EXTRACTED 1.00]

## Communities (5 total, 0 thin omitted)

### Community 0 - "Dependencies and CPU Parallelism"
Cohesion: 0.29
Nodes (7): Data Dependency (RAW/WAR Hazards), Lecture 5: Vectorized Execution on CPUs (FOMO), Loop-Carried Dependency, Out-of-Order Execution, Instruction Pipelining, Superscalar CPU, Vectorized Execution

### Community 1 - "SIMD Extensions and Compiler Support"
Cohesion: 0.29
Nodes (7): Arm NEON and SVE, Automatic Compiler Vectorization, AVX / AVX2 / AVX-512, Compiler Hints (restrict, pragma ivdep), SIMD, SISD (Scalar Execution), Streaming SIMD Extensions (SSE)

### Community 2 - "Branches, Masking and Intrinsics"
Cohesion: 0.40
Nodes (6): Branches in Loops, Explicit Vectorization with Intrinsics, Predication, SAXPY, Scatter-Gather Operations, SIMD Masking and Blending

### Community 3 - "Memory Wall"
Cohesion: 0.67
Nodes (3): CPU Cache, High Bandwidth Memory (HBM), Memory Wall

### Community 4 - "Vectorized Database Operations"
Cohesion: 0.67
Nodes (3): Rethinking SIMD Vectorization for In-Memory Databases, Vectorization vs. Compilation (Tectorwise study), Vectorized Database Operations

## Knowledge Gaps
- **13 isolated node(s):** `SISD (Scalar Execution)`, `Instruction Pipelining`, `Superscalar CPU`, `Out-of-Order Execution`, `Streaming SIMD Extensions (SSE)` (+8 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 14 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SIMD` connect `SIMD Extensions and Compiler Support` to `Dependencies and CPU Parallelism`, `Branches, Masking and Intrinsics`, `Memory Wall`, `Vectorized Database Operations`?**
  _High betweenness centrality (0.772) - this node is a cross-community bridge._
- **What connects `SISD (Scalar Execution)`, `Instruction Pipelining`, `Superscalar CPU` to the rest of the system?**
  _13 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Vectorized Execution` connect `Dependencies and CPU Parallelism` to `SIMD Extensions and Compiler Support`?**
  _High betweenness centrality (0.394) - this node is a cross-community bridge._
- **Why does `Explicit Vectorization with Intrinsics` connect `Branches, Masking and Intrinsics` to `SIMD Extensions and Compiler Support`?**
  _High betweenness centrality (0.235) - this node is a cross-community bridge._