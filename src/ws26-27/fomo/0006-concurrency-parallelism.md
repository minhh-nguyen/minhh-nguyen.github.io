---
kind: lesson
course: FOMO
lecture: 06
topic: Concurrency and Parallelism on CPUs
deck: Concurrency
lesson: 0006
title: Concurrency and parallelism, in 16 keywords
subtitle: Learn what limits parallel speedup, what synchronization costs, and which lock or pattern fits a workload.
win: You can solve the disk + 32-core example on Concurrency pp.10–18 with Amdahl's law, explain why more cores give only 1.04×, and say which redesign gives 16×.
minutes: 40
cheat: l06-concurrency-parallelism.html
next: 0007-gpus.html
next_title: GPUs
---

Page numbers are the numbers printed on the slides (from slide 17 on, they differ from the PDF page).

## 1 · Levels of parallelism and Amdahl's law

```keywords
taxonomy | parallelism taxonomy | ILP · SIMD · threads · NUMA · distributed | Each level is extracted by someone different (hardware, compiler, programmer, OS, frameworks), coordinated differently (registers, masks, locks, messages) and bounded by something different (dependencies, memory wall, Amdahl, remote latency, network) [[p.5]]. | It tells you who controls the parallelism and what will limit it [[p.39]].
coord | coordination cost | grows with granularity | Coordinating gets more expensive the coarser the level, from registers inside a core to messages between machines [[p.6]]. | The picture mirrors the memory/storage pyramid [[p.6]].
amdahl | Amdahl's law | Speedup = 1 / ((1 − p) + p/s) | With p the parallelized fraction and s the parallelism factor, T_new = T(1 − p) + T·p/s [[p.8]]. | The serial part caps the speedup: with 95% parallel, no number of cores gives more than 20× [[p.9]].
redesign | redesign the data movement | read less · overlap · cache | Read only the needed bytes (columnar, projection pushdown), overlap I/O with compute so T = max(T_io, T_scan), and keep the data cached [[p.17]]. | "The fix is architectural (move fewer bytes), not more cores" [[p.18]].
```

```mcq
Q: In Amdahl's law, what does p stand for?
- The number of processors
- The fraction of the application that is parallelized
- The parallel speedup achieved
A: 2
Why: s is the parallelism factor, p the parallelized fraction [[p.8]].

Q: In the parallelism taxonomy, who extracts SIMD parallelism?
- The hardware, transparently
- The compiler or intrinsics
- The OS scheduler
A: 2
Why: Instruction-level parallelism is extracted by hardware; SIMD by the compiler or intrinsics [[p.5]].

Q: What bounds distributed parallelism, according to the taxonomy?
- Register dependencies
- Network bandwidth and latency, failures and consistency
- The memory wall only
A: 2
Why: Distributed processes are bounded by network bandwidth and latency, failures and consistency [[p.5]].

Q: Amdahl's law says more cores alone do not help. What do the slides suggest instead?
- Increase the parallel portion, e.g. change the algorithm or reduce data movement
- Raise the clock frequency
- Use more context switches
A: 1
Why: Using more cores is not a solution in itself; increase the parallel portion by changing the algorithm or moving less data [[p.9]].
```

```mcq
Q: A program is 90% parallel. Roughly what speedup does it reach with thousands of cores?
- About 90×
- About 10×
- About 1 000×
A: 2
Why: As s grows, Speedup → 1 / (1 − p) = 1 / 0.1 = 10; the 90% curve flattens at 10 [[pp.8–9]].
```

## 2 · OS concepts

```keywords
thread | processes vs threads | shared address space | A process has one or more threads; threads share the memory address space and switch with less overhead [[p.20]]. | But one crashing thread can take down the whole process (e.g. a DBMS), and a multi-threaded design does not scale across machines [[p.20]].
ctx | context switch | dispatch cost | The OS may switch a core to another thread when a process exits, a thread blocks on I/O or a semaphore, a thread is created, or an interrupt occurs [[p.21]]. | A switch flushes the pipeline and loads registers, may flush the TLB and loses cache locality; scheduling time is not processing time [[p.21]].
syscall | system call cost | orders of magnitude | Processes use system calls for I/O and OS features; a system call costs orders of magnitude more than a function call [[p.22]]. | They are not getting faster over time, partly because of CPU security patches [[p.23]].
```

```mcq
Q: Which of these is NOT listed as a cost of a context switch?
- Flushing the CPU pipeline
- Possibly flushing the TLB
- Rewriting the page table to disk
A: 3
Why: The listed costs are pipeline flush, loading register state, possibly flushing the TLB and losing cache locality [[p.21]].

Q: Which event forces the OS to reschedule a core?
- A thread blocks on I/O or a semaphore
- A thread reads from L1
- A SIMD instruction finishes
A: 1
Why: Process exit and a thread blocking on I/O or a semaphore are the two "must" cases [[p.21]].

Q: Why are system calls not necessarily getting faster over time?
- Security patches of CPUs added cost
- Disks got slower
- Function calls replaced them
A: 1
Why: System calls are orders of magnitude more expensive than function calls and are not getting faster because of CPU security patches [[p.23]].
```

```mcq
Q: What is a disadvantage of building a DBMS as one multi-threaded process?
- Threads cannot share memory
- A single thread crash can crash the whole process
- Context switches become more expensive
A: 2
Why: Threads share one address space, so one crash may kill the process [[p.20]].
```

## 3 · Synchronization basics

```keywords
ipc | IPC | messages · shared memory | Processes synchronize through message protocols or a shared memory region; threads of one process share memory and can read and write the same variables [[p.25]]. | Shared variables are exactly what makes synchronization necessary [[p.26]].
guarantee | what we can assume | cache-line atomicity · dependent order | Loads and stores are atomic at cache-line level and dependent instructions stay ordered; everything else can interleave in unexpected ways because of OoO execution and compiler reordering [[p.27]]. | A flag-and-sum handoff between two threads is not safe without extra synchronization [[pp.26–27]].
sleeplock | semaphore / mutex | software, sleeping | Locks provided by software or the OS; a waiting thread typically sleeps until it may proceed [[p.28]]. | Sleeping costs a system call and a context switch, but frees the core.
atomics | hardware atomics and fences | CAS · fetch-and-add · spinning | Compare-and-swap, fetch-and-add and atomic logical operations come from hardware; waiters typically spin. Fences ensure an instruction does not pass earlier loads [[p.28]]. | Spinning burns CPU but reacts fast when the wait is short.
```

```mcq
Q: T1 waits in `while (done==0)` while T2 does `sum = sum + 1; done = 1`. Why can T1 still read a stale sum?
- Stores are not atomic even within one cache line
- Independent instructions may be reordered by the CPU or compiler
- T1 and T2 run in different address spaces
A: 2
Why: Only dependent instructions keep their order; OoO execution and compiler reordering can interleave the rest [[pp.26–27]].

Q: How can multiple processes (not threads) synchronize?
- Only through shared variables in one address space
- Through messages or a shared memory region (IPC)
- They cannot synchronize
A: 2
Why: Processes use a message protocol or a shared memory region (IPC); threads share one address space [[p.25]].

Q: Which mechanism is provided by hardware rather than by the OS?
- Semaphore
- Mutex
- Fetch-and-add
A: 3
Why: Semaphores and mutexes come from software/OS; compare-and-swap, fetch-and-add and atomic logical ops come from hardware [[p.28]].
```

```mcq
Q: How does a thread typically wait on a hardware atomic such as compare-and-swap?
- It spins
- It sleeps in the kernel
- It is migrated to another core
A: 1
Why: Hardware mechanisms typically require spinning; OS locks typically require sleeping [[p.28]].
```

## 4 · Choosing a lock

```keywords
futex | futex | fast userspace mutex | Try the lock in user space with test-and-set; only if that fails, ask the kernel to queue the thread; on unlock, ask the kernel to wake a waiter [[p.31]]. | Built on the observation that most locks are uncontended; up to 100s of thousands of ops/s, and a good general choice [[pp.31, 39]].
rwlock | reader/writer lock | shared reads, exclusive writes | Readers access concurrently; writers get exclusive access, e.g. many balance queries vs few money transfers [[p.33]]. | A writer that stays long in its exclusive section blocks all readers [[p.33]].
cow | copy-on-write | lockless reads | With one level of indirection, readers read without locks; a writer copies the data, modifies the copy, then atomically swaps the pointer in the parent [[p.34]]. | Comparing pointers is not enough if, after several changes, the pointer returns to an old value [[p.34]].
```

```mcq
Q: When does the futex fast path avoid the kernel entirely?
- When the lock is not contended
- When the critical section is long
- When the waiting queue is full
A: 1
Why: Test-and-set succeeds in user space; the kernel is only called on failure or to wake a waiter [[p.31]].

Q: In a futex mutex, what does a thread do if its test-and-set fails?
- It spins forever in user space
- It calls the kernel to wait in the lock's queue
- It restarts the process
A: 2
Why: It calls the kernel to be put on the waiting queue; after unlocking, the kernel wakes a waiting thread [[p.31]].

Q: What throughput does a futex reach, according to the slides?
- Up to 100s of thousands of ops/s
- About 10 ops/s
- Billions of ops/s
A: 1
Why: Futex performance is up to 100s of thousands of ops/s [[p.31]].
```

```mcq
Q: When do the lock implementations in the benchmark perform about the same?
- When cores are on different sockets
- When writes (contention) are very rare
- When every operation is a write
A: 2
Why: If writes are very rare, all methods perform similarly [[p.30]].
```

## 5 · Parallel processing patterns

```keywords
pipeline | dataflow / pipeline pattern | stages + FIFO buffers | Split the work into stages, each parallel or sequential, and pass batches through circular FIFO buffers; used for PCIe devices, disks and networking [[p.35]]. | Throughput is set by the slowest stage, so size each stage's parallelism to equal throughput [[p.37]].
numasync | NUMA and synchronization | latency vs bandwidth | Locking is latency-sensitive, so lock-heavy code suffers on NUMA; pipelines send batches, which is bandwidth-sensitive [[p.38]]. | If the application is compute-heavy, more parallel threads outweigh the extra sync cost, also in distributed pipelines [[p.38]].
```

```mcq
Q: A three-stage pipeline processes 2 M, 0.5 M and 1 M batches/s per stage. What is its throughput?
- 3.5 M batches/s
- 1 M batches/s
- 0.5 M batches/s
A: 3
Why: The pipeline speed is determined by the slowest stage [[p.37]].

Q: In a bank, many queries compute balances and few perform transfers. Which pattern fits?
- Reader/writer locks
- One global spinlock
- No synchronization at all
A: 1
Why: Writers get exclusive access while readers share: the slides' balance vs transfer example [[p.33]].

Q: How do pipeline stages pass data, according to the slides?
- Through FIFO (circular) buffers, usually in batches
- Through system calls per item
- Through the TLB
A: 1
Why: Stages pass data with FIFO circular buffers, usually at the granularity of batches [[p.35]].
```

```mcq
Q: Why does lock-heavy code degrade more on a NUMA machine than a batch pipeline?
- Locks need more memory bandwidth
- Synchronization is latency-sensitive
- Pipelines avoid all cache coherence
A: 2
Why: Syncing is latency-sensitive, while sending batches is bandwidth-sensitive [[p.38]].
```

## 6 · Use the keywords: the exam question

*Read 1 000 pages of 4 KB from an SSD at 1 GB/s, then scan 64 B tuples for the maximum age on a 2 GHz CPU with 32 cores at 1 instruction/cycle. What speedup do 32 cores give, and what would help instead?* [[pp.10, 17–18]] Try it on paper first, then open each step.

```steps
Step 1: I/O time | 1 000 × 4 KB = 4 MB; 4 MB / 1 GB/s = **4 ms** of serial, bandwidth-bound I/O [[pp.10, 18]].
Step 2: Scan time | 4 MB / 64 B = 64 000 tuples. The slides' breakdown shows **0.16 ms** for the scan on 1 core, i.e. 320 000 cycles at 2 GHz, about 5 instructions per tuple [[p.18]].
Step 3: Amdahl with 32 cores | T = 4.16 ms, p = 0.16 / 4.16 ≈ 0.04. T_new = 4 + 0.16 / 32 ≈ 4.005 ms ⇒ speedup ≈ **1.04** [[pp.8, 18]].
Step 4: Read less | Only age is needed: 4 B of each 64 B tuple, so I/O drops 16× to 0.25 ms. 1 core: 0.25 + 0.16 = 0.41 ms ⇒ **10.1×**; 32 cores: ≈ 0.255 ms ⇒ **16.3×** [[pp.17–18]].
Step 5: Overlap and cache | With async I/O, T = max(T_io, T_scan); with 4 MB cached in RAM, repeated queries skip I/O entirely [[p.17]].
Key: Split time into serial and parallel parts → Amdahl → name the serial bottleneck → fix the bytes moved, then add cores.
```

## 7 · Keyword recall drill

```recall
```

## 8 · True / False

```tf
F | Adding cores always increases speedup proportionally. | False. The serial fraction caps it; you must increase the parallel portion [[p.9]].
T | In Amdahl's law, Speedup = 1 / ((1 − p) + p/s). | True [[p.8]].
F | A multi-threaded application is always parallel. | False. It is not necessarily parallel, and a single thread can also contain parallelism [[p.20]].
T | A context switch may flush the TLB and lose cache locality. | True [[p.21]].
F | System calls have become much cheaper over the years. | False. They are not necessarily getting faster, partly due to CPU security patches [[p.23]].
T | A CPU guarantees atomic loads and stores at cache-line level. | True [[p.27]].
F | Semaphores and mutexes typically make waiting threads spin. | False. They typically sleep; hardware atomics typically spin [[p.28]].
T | The futex design is based on most locks being uncontended. | True [[p.31]].
F | A software pipeline with one thread per stage needs no synchronization. | False. Stages exchange batches through shared FIFO buffers that must be synchronized [[pp.35, 40]].
F | In vectorization, compiler hints can always express the same detail as intrinsics. | False. Hints only tell the compiler what is safe; intrinsics choose the exact instructions [[p.40]]; see lesson 0005.
T | Thread-level parallelism across NUMA sockets uses the same locks but adds coherence traffic. | True [[p.5]].
F | In Amdahl's law, s is the fraction of the application that is parallelized. | False. s is the parallelism factor; p is the fraction parallelized [[p.8]].
T | In the disk example, columnar projection pushdown cuts the I/O by 16x to 0.25 ms. | True. Only the 4 B age is read from each 64 B tuple [[p.17]].
F | Overlapping I/O with compute pays off most before the bytes are reduced. | False. It pays off only after bytes are reduced [[p.17]].
T | A single thread crash might crash a multi-threaded DBMS process. | True [[p.20]].
F | Code running concurrently on CPUs always runs in program order. | False. OoO execution and compiler reordering interleave it in unexpected ways [[p.27]].
T | In copy-on-write, readers can read without locks. | True. Writers copy, modify and atomically update the pointer [[p.34]].
F | Each stage of a software pipeline needs the same amount of parallelism. | False. The useful parallelism can vary a lot between stages [[p.37]].
```

## 9 · What is …?

```whatis
the five levels in the parallelism taxonomy | Instruction-level, SIMD, thread-level on cores, thread-level across NUMA sockets, and distributed processes on many machines [[p.5]].
what bounds thread-level parallelism on one socket | Amdahl's law and synchronization overhead [[p.5]].
a user-space thread (co-routine) | A thread provided by the application and mapped onto OS threads [[p.20]].
the events on which the OS may reschedule a core | Process exit, a thread blocking on I/O or a semaphore, thread creation, an I/O or clock interrupt [[p.21]].
the two Linux schedulers named on the slides | CFS and EEVDF, which balance scheduler complexity against schedule quality [[p.21]].
fetch-and-add | A hardware atomic that adds to a memory value and returns the old value in one indivisible step [[p.28]].
a memory fence | An instruction that ensures a later instruction is not executed before all previous loads have completed [[p.28]].
the problem with checking only the pointer in copy-on-write | After several concurrent changes the pointer can end up equal to an old value, so the reader cannot tell the data changed [[p.34]].
the main limit of instruction-level parallelism | Data hazards and branches [[p.5]].
Amdahl's law used as a tool | A way to predict how much a workload can benefit from parallelism without redesign [[p.39]].
the advantages of a multi-threaded application | The same memory address space and less overhead per context switch [[p.20]].
the cost of a scheduling decision | Software that needs CPU time; time spent scheduling is not spent processing [[p.21]].
the guarantees a thread can assume | Cache-line atomicity of loads and stores, and ordering of dependent instructions [[p.27]].
a RW lock | A lock that gives writers exclusive access and lets readers access concurrently [[p.33]].
the goal of sizing pipeline stages | Every stage reaches the same throughput, because the slowest stage sets the pipeline speed [[p.37]].
the trade-off for compute-heavy apps on NUMA | The benefit of more parallel threads outweighs the extra cost of synchronization [[p.38]].
```

## 10 · Calculations

```calc
Q: A program is 95% parallel. What speedup does Amdahl's law give with 32 cores, and what is the limit with unlimited cores?
S: Speedup = 1 / (0.05 + 0.95 / 32) = 1 / (0.05 + 0.0297) ≈ **12.5×**. Limit: 1 / 0.05 = **20×** [[pp.8–9]].

Q: A job takes 100 s on 1 core; 60 s of it can be parallelized. What is T_new on 8 cores, and the speedup?
S: p = 0.6, s = 8. T_new = 100·0.4 + 100·0.6 / 8 = 40 + 7.5 = **47.5 s**. Speedup = 100 / 47.5 ≈ **2.1×** [[p.8]].

Q: In the disk example, how many 64 B tuples are in the 1 000 pages of 4 KB, and how many bytes are read with projection pushdown of the 4 B age column? How long does that take at 1 GB/s?
S: Tuples: 1 000 × 4 096 / 64 = **64 000**. Bytes: 64 000 × 4 B = 256 KB, i.e. 1/16 of 4 MB. Time: 4 ms / 16 = **0.25 ms** [[pp.10, 17]].

Q: Columnar layout, 1 core, but now I/O and scan overlap with async I/O. Using T_io = 0.25 ms and T_scan = 0.16 ms, what is T and the speedup versus the naive 4.16 ms?
S: T = max(0.25, 0.16) = **0.25 ms** instead of 0.41 ms. Speedup = 4.16 / 0.25 ≈ **16.6×**, about the same as 32 cores without overlap [[pp.17–18]].

Q: A pipeline has stages with throughput per thread of 4 M, 1 M and 2 M items/s. How many threads does each stage need for a balanced 4 M items/s, and what is the throughput with one thread per stage?
S: One thread each: **1 M items/s** (slowest stage). Balanced: stage 1 needs 1, stage 2 needs 4, stage 3 needs 2 threads ⇒ **4 M items/s** with 7 threads [[p.37]].

Q: A program is 80% parallel. What speedup does Amdahl's law give with 4 cores?
S: 1 / (0.2 + 0.8/4) = 1 / 0.4 = **2.5x** [[p.8]].
N: 2.5 | 0.01

Q: A program is 80% parallel. What is the speedup limit with unlimited cores?
S: 1 / (1 − 0.8) = **5x** [[pp.8–9]].
N: 5 | 0

Q: In the disk example, how long does reading all 1 000 pages of 4 KB take at 1 GB/s (naive, row layout)?
S: 4 MB / 1 GB/s = **4 ms** [[p.10]].
N: 4 | 0.05

Q: 1 000 pages of 4 KB with 64 B tuples are scanned at 1 instruction per tuple, 2 GHz, on 1 core. How long is the scan?
S: 64 000 tuples / 2·10⁹ per s = **0.032 ms**, tiny next to the 4 ms of I/O [[p.10]].
N: 0.032 | 0.001

Q: A three-stage pipeline has per-thread throughputs of 3 M, 1 M and 1.5 M items/s. How many threads does stage 2 need to match stage 1?
S: 3 M / 1 M = **3** threads [[p.37]].
N: 3 | 0
```

## 11 · Exam-style questions (written)

```exam
Explain | Explain what a loop-carried dependency and a branching instruction have in common, from the perspective of a superscalar, pipelined processor [[p.40]].
Compare | Compare an OS mutex, a spinlock on compare-and-swap and a futex: how does each wait, and when is each the right tool? [[pp.28–31]]
Argue | Can `for x in 0..n: for y in 0..16: sum[y] += A[x*16+y]` be vectorized? Why or why not? [[p.40]]
Transfer | If an application is parallelized as a software pipeline with one thread per stage, does it need no synchronization between threads? Explain why or why not [[p.40]].
Explain | Explain why T1 in the `while (done==0)` example may read a stale sum, and which mechanism fixes it [[pp.26–28]].
Compare | Compare sleeping (semaphores, mutexes) and spinning (hardware atomics) as ways to wait [[p.28]].
Argue | In copy-on-write, is looking at the pointer value enough to know the data is up to date? Argue with the case where the pointer returns to its old value [[p.34]].
Transfer | Your lock-heavy service moves to a 2-socket NUMA server. What degradation do you expect, and would a batch pipeline fare better [[p.38]]?
```

## Read next

Primary source: the deck (`../lectures/Lecture_06_ConcurrencyParallelism.pdf`). The slides recommend for futexes Franke et al., *Fuss, Futexes and Furwocks* (https://cis.temple.edu/~giorgio/cis307/readings/futex.pdf) and *Basics of Futexes* (https://eli.thegreenplace.net/2018/basics-of-futexes/) [[p.31]]. Review with the cheat sheet.
