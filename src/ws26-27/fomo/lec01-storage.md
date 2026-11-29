---
kind: page
section: Lectures
course: FOMO
lecture: 01
topic: Storage
title: Lecture 01 — Storage
subtitle: From registers to remote disks: what each level costs, how HDDs and SSDs behave, NVMe and the software stack, file systems, and file formats from CSV to Parquet.
win: You can place any device in the storage hierarchy with its latency and capacity, compute HDD random vs sequential read times, size an NVMe queue with Little's Law, choose an I/O API, sketch a file system's disk layout, and compare CSV with Parquet. This is the base of lessons 0001 and 0008.
out: lectures/01-storage.html
---

## 1. Learning goals

The deck covers five topics: the storage and memory hierarchy, when storage matters, spinning disks vs flash, NVMe, and OS file systems vs app-managed storage [[p.2]].

| Goal | Where it is tested |
| --- | --- |
| Place each level of the hierarchy with latency and capacity | lesson 0001, section 1; exam question 2 [[p.61]] |
| Compute HDD access time, random vs sequential | lesson 0001, calculations; practice lesson 0008 |
| Explain flash rules: erase-before-write, GC, write amplification | lesson 0001, section 3 |
| Size NVMe queues with Little's Law | practice lesson 0008; exam question 2 [[p.61]] |
| Choose between POSIX I/O, libaio, io_uring and SPDK | exam question 3 [[p.61]] |
| Describe a file system's disk layout and compare CSV with Parquet | lesson 0001, sections 5–6 |

## 2. The storage hierarchy

Going down the hierarchy, capacity grows and access latency grows; going up, bandwidth grows [[p.3]].
The levels are registers, L1-I and L1-D (instruction and data), L2, L3 / LLC (last-level cache), main memory (DRAM), persistent storage (hard disk, SSD) and archival storage (tape) [[p.3]].
The caches form the "cache hierarchy"; together with main memory they are the "memory hierarchy"; the numbers are based on Intel Xeons [[p.3]].
Persistent storage can have a hierarchy in itself: SSD above hard disk, local disk above remote disk in a distributed setting (e.g., a cluster of machines) [[pp.4–5]].

```figure
Storage hierarchy with access latency (Intel Xeon) [[pp.6–7]]
flowchart TB
  R["core registers: 1 cycle, 16 x 8 B"] --> L1["L1-I / L1-D: ~4 cycles, 32 KB each"]
  L1 --> L2["L2: ~10 cycles, 256 KB"]
  L2 --> L3["L3 / LLC: ~30–60 cycles, 10s of MBs"]
  L3 --> M["Main memory (DRAM): ~100–200 cycles / 60 ns, GB–TB"]
  M --> P["Persistent storage (HDD, SSD): µs–ms, TBs"]
  P --> A["Archival storage (tape)"]
```

| Level | Latency | Capacity |
| --- | --- | --- |
| Registers | 1 cycle | 16 x 8 B |
| L1-I, L1-D | ~4 cycles | 32 KB each |
| L2 | ~10 cycles | 256 KB |
| L3 / LLC | ~30–60 cycles | 10s of MBs |
| Main memory | ~100–200 cycles / 60 ns | GB–TB |
| Persistent storage | µs–ms | TBs |

[[pp.6–7]]

The L3 latency is covered again with chiplets in a later lecture [[p.6]].

### 2.1 Who manages each level

Registers, caches and main memory are managed by hardware; persistent storage is managed by software [[p.8]].
"Main memory" means we do not write code to move data into registers, L1, L2 or L3, but we do write code to move data from and to persistent storage [[p.7]].

### 2.2 Interconnects

HDDs are accessed over storage-specific buses such as IDE or SATA [[p.8]].
Modern SSDs are connected over the PCIe bus; NVMe is a request/response protocol with different commands [[p.8]].
The interconnects on the path are the interconnect in the CPU, the northbridge and the southbridge [[p.9]].

```figure
Units that move between the levels [[p.10]]
flowchart TB
  C["core registers"] <-->|"4–8 byte words"| K["any cache"]
  K <-->|"cache line, 64 bytes typically"| M["main memory"]
  M <-->|"pages of one or more disk blocks, 4 KB typically"| D["'disk': HDD, SSD, network-attached, several devices"]
```

### 2.3 From one core to many sockets

Frequency flattened around 2005 while the number of logical cores and the estimated data volume (exabytes) kept growing [[p.11]].
A single core has its own L1 and L2 above a shared L3 and main memory [[p.12]].
In a multicore CPU each core keeps its own L1 and L2, and the cores share the L3 [[p.13]].
In a multi-socket machine each socket has its own L3 and main memory; local memory access is faster than remote access [[pp.14–15]].

```figure
Multi-socket multicore hierarchy: local memory access is faster than remote [[pp.13–15]]
flowchart TB
  subgraph S1["CPU socket 1"]
    direction TB
    a1["core + L1-I/L1-D + L2"] --> l31["shared L3"]
    a2["core + L1-I/L1-D + L2"] --> l31
  end
  subgraph S2["CPU socket 2"]
    direction TB
    b1["core + L1-I/L1-D + L2"] --> l32["shared L3"]
    b2["core + L1-I/L1-D + L2"] --> l32
  end
  l31 -->|local| M1["main memory 1"]
  l31 -.->|remote| M2["main memory 2"]
  l32 --> M2
  M1 --> P["persistent storage"]
  M2 --> P
```

## 3. Why and when storage matters

| Purpose | Goal | Access pattern |
| --- | --- | --- |
| Persistence, durable data storage | fault tolerance (logging, checkpointing) | sequential; write bandwidth matters |
| Extension of main memory | swap data out of memory (Linux swap, LSM trees) | mix of sequential and random, reads and writes |
| Exchange data between processing steps | loose coupling (files in S3, Apache Kafka) | mixed, coarse grained; combined with replication and load balancing |

[[p.16]]

Storage performance matters when its latency is a significant part of the response time, or when its access rate limits the system's throughput [[p.17]].
Find out by experiment; tip: emulate storage with no media cost using a RamFS in Linux [[p.17]].

## 4. Hard disks

A hard disk has platters on a spindle and a disk head on an arm; the arm assembly moves all heads together [[p.19]].
Tracks with the same diameter form a cylinder; tracks are made of blocks, the unit of read/write; blocks are made of fixed-size sectors [[p.19]].
Placement of data on disk is a crucial concern for access latency: latency is 2–10 ms, bandwidth 100s of MB/s [[p.19]].

```figure
Hard disk: platters on a spindle, one head per surface on an arm assembly [[pp.19–20]]
flowchart LR
  A["arm moves to the track: seek time ~1–20 ms"] --> B["platter rotates the block under the head: rotational delay ~0–10 ms"] --> C["head reads/writes the block: transfer < 1 ms for 4 KB"]
```

```math
access latency = seek time + rotational delay + transfer time
```

[[p.20]]

| Component | What happens | Cost |
| --- | --- | --- |
| Seek time | move the disk arm to the right track | ~1–20 ms |
| Rotational delay | wait until the block rotates under the head | ~0–10 ms |
| Transfer time | read or write the data on the block | < 1 ms for 4 KB |

[[p.20]]

For faster access, minimize seek time and rotational delay; this latency is also called I/O latency [[p.20]].

```math
a = seek time + rotational delay
100 random blocks = 100 × (a + transfer time)
100 sequential blocks = a + 100 × transfer time
```

[[p.21]]

Sequential access is much faster than random access, and this trade-off shows up in many places, not only HDDs [[p.21]].

## 5. Flash SSDs

An SSD is a set of interconnected flash chips with efficient random access, internal parallelism (channels) and a hard-disk-compatible API [[p.22]].
Latency is 10–100s of µs and bandwidth several GB/s, but only with several outstanding requests (10s or more), so the interconnect matters [[p.22]].

```figure
Inside an SSD [[pp.22, 24]]
flowchart LR
  I["interface"] --- CPU["internal CPU"]
  I --- MEM["internal memory"]
  CPU --- FC["flash controller"]
  MEM --- FC
  FC --- F1["flash chips, channel 1"]
  FC --- F2["flash chips, channel 2"]
  FC --- F3["flash chips, channel N"]
```

### 5.1 The rules of flash

| Rule | Consequence |
| --- | --- |
| A unit cannot be overwritten before it is erased; the unit of write is smaller than the unit of erase | garbage collection frees unused blocks so they can be rewritten |
| Writing data causes rewrites and garbage collection | write amplification = data physically written / data logically written ≥ 1 |
| Cells and blocks become faulty over time | wear leveling spreads the writes |
| A request can get stuck behind a write that triggered garbage collection | unpredictable read/write latencies |

[[p.23]]

An SSD works as a drop-in replacement for a hard disk, but software must be smarter to exploit it and "not to burn money" [[p.23]].

### 5.2 The disk controller

Disks have computation units inside: the controller talks to the processors, maps logical to physical addresses (which change when blocks fail), remaps blocks with errors, and caches in internal memory, with a forced-write option to ensure persistence [[p.24]].
In SSDs the controller is more complex because of the flash translation layer (FTL), which handles garbage collection and wear leveling; it can be specialized to reduce overhead, e.g., ZNS [[p.24]].

### 5.3 SSDs vs HDDs

| | SSD | HDD |
| --- | --- | --- |
| Bandwidth | high | low |
| Latency | low | high |
| Cost | $$$ | $ |

[[p.25]]

Treated as generic block I/O, SSDs and HDDs are interchangeable; SSDs will likely catch up with HDDs in $/TB in the near future [[p.25]].

## 6. NVMe

### 6.1 The legacy interface

AHCI/SATA (2000s) assumes a slow mechanical disk behind the bus: 1 command queue with 32 outstanding commands, and deep OS involvement (interrupts, syscalls, block-layer scheduling) [[p.27]].
An HDD does ~100–200 IOPS, so the device was the bottleneck; a modern NVMe SSD does hundreds of thousands to millions of IOPS, so the software stack became the bottleneck [[p.27]].

### 6.2 PCIe and NVMe basics

A PCIe link is made of lanes: x1 = 1 lane = 1 bit per cycle, x2 = 2 bits, x12 = 12 bits; each lane sends and receives through a switch [[p.28]].

| NVMe feature | Detail |
| --- | --- |
| Transport | protocol over PCIe: point-to-point, packets, no shared bus arbitration |
| Queues | 64K I/O queues, each with 64K outstanding commands |
| Queue pair | submission queue (SQ) + completion queue (CQ) in host memory |
| Notification | the host rings doorbell registers (memory-mapped I/O) |
| Interrupts | MSI-X: one vector per queue, pinned to cores |
| Layout | an admin queue + N queue pairs, one per core: cores submit and complete without locks |
| Command sets | Admin (device configuration) and NVM I/O (read, write, flush, …) |

[[p.29]]

```figure
NVMe queues: one queue pair per core, no locks [[p.29]]
flowchart LR
  subgraph Host["host memory"]
    direction TB
    Q1["core 1: SQ + CQ"]
    Q2["core 2: SQ + CQ"]
    QA["admin queue"]
  end
  Q1 -->|"doorbell register (MMIO)"| D["NVMe SSD"]
  Q2 -->|"doorbell register (MMIO)"| D
  D -->|"MSI-X interrupt, one vector per queue"| Q1
  D -->|"MSI-X"| Q2
```

### 6.3 NVMe performance

| | Value |
| --- | --- |
| Latency | < 10 µs (vs 2–10 ms for an HDD, ~1000x lower) |
| PCIe 4.0 x4 | ≈ 7 GB/s |
| PCIe 5.0 x4 | ≈ 14 GB/s |
| PCIe 6.0 x4 | ≈ 32 GB/s |

[[p.30]]

High bandwidth requires many commands in the queues (Little's Law):

```math
L = λ · W  ⇒  queue depth = throughput × latency
```

[[p.30]]

Example: 1 M IOPS × 10 µs → a queue depth of 10; IOPS are also spread across channels, so a larger queue depth is needed [[p.30]].

### 6.4 The cost of software

The device latency is ~10 µs, but a syscall and an interrupt-driven kernel path can cost as much or more: `read()` copies user→kernel, goes through the block layer, interrupt handling and context switches [[p.31]].
The OS I/O stack, designed to hide slow disks, is now expensive relative to the device [[p.31]].
Two options: make the kernel path cheaper (async APIs) or bypass the kernel (user-space drivers) [[p.31]].

| API | How it works |
| --- | --- |
| POSIX I/O | synchronous; fine for HDDs, which have no real parallelism |
| libaio | async, user-space buffers, but pinned by the kernel on each I/O |
| io_uring | async, user-space buffers |
| SPDK | user space, no file system |

[[p.32]]

In a benchmark of IOPS vs queue depth on one core, all APIs are low at queue depth 1; at queue depth 128 SPDK and io_uring variants reach ~270–306 KIOPS [[p.32]].
These APIs cover file content access; management, naming and access control are still handled by the file system [[p.32]].

### 6.5 Is the OS the only option?

Most applications rely on the OS to manage data; it gives reasonable performance for all apps, optimizes for none, and apps can use async I/O such as io_uring [[p.33]].
Going through the file system has overhead, so a DBMS may create its own hierarchy inside a few large files, or bypass the OS and own the device (SPDK) [[p.33]].
Then the app is responsible for all management aspects and duplicates OS features [[p.33]].
Managing storage from the app means doing disk management, naming, security and durability itself [[p.34]].

### 6.6 Beyond one machine

| Technology | What it does |
| --- | --- |
| NVMe-oF | NVMe over a network (RDMA, TCP) instead of PCIe; keeps NVMe semantics and performance for remote disks; enables disaggregated storage: compute nodes share a flash pool (JBOF), redundancy moves into the infrastructure |
| CXL (Compute Express Link) | cache-coherent interconnect over the PCIe PHY; Type-3 devices are memory expanders (persistent or volatile); makes distributed compute, memory and storage look like one big machine |

[[pp.35–37]]

| CXL type | Protocols | Example use |
| --- | --- | --- |
| Type 1: caching devices, accelerators | CXL.io + CXL.cache | PGAS NIC, NIC atomics |
| Type 2: accelerators with memory | CXL.io + CXL.cache + CXL.mem | GP GPU, dense computation |
| Type 3: memory buffers | CXL.io + CXL.mem | memory bandwidth and capacity expansion, storage class memory |

[[p.36]]

Distributed storage is the foundation of cloud storage services, explored in later lectures [[p.35]].

### 6.7 Opening up flash for applications

| Idea | What changes |
| --- | --- |
| Zoned Namespace SSDs (ZNS) | the FTL hides erase-before-write at the cost of GC, write amplification and unpredictable latency; ZNS exposes zones that are written sequentially and reset before rewrite, so no GC within a zone, near-zero write amplification, predictable latency, cheaper media; FTL logic moves partly into the host (DBMS, file system); successor of Open-channel/LightNVM |
| Computational storage | move computation to the data: in-device filtering, scanning, decompression, erasure coding; KV-command SSDs store key-value pairs instead of LBAs |

[[pp.38–39]]

Computational storage matters because PCIe bandwidth to the CPU is finite, so scans can be pruned before crossing the bus, with predicate pushdown for columnar formats such as Parquet [[p.39]].
Caveats are programmability, vendor lock-in and generality vs specialized silicon; cloud object stores already do this in software (S3 Select) [[p.39]].

## 7. OS view: file systems

The systems stack is application (shopping page, database, code reading a file), operating system (Linux, Windows) and hardware (Intel server, disks) [[p.41]].
The file system is part of the OS with APIs for applications; distributed file systems such as HDFS run on top of the OS [[p.42]].

```figure
The file system inside the OS [[p.43]]
flowchart TB
  U["user / application"] --> SC["system call interface"] --> V["virtual file system"]
  V --> E["EXT*"] & Z["ZFS"] & N["NFS"]
  E --> B["buffer cache"]
  Z --> B
  B --> DR["disk device drivers"] --> DK["disks"]
  N --> NS["network stack"] --> RD["remote disks"]
```

The virtual file system gives a common interface to different file systems [[p.43]].
We need a file system because data must persist on disks, whose unit of access is a disk block, so we need an abstraction over the disk [[pp.44–45]].

| Job | Meaning |
| --- | --- |
| Disk management | allocate and organize data on disk blocks as files |
| Naming | find files by name instead of block ids |
| Security | permission control for file access and changes |
| Durability | do not lose data on failures |

[[p.45]]

A file system needs data structures to organize data and metadata, and access methods: `open()`, `read()`, `write()`, `rename()` [[p.46]].

### 7.1 Organizing data on disk

```figure
Disk layout of a Linux file system: an array of blocks 0 … n-1 [[pp.47–52]]
flowchart LR
  B0["0: boot block"] --- B1["1: superblock"] --- BM["bitmap for free blocks"] --- IT["inode table"] --- FB["file blocks … n-1"]
```

| Part | Holds |
| --- | --- |
| Boot block | starts the OS |
| Superblock | metadata about the file system instance: bitmap size, #inodes, #file blocks, offsets, file system type |
| Bitmap | which blocks are occupied (1) or free (0); some file systems use a B-tree instead |
| Inode table | maps inode# → inode; an inode (index node) holds a file's metadata |
| File blocks | the data stored in files |

[[pp.47–52]]

An inode stores the file's block numbers, size, type (regular, directory, symbolic link), reference count, owner user and group, permissions (mode), and access, modification and inode-change times [[p.49]].
Block size is a trade-off: too big wastes space on small files, too small gives too many blocks to track; most modern systems use 4 KB, and 512 bytes is the minimum [[p.48]].
The file system does not access the disk on every read: data is cached in the buffer cache in main memory [[p.53]].

## 8. Laying out data in files

Data in memory cannot be stored to disk directly, because pointers and structure are implicit in the application, so it must be serialized [[p.55]].

| Choice | Options |
| --- | --- |
| Scope | app-specific (Java marshaled objects) vs general purpose (CSV) |
| Encoding | text (CSV, JSON) vs binary (Parquet, DB pages) |
| Access | quick seek vs linear access |
| Extras | encryption, compression |

[[p.55]]

These decisions greatly affect performance, e.g., how fast a file is read from storage into memory [[p.55]].

| | CSV | Parquet |
| --- | --- | --- |
| Layout | text, data in lines | page-based columnar, binary |
| Metadata | none: types, values and ranges unknown | rich metadata |
| Loading | simple, usable anywhere | needs a library |
| Parsing | linear, hard to parallelize, 10s of MB/s | fast, > 100s of MB/s per core |
| Access | whole file | direct access to a column, some random access within it (pages) |
| On disk | inefficient (ASCII vs binary); compression and encryption external | efficient: binary + compression |

[[pp.56–57]]

If data is cleaned once and then processed for a long time, loading a CSV once is not a performance issue [[p.56]].
Formats like Parquet are the de facto standard in data systems, with no real drawbacks for most use cases [[p.57]].

```figure
Parquet on disk vs Arrow in memory [[p.58]]
flowchart LR
  subgraph PQ["Parquet (storage): compressed"]
    RG["row group"] --> CC["column chunks"] --> PG["pages"]
  end
  subgraph AR["Arrow (in memory): uncompressed"]
    SCH["schema: fields"] --> CA["chunked arrays"] --> ARR["arrays"]
  end
  PQ -->|"decode, decompress, null handling"| AR
```

Both Parquet and Arrow are columnar: Parquet has column chunks and focuses on compression, Arrow has chunked arrays and focuses on access speed [[p.58]].
Systems that parse Parquet at very high rates spend a large share of compute on parsing instead of useful work; the chart shows ingest bandwidth needs rising past what 8, 64 or 128 cores can parse as PCIe goes from 3 to 6 [[p.59]].
Newer formats such as Vortex and BtrBlocks improve this but do not eliminate it [[p.59]].

## 9. Summary

The deck covered the storage and memory hierarchy, spinning disks (legacy) vs SSDs (present), NVMe as the main way to access storage, distributed storage, kernel vs user-space access, how the OS and apps manage files, and the design space of storage formats [[p.60]].

## 10. Exercises

These are the deck's exam-style questions [[p.61]]; answer them before opening the lesson.

```exam
Argue | True or false: with the advent of flash, Linux retired the block device interface.
Explain | Reading 100 MB in 4 KB sequential pages: how long on a SATA-II HDD vs a PCIe 5 x4 SSD? Explain your thinking.
Argue | True or false: io_uring allows asynchronous disk access with buffers located in kernel space.
Argue | Do applications need fundamentally different interfaces for local and remote storage? Why or why not?
```

## 11. Quick check

```mcq
Q: Which unit moves between main memory and disk?
- A 64 B cache line
- A page of one or more disk blocks, typically 4 KB
- A 4–8 B word
A: 2
Why: Pages of typically 4 KB move between memory and disk [[p.10]].

Q: Which level is managed by software?
- Persistent storage
- The L3 cache
- Main memory
A: 1
Why: Registers, caches and main memory are managed by hardware; persistent storage by software [[p.8]].

Q: Seek 5 ms, rotation 3 ms, transfer 0.1 ms. How long do 100 sequential blocks take?
- 18 ms
- 810 ms
- 8.1 ms
A: 1
Why: a + 100 × transfer = 8 + 10 = 18 ms [[p.21]].

Q: What is write amplification?
- Data physically written divided by data logically written
- The number of erases per write
- Read bandwidth divided by write bandwidth
A: 1
Why: Write amplification = data physically written / data logically written ≥ 1 [[p.23]].

Q: Why does an NVMe SSD at queue depth 1 not reach its bandwidth?
- Its internal parallelism needs many outstanding requests
- PCIe only allows one request at a time
- Flash must be erased before every read
A: 1
Why: Several outstanding requests (10s or more) are required for high bandwidth [[pp.22, 30]].

Q: 1 M IOPS at 10 µs latency: which queue depth does Little's Law give?
- 10
- 100
- 1
A: 1
Why: queue depth = throughput × latency = 10⁶/s × 10⁻⁵ s = 10 [[p.30]].

Q: Which option bypasses the kernel entirely?
- io_uring
- SPDK
- POSIX read()
A: 2
Why: SPDK runs in user space with no file system [[p.32]].

Q: Which part of the disk layout records which blocks are free?
- The bitmap
- The superblock
- The inode table
A: 1
Why: The bitmap keeps track of which blocks are occupied (1) or not (0) [[p.50]].
```

## 12. Further reading

Slides: Lecture 01 Storage, pp.1–61. Practice: lesson 0001 and practice lesson 0008. Reference: numbers to know, glossary, slide checklist.
