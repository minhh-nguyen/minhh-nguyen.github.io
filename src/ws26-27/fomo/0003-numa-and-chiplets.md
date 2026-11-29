---
kind: lesson
course: FOMO
lecture: 03
topic: NUMA and Chiplets
deck: Chiplets
lesson: 0003
title: NUMA and chiplets, in 16 keywords
subtitle: One machine, many distances — where a thread runs relative to its data decides its speed.
win: You can explain the 16 keywords, compute the slowdown when a thread uses memory or cache on another socket or chiplet, and argue whether a data structure can be split across chiplets. That covers the exam questions on Chiplets p.28.
minutes: 40
cheat: l03-numa-chiplets.html
next: 0004-exec-inside-cpu.html
next_title: Execution inside the CPU
---

## 1 · Why CPUs went parallel

```keywords
moore | Moore's law | | The number of transistors on a chip doubles roughly every two years [[p.4]]. | It kept going after 2005. What stopped was clock speed and power, not the growth in transistor count [[p.5]].
dennard | Dennard scaling | | As transistors shrink, their power density stays constant, so power grows only with chip area [[p.4]]. | It ended around 2005. Since then, extra transistors go into more cores instead of higher clock speeds [[p.3]].
par | implicit vs explicit parallelism | vertical vs horizontal | Implicit (vertical): instruction/data parallelism and SMT inside one core, done by the hardware, an "(almost) free lunch". Explicit (horizontal): multicore, multi-socket and distributed systems, where "you must work hard to exploit it" [[pp.6–9]]. | Using more cores only speeds things up if your software is written to use them.
smt | SMT | simultaneous multithreading | Several hardware threads share the execution cycles of one core [[p.6]]. | Two SMT threads on the same core share its L1 and L2, so they communicate the fastest (<5 ns) [[pp.13–14]].
```

```mcq
Q: What ended around 2005 and pushed CPUs towards multicore?
- Moore's law
- Little's law
- Dennard scaling
A: 3
Why: Transistor counts kept doubling; constant power density did not [[pp.3–5]].

Q: What does Dennard scaling state?
- Transistor counts double about every two years
- As transistors shrink, power density stays constant
- Clock speed doubles every 18 months
A: 2
Why: Dennard scaling: power density stays constant as transistors shrink; the doubling of transistors is Moore's law [[p.4]].

Q: What kept Moore's law alive after Dennard scaling stopped?
- Higher clock speeds
- Switching to multicore CPUs
- Larger single cores without caches
A: 2
Why: Around 2005 Dennard scaling stopped, and switching to multicores kept Moore's law alive [[p.3]].

Q: Running one program over multiple machines is which kind of parallelism?
- Implicit, vertical parallelism
- Explicit parallelism: distributed systems
- Instruction and data parallelism
A: 2
Why: Distributed systems are the outermost level of explicit (horizontal) parallelism [[p.9]].
```

```mcq
Q: Which of these is implicit parallelism?
- Threads spread over two sockets
- SMT and ILP inside one core
- A job run on a cluster of nodes
A: 2
Why: Vertical parallelism inside a core is done by hardware, an "(almost) free lunch" [[p.7]].
```

## 2 · NUMA: memory has an address and a distance

```keywords
numa | NUMA | non-uniform memory access | In a multi-socket machine, each CPU has its own local DRAM. Reaching the other socket's DRAM is slower [[p.10]]. | Threads communicate through memory: same core via L1/L2, same CPU via L3, across CPUs via main memory [[p.13]].
dir | directory-based coherence | | A directory records which caches hold each line. It can be centralised or distributed, and it costs extra hardware and latency. It is used across NUMA regions and for CXL devices, because PCIe on its own is not cache-coherent [[p.12]]. | Broadcast snooping does not scale; coordination cost grows faster than linearly with the number of cores and sockets [[p.13]].
ratio | 1:2 latency, 2:1–3:1 bandwidth | | Communication latency: same core <5 ns, same socket ~80 ns, other socket ~160 ns, about 1:2 local to remote. Bandwidth: local 60–90 GB/s vs remote 20–30 GB/s, about 2:1 to 3:1 [[pp.14–15]]. | These are the numbers to use in calculation questions.
ft | first-touch allocation | | Linux places a physical page on the NUMA node of the thread that touches it first; by default, processes are scheduled on any CPU and can move [[p.16]]. | If a thread fills its data on node 0 and is later moved to node 1, every access becomes remote. `numactl -H` shows the nodes and their distances (10 = local, 21 = remote), and `--cpunodebind=0 --membind=0` pins a process and its memory to node 0.
```

```mcq
Q: A thread initialises a big array on node 0 and is then moved by the scheduler to node 1. What happens?
- Linux migrates the array's pages to node 1 at once.
- The array is duplicated in both nodes' local DRAM.
- Accesses stay on node 0's DRAM and become remote.
A: 3
Why: With first touch, the pages were placed on node 0 when the thread first wrote them. After the move, the thread pays the remote ~160 ns and 20–30 GB/s [[pp.14–16]].

Q: Two threads on different CPU sockets communicate. Through which level does the data pass?
- L1 / L2
- The shared L3
- Main memory
A: 3
Why: Same core: L1/L2; same CPU: L3; different CPUs: main memory [[p.13]].

Q: Which command pins `someapp` and its memory to NUMA node 0?
- numactl --cpunodebind=0 --membind=0 someapp
- numactl -H someapp
- perf c2c someapp
A: 1
Why: numactl binds the CPUs and memory of a process; -H only shows statistics [[p.16]].
```

```mcq
Q: Two threads exchange data constantly. Which placement is fastest?
- Same core (SMT siblings)
- Same socket, other core
- Different sockets
A: 1
Why: Same core: <5 ns via L1/L2; same socket ~80 ns; other socket ~160 ns [[pp.13–14]].
```

```mcq
Q: `numactl -H` shows distances 10 and 21. Remote access costs about…
- the same as local
- twice the local cost
- ten times the local cost
A: 2
Why: 21/10 ≈ 2, matching the 1:2 latency rule [[pp.14, 16]].
```

## 3 · Chiplets: one CPU made of several dies

```keywords
chiplet | chiplet | die, tile, CCD | A modular silicon block with a defined interface. Several chiplets are packaged together and look like one CPU. AMD Zen popularised it in 2017; Intel, Apple (an Ultra is 2 Max chips) and Arm vendors now do the same [[p.19]]. | To software it looks like one CPU, but "the physics underneath is now a micro-network" [[p.20]].
yield | yield | | The fraction of manufactured dies that work. It falls exponentially with die size, and a single defect can make a whole monolithic die unusable; dies are also limited to ~800–850 mm² [[p.19]]. | With chiplets, a defect costs one small die instead of the whole CPU — the main economic reason for chiplets.
iod | I/O die / mixed process nodes | | The compute dies use the newest, expensive process node. I/O, memory controllers and analog parts use an older, cheaper node [[pp.19, 24]]. | This makes "Lego" CPUs possible: fast and efficient cores, accelerator dies, even dies from other vendors [[p.24]].
pkg | 2D · 2.5D · 3D packaging | | 2D: an MCM on a substrate, with SerDes links such as AMD Infinity Fabric (~100+ GB/s per link). 2.5D: a silicon bridge between dies (Intel EMIB). 3D: dies stacked on top of each other (Foveros, V-Cache) [[p.20]]. | Each die-to-die hop adds latency. UCIe (Universal Chiplet Interconnect Express, 2022+) is an open standard for these die-to-die links, "PCIe for chiplets", and is the first way to combine silicon from different vendors in one package [[pp.20, 24]].
```

```mcq
Q: What is the main reason to build a CPU from chiplets?
- Faster cores through a new ISA
- Removing the need for caches
- Better yield and lower cost
A: 3
Why: Yield falls exponentially with die size; small dies waste less silicon [[p.19]].

Q: What die-area limit do the slides name for one monolithic die?
- ~800–850 mm²
- ~100 mm²
- ~5 000 mm²
A: 1
Why: Moore's law slowdown and a die area limit of ~800–850 mm² motivate chiplets [[p.19]].

Q: Roughly how fast is one AMD Infinity Fabric link?
- ~1 GB/s
- ~100+ GB/s
- ~10 TB/s
A: 2
Why: Infinity Fabric uses custom SerDes at ~100+ GB/s per link [[p.20]].
```

```mcq
Q: Which packaging stacks dies on top of each other?
- 2D MCM on a substrate
- 3D stacking like Foveros
- 2.5D silicon bridge (EMIB)
A: 2
Why: Foveros and V-Cache are 3D; EMIB is a 2.5D bridge [[p.20]].
```

```mcq
Q: What does UCIe mainly enable?
- Higher clock speed for a single die
- Combining chiplets from different vendors in one package
- Removing the need for an I/O die
A: 2
Why: UCIe is an open die-to-die standard, "PCIe for chiplets", which is what lets different vendors' dies be mixed in one package [[pp.20, 24]].
```

## 4 · Chiplets bring NUMA inside one socket

```keywords
llc | "shared" LLC | | A datasheet's "64 MB shared L3" is really the sum of the per-chiplet L3s, e.g. 2 x 32 MB. A thread has 32 MB near and 32 MB far, and the far part costs ~2x [[p.21]]. | If your working set is larger than one chiplet's L3, the location of the thread starts to matter.
snc | sub-NUMA | chiplet-scale NUMA, SNC | The NUMA effects seen between sockets reappear inside one socket. AMD can report each L3 as a NUMA node, and Intel SNC (Sapphire Rapids) reports each die cluster as its own node. Cross-die coherence uses a directory with a home node per line, and a cross-die line transfer costs >2x on-die [[pp.22–23]]. | NUMA now happens at three scales: core cluster → chiplet → socket. DBMS task placement, buffer pools and lock placement must take chiplets into account.
vc | 3D V-Cache | | An SRAM die bonded on top of a compute chiplet, which grows its L3 from 32 to 96 MB or more [[p.25]]. | It adds capacity, not speed. Bigger working sets fit (column scans, hash joins). Some CPUs have V-Cache on only one chiplet, which makes placement matter again.
place | topology-aware placement | | Discover the topology (`lscpu`, `hwloc`); keep each thread and its data on the same CCD (L3 domain); shard data structures and buffer pools per chiplet; replace one global spinlock with hierarchical or combining locks; measure coherence traffic with `perf c2c` [[p.26]]. | The rule: each thread next to its data.
```

```mcq
Q: One thread uses a 40 MB hash table on a chip with 2 x 32 MB L3. What hurts it?
- Part of the table sits in far L3
- The TLB cannot map 40 MB at all
- PCIe bandwidth to the SSD
A: 1
Why: Only 32 MB is near; the rest costs ~2x from the other chiplet [[p.21]].

Q: How much slower is a cross-die cache-line transfer than an on-die one?
- About the same
- More than 2x
- About 100x
A: 2
Why: Cross-die cache-line transfer costs more than 2x the on-die latency [[p.22]].

Q: Which tool does the slides list for reading the topology (cache IDs, NUMA nodes)?
- lscpu or hwloc
- io_uring
- numactl --membind
A: 1
Why: Discover details by reading the topology with lscpu, hwloc and similar tools [[p.26]].

Q: A chip has one chiplet with V-Cache and one without. Why does thread placement matter again?
- The chiplets have different L3 capacities
- The chiplet without V-Cache runs at a lower ISA level
- V-Cache disables coherence
A: 1
Why: Asymmetric variants have one chiplet with V-Cache and one without, so placement matters again [[p.25]].
```

```mcq
Q: What does 3D V-Cache add to a chiplet?
- Lower L3 latency
- More L3 capacity
- More CPU cores
A: 2
Why: "Stacking adds capacity, not speed" [[p.25]].
```

## 5 · Use the keywords: the exam question

*A large hash table, about half the size of the LLC: is it chiplet-partitionable? Why or why not?* [[p.28]] Try it on paper first, then open each step.

```steps
Step 1: where does half-the-LLC actually live | On a 2-chiplet CPU, "64 MB shared L3" is 32 MB per chiplet; a table of ~32 MB can fit entirely in ONE chiplet's near L3 if placed correctly [[p.21]].
Step 2: what happens if it is not partitioned | A single thread scanning the whole table from one chiplet gets 32 MB near and the rest far, at ~2x cost, just like the 40 MB example above [[p.21]].
Step 3: the chiplet-aware fix | Shard the table per chiplet, and keep each shard's thread on that same CCD, so each thread's lookups stay in its near L3 [[p.26]].
Step 4: the remaining cost | Cross-shard operations still need directory-based coherence messages with a home node per line, which is slower than on-die snooping, so sharding helps most when most accesses stay within one shard [[pp.12, 22]].
Key: Find the size of one near-L3 domain → check whether the structure fits inside it → if not, shard along chiplet boundaries → keep threads and their shard on the same CCD.
```

## 6 · Keyword recall drill

```recall
```

## 7 · True / False

```tf
F | Moore's law stopped around 2005, which is why CPUs switched to multicore. | False. Dennard scaling stopped. Transistor counts kept doubling, but power and clock speed hit a wall [[pp.3, 5]].
F | Chiplets have changed how the internals of a CPU core work. | False. Chiplets change how a CPU is manufactured and packaged, and therefore its cache and memory hierarchy; the core itself is unchanged [[pp.27–28]].
T | Running threads on multiple cores is explicit parallelism: the software must be written to use it. | True. Horizontal (multicore, multi-socket, distributed) parallelism is explicit [[p.7]].
F | By default, Linux keeps a process on the NUMA node where its memory lives. | False. By default, processes are scheduled on any CPU, while memory is placed by first touch; you need `numactl` to pin them together [[p.16]].
F | PCIe is cache-coherent, so a PCIe accelerator can share cache lines with the CPU without extra protocols. | False. PCIe on its own is not coherent; CXL adds coherence, using a directory [[p.12]].
F | On a 2-chiplet CPU sold with "64 MB shared L3", every thread sees 64 MB at the same latency. | False. It is 32 MB near plus 32 MB far, and the far part costs ~2x [[p.21]].
T | Between chiplets, broadcast snooping is replaced by directory-based coherence with a home node per line. | True. Snooping needs a fast broadcast medium on one die; across dies, point-to-point messages go through the directory [[p.22]].
F | 3D V-Cache makes the L3 faster. | False. "Stacking adds capacity, not speed" [[p.25]].
T | Splitting a CPU into chiplets improves yield, because one defect only throws away one small die. | True [[p.19]].
F | Directory traffic only affects remote accesses; local cache hits are just as fast as before. | False. "Directory traffic makes even local hits slightly slower" [[p.22]].
T | Simultaneous multithreading is implicit parallelism: the hardware does it almost for free. | True [[p.7]].
F | PCIe is cache-coherent by itself. | False. Directory-based coherence is used for CXL-based devices; PCIe itself is not cache-coherent [[p.12]].
T | Directory-based coherence has both resource and latency overhead. | True [[p.12]].
F | Coordination cost grows only linearly with the number of cores and sockets. | False. It scales superlinearly [[p.13]].
T | Communication between threads on the same core can take under 5 ns. | True. Same core <5 ns, local DRAM ~80 ns, remote ~160 ns [[p.14]].
F | On a 2015 Skylake die, the cores take up most of the area and the caches are small. | False. The caches are a very large portion, and the MMU and TLB are significant [[p.17]].
T | Chiplets let a vendor mix dies built on different process nodes in one package. | True [[p.24]].
F | Software can always assume one homogeneous x86 box. | False. Asymmetric cores and accelerator chiplets break that assumption [[p.24]].
```

## 8 · What is …?

```whatis
Dennard scaling, and why its end led to multicore CPUs | As transistors shrink, power density stays constant, so smaller transistors can run faster without getting hotter. When it stopped (~2005), clock speeds could no longer rise without overheating, so the extra transistors were spent on more cores [[pp.3–5]].
the first-touch policy | Physical memory is placed when a page is first accessed, on the NUMA node of the thread that touches it [[p.16]].
a home node in directory-based coherence | The place where a cache line's directory entry lives. Requests go to it, and it forwards them and invalidates other copies. Latency depends on the number of hops to it [[p.22]].
an I/O die, and why it is on an older process node | The chiplet with I/O and memory controllers. Those parts gain little from the newest node, so a mature, cheaper node keeps cost down [[pp.19, 24]].
Intel SNC | Sub-NUMA clustering (Sapphire Rapids). Each die cluster in a socket is exposed to the OS as its own NUMA node [[p.23]].
what `perf c2c` measures, and why it is useful on chiplet CPUs | Cache-to-cache (coherence) traffic: which cache lines bounce between cores or dies. It shows false sharing and cross-die contention [[p.26]].
a hierarchical (combining) lock, and why prefer it over one global spinlock | Threads first synchronise within their own chiplet, and only one representative per chiplet competes globally. This keeps most of the lock's cache-line traffic inside one die [[p.26]].
UCIe | Universal Chiplet Interconnect Express, an open die-to-die interconnect standard (2022+), "PCIe for chiplets". It allows mixing dies from different vendors [[pp.20, 24]].
Moore's law | The observation that the number of transistors in a dense integrated circuit doubles about every two years [[p.4]].
an MCM | A multi-chip module: several dies in one socket that the OS sees as one CPU [[p.20]].
Intel EMIB | An embedded silicon bridge between dies (2.5D packaging) [[p.20]].
Intel Foveros | Intel's 3D stacking of dies [[p.20]].
a CCD | A CPU complex die: the compute chiplet with cores and its own L3, e.g. 32 MB [[pp.19, 21]].
the NUMA rule of thumb for latency and bandwidth | Latency local:remote ≈ 1:2; bandwidth local:remote ≈ 2:1 to 3:1 [[pp.14–15]].
NUMA effects at different scales | Core cluster → chiplet → socket; each level can behave like a NUMA node [[p.23]].
chiplet-aware sharding | Splitting data structures and buffer pools per chiplet, so each thread works next to its data [[p.26]].
```

## 9 · Calculations

```calc
Q: `numactl -H` shows distances 10 (local) and 21 (remote). Local DRAM latency is 80 ns. Estimate the remote latency.
S: Ratio 21/10 = 2.1, so 80 x 2.1 ≈ **168 ns**. This agrees with the slide's ~160 ns and its 1:2 rule of thumb [[pp.14, 16]].

Q: A thread makes 10⁸ DRAM accesses (all cache misses). Half go to local memory (80 ns), half to remote (160 ns). How long does it take, and what is the slowdown compared with all-local?
S: Average = 0.5·80 + 0.5·160 = 120 ns, so 10⁸ x 120 ns = **12 s**. All-local: 10⁸ x 80 ns = 8 s, so **1.5x slower** [[p.14]].

Q: Scanning 60 GB at local bandwidth (60 GB/s) vs remote bandwidth (20–30 GB/s). How long does each take?
S: Local: 60 / 60 = **1 s**. Remote: 60 / 30 = 2 s to 60 / 20 = 3 s, so **2–3 s**, matching the 2:1–3:1 rule [[p.15]].

Q: A simplified yield model (illustration, not from the slides): each core-sized area is defect-free with probability 0.95. Compare an 8-core monolithic die with two 4-core chiplets.
S: Monolithic: all 8 must be good: 0.95⁸ ≈ **0.66**. Chiplet: 0.95⁴ ≈ **0.81** per die, and you only discard the bad 4-core dies, so about 81% of the silicon is usable instead of 66%. This is the "falls exponentially with die size" argument [[p.19]].

Q: A 2-CCD CPU with 32 MB of L3 per CCD. A single thread's 48 MB working set is accessed uniformly, assuming 40 ns near-L3 hits and ~2x for far L3. Estimate the average L3 hit latency if the data fills the local L3 first.
S: 32/48 = 2/3 of accesses are near (40 ns) and 1/3 are far (80 ns), so 2/3·40 + 1/3·80 ≈ **53 ns**, about 33% worse than if everything fit locally [[p.21]]. The 40 ns figure is an assumption for practice.

Q: Local DRAM takes 80 ns and remote takes 160 ns. 25% of a thread's 4·10⁸ misses go remote. How long do the misses take?
S: Average 0.75·80 + 0.25·160 = 100 ns, so 4·10⁸ x 100 ns = **40 s** [[p.14]].
N: 40 | 0.5

Q: Local bandwidth is 90 GB/s, remote is 30 GB/s. How long does a 45 GB scan take from remote memory?
S: 45 / 30 = **1.5 s**, versus 0.5 s locally (3:1) [[p.15]].
N: 1.5 | 0.05

Q: A V-Cache chiplet has 32 MB L3 plus a stacked 64 MB. What is its L3 per chiplet?
S: 32 + 64 = **96 MB** [[p.25]].
N: 96 | 0

Q: A node has 257 685 MB of memory, 248 817 MB free (numactl -H). How much is in use, in MB?
S: 257 685 − 248 817 = **8 868 MB** [[p.16]].
N: 8868 | 0

Q: A thread's 64 MB working set is spread evenly over two 32 MB CCD L3s. Near hits take 40 ns, far hits ~2x. What is the average L3 hit latency?
S: Half near, half far: 0.5·40 + 0.5·80 = **60 ns** [[pp.21–22]].
N: 60 | 0
```

## 10 · Exam-style questions (written)

```exam
Explain | Give at least two reasons, each with a short explanation, why 3D stacking is not typically used to stack compute dies on top of each other [[p.25]].
Transfer | Name two possible sources of NUMA effects on modern servers [[pp.10, 22]].
Argue | A large hash table (about half the LLC): is it chiplet-partitionable? Why or why not [[p.21]]?
Compare | Compare snooping and directory-based coherence: which scales better across chiplets, and what does it cost [[p.22]]?
Explain | Explain why yield falls with die size, and how chiplets improve it [[p.19]].
Compare | Compare 2D MCM, 2.5D silicon bridges and 3D stacking as ways to connect dies [[p.20]].
Argue | A datasheet says "64 MB shared L3". Argue why a data system should not size its hash table to 64 MB [[p.21]].
Transfer | Your DBMS was NUMA-aware for two sockets. What must change to make it chiplet-aware [[pp.23, 26]]?
```

## Read next

Primary source: the slides themselves (`../lectures/Lecture_03_Chiplets.pdf`, pp.19–26 are the core). For a practitioner's view of placement, see the [hwloc project page](https://www.open-mpi.org/projects/hwloc/) and run `lstopo` on the lab VM. Then review with the L03 cheat sheet.
