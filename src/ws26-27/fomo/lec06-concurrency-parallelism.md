---
kind: page
section: Lectures
course: FOMO
lecture: 06
topic: Concurrency and parallelism on CPUs
title: Lecture 06 — Concurrency and Parallelism on CPUs
subtitle: The parallelism taxonomy, Amdahl's law, OS costs, synchronization and locks, and the patterns data systems use.
win: You can place a mechanism in the taxonomy with its cost, compute Amdahl speedups, explain why moving fewer bytes beats adding cores, choose a lock, and size a pipeline. This is the base of lessons 0006 and 0010.
out: lectures/06-concurrency-parallelism.html
---

## 1. Learning goals

The week covers the parallelism taxonomy, Amdahl's law, OS concepts, synchronization of threads and processes, and parallel processing patterns [[p.4]].

| Goal | Where it is tested |
| --- | --- |
| Place a mechanism in the taxonomy | lesson 0006, section 1 |
| Compute Amdahl speedups | exam question 5 [[p.40]] |
| Explain the cost of syscalls and context switches | lesson 0006, section 2 |
| Choose a synchronization mechanism | lesson 0006, sections 3–4 |
| Size a software pipeline | exam question 4 [[p.40]] |

## 2. A taxonomy of parallelism

| Level | Mechanism | Extracted by | Coordinated via | Bounded by |
| --- | --- | --- | --- | --- |
| Instruction-level | pipelining, superscalar, OoO | hardware | register dependencies | data hazards, branches |
| SIMD | AVX/SSE | compiler, intrinsics | predication, masks | dependencies, memory wall |
| Thread-level | threads on 10s of cores | programmer | locks, atomics, messages | Amdahl's law, sync overhead |
| Thread-level across NUMA | threads across sockets | programmer + OS topology | same locks + coherence traffic | remote memory latency |
| Distributed | processes on many machines | programmer + frameworks | message passing | network, failures, consistency |

[[p.5]]

| Coordination | Cost |
| --- | --- |
| ILP, reorder buffer | 0 cycles |
| SIMD, same register | 0 cycles |
| Uncontended lock (futex, user space) | ~20 ns |
| Cross-socket cache line (NUMA) | ~100–300 ns |
| Contended lock / context switch | ~1–10 µs |
| Network RPC | ~50–1000 µs |

[[p.6]]

The cost of coordination grows like the memory/storage pyramid [[p.6]].

## 3. Amdahl's law

```math
T_new = T·(1 − p) + T·p/s        Speedup = 1 / ((1 − p) + p/s)
```

s = parallelism factor; p = fraction of the application parallelized [[p.8]].
More cores are not a solution in themselves: increase the parallel portion by changing the algorithm or reducing data movement [[p.9]].

### 3.1 The disk example

Read 1 000 pages of 4 KB from an SSD at 1 GB/s, then find the maximum age over 64 B tuples, on 32 cores at 2 GHz [[p.10]].

| Design | Runtime | Speedup |
| --- | --- | --- |
| Naive, 1 core | I/O 4.00 ms + scan 0.16 ms | 1 |
| Naive, 32 cores | I/O 4.00 ms | 1.04 |
| Columnar, 1 core | I/O 0.25 ms + scan 0.16 ms | 10.1 |
| Columnar, 32 cores | I/O 0.25 ms | 16.3 |

[[p.18]]

Read less (columnar layout, projection pushdown: 4 B of each 64 B tuple, I/O drops 16x), overlap I/O with compute (pays off only after bytes are reduced), and keep the 4 MB cached [[p.17]].
Amdahl tells you that you are stuck; workload analysis tells you why; the fix is architectural — move fewer bytes, not more cores [[p.18]].

## 4. OS concepts

Processes have one or more threads; applications can add user-space threads (co-routines) mapped onto OS threads [[p.20]].
Multi-threading shares one address space and costs less per context switch, but one thread crash can crash the whole process, and the design cannot scale across machines [[p.20]].
A multi-threaded application is not necessarily parallel, and a single thread can have parallelism inside [[p.20]].

The OS may switch a core on process exit, on blocking I/O or semaphores, on thread creation, and on I/O or clock interrupts [[p.21]].
Scheduling decisions take CPU time; a context switch flushes the pipeline, loads registers, may flush the TLB and loses cache locality; Linux balances this with CFS and EEVDF [[p.21]].
System calls are orders of magnitude more expensive than function calls and are not getting faster, partly because of CPU security patches [[pp.22–23]].

## 5. Synchronization

Processes synchronize by messages or shared memory regions (IPC); threads share one address space [[p.25]].
In the example, T1 spins on `done` while T2 updates `sum` then sets `done`; T1 can still read a stale `sum` [[p.26]].
A thread can assume cache-line atomicity of loads and stores and ordering of dependent instructions; concurrent code may otherwise be interleaved in unexpected ways by OoO execution and the compiler [[p.27]].

| Provided by | Mechanisms | Waiting |
| --- | --- | --- |
| Software / OS | semaphores, mutexes | sleeping |
| Hardware | compare-and-swap, fetch-and-add, atomic logical ops | spinning |
| Hardware | fences | order loads before later instructions |

[[p.28]]

### 5.1 Choosing a lock

Under contention, simple test-and-set spinning degrades most as threads increase, while the OS `std::mutex` and ParkingLot stay lowest [[p.29]].
On TPC-C (OLTP) the lock choice matters; on TPC-H (OLAP), where writes are very rare, all methods perform the same [[p.30]].
The futex is built on the observation that most locks are uncontended: try test-and-set in user space, call the kernel only to wait or to wake a waiter; it reaches up to 100s of thousands of ops/s [[p.31]].

## 6. Parallel processing patterns

- **Reader/writer**: writers get exclusive access, readers share — e.g. many balance queries, few transfers [[p.33]].
- **Copy-on-write**: readers read without locks; writers copy, modify and atomically swap the pointer — but a reader cannot tell freshness from the pointer alone if it ends up equal to an old one [[p.34]].
- **Dataflow / pipeline**: stages connected by FIFO circular buffers, usually in batches; code locality per stage; also used for PCIe devices, disks and networking [[p.35]].

Pipeline stages should be sized for equal throughput, because the slowest stage sets the speed; the useful parallelism can vary a lot per stage [[p.37]].
On NUMA, lock-heavy code suffers because synchronization is latency-sensitive; pipelines send batches, which is bandwidth-sensitive; for compute-heavy apps, more threads outweigh the sync cost [[p.38]].

## 7. Exercises

The deck's exam-style questions [[p.40]]:

```exam
Explain | What do a loop-carried dependency and a branching instruction have in common, from the view of a superscalar, pipelined processor?
Argue | True or false: compiler hints, used correctly, express the same level of detail as intrinsics.
Argue | Can `for x in 0..n: for y in 0..16: sum[y] += A[x*16+y]` be vectorized? Why or why not?
Argue | A software pipeline with one thread per stage needs no synchronization between threads. Why or why not?
Transfer | Redo the disk + parallel compute example with your own numbers.
```

## 8. Quick check

```mcq
Q: A program is 90% parallel. What is the speedup limit with unlimited cores?
- 10x
- 90x
- 9x
A: 1
Why: 1 / (1 − 0.9) = 10 [[p.8]].

Q: Why does 32-core parallelism barely help the naive disk example?
- The 4 ms of I/O is serial and dominates
- The scan has a branch
- The SSD has no queues
A: 1
Why: Naive 32 cores give a speedup of only 1.04 [[p.18]].

Q: Which mechanism typically spins instead of sleeping?
- Compare-and-swap
- Semaphore
- Mutex
A: 1
Why: Hardware atomics spin; OS semaphores and mutexes sleep [[p.28]].
```

## 9. Further reading

Slides: Lecture 06 Concurrency and Parallelism, printed pp.1–40. Practice: lesson 0006 and practice lesson 0010. Reference: numbers to know, glossary, slide checklist.
