---
kind: lesson
course: FOMO
lecture: 02
topic: Memory and Caches
deck: MemoryAndCache
lesson: 0002
title: Memory and caches, in 16 keywords
subtitle: Learn the keywords, then use them to explain why an array scan is fast and pointer chasing is slow.
win: You can explain all 16 keywords in one sentence each, predict for a given data structure whether it will suffer from cache misses, TLB misses or useless prefetching, and say why. That covers the exam questions on MemoryAndCache p.36.
minutes: 35
cheat: l02-memory-cache.html
next: 0003-numa-and-chiplets.html
next_title: NUMA and chiplets
---

## 1 · The chips: SRAM vs DRAM

```keywords
sram | SRAM | static RAM | Each bit is a flip-flop made of several transistors. It keeps its value as long as the chip has power [[pp.6, 8]]. | SRAM is fast but large and expensive per bit, so it is used for the on-chip caches (10s of MB) [[p.17]].
dram | DRAM | dynamic RAM | Each bit is a capacitor with 1 transistor. The charge leaks, so DRAM needs periodic refresh; an access selects the row first, then the column [[pp.6, 8, 12]]. | DRAM is dense and cheap, so it is used for main memory (GBs–TBs). Each access costs ~100–200 cycles. A bank (rows x columns), several banks per chip (capacity), and several chips read together as a rank (bandwidth) make up a DIMM; a server has up to 16 DIMMs per CPU, each delivering about 12–25 GB/s with DDR4 [[p.12]].
hbm | HBM | high bandwidth memory | DRAM stacked in 3D on the same package as the processor, with very wide buses and an access unit of more than 512 bits [[p.16]]. | Very high bandwidth but modest capacity. Mostly used on GPUs and accelerators.
```

```mcq
Q: Why is SRAM used for caches and DRAM for main memory?
- SRAM is faster; DRAM is denser and cheaper
- SRAM is non-volatile; DRAM loses its data
- SRAM needs refresh; DRAM keeps its data
A: 1
Why: SRAM flip-flops are fast but big; a DRAM cell is one transistor and a capacitor [[pp.8, 17]].

Q: How is one bit stored in a DRAM cell?
- In a flip-flop of several transistors
- In a capacitor with one transistor
- By magnetic polarization
A: 2
Why: DRAM uses a capacitor with one CMOS transistor; SRAM uses a flip-flop of 2, 4 or 6 transistors [[p.8]].

Q: How is a DRAM bank accessed?
- Column first, then row
- Row first, then column
- Sequentially from address 0
A: 2
Why: Data sits in rows and columns; access selects the row first and then the column [[p.12]].

Q: Where is HBM typically deployed?
- On the same package as the processing element, mostly in GPUs and accelerators
- In DIMM slots next to DDR4
- Inside the SSD as its internal DDR
A: 1
Why: HBM is 3D-stacked DRAM, tightly integrated on the package; it is mostly used in GPUs and accelerators [[p.16]].
```

```mcq
Q: What raises bandwidth in a DRAM module?
- Adding refresh cycles to every bank
- Putting more banks inside one chip
- Reading several chips of a rank at once
A: 3
Why: Banks per chip add capacity; chips in a rank read in parallel add bandwidth [[p.12]].
```

## 2 · Virtual memory: the address you use is not the real one

```keywords
vm | virtual memory | | Each process sees its own contiguous address space as if nothing else were running. When you allocate memory, no physical memory is touched until the first access [[pp.19–20]]. | It makes programming easier and safer, but every memory access now needs a virtual-to-physical translation.
mmu | MMU / page table | | The MMU (memory management unit, in the CPU hardware) works with the OS to translate addresses one page at a time. The page table is itself stored in memory [[p.19]]. | Without a shortcut, every load would need extra memory reads just to look up the page table.
tlb | TLB | translation lookaside buffer | A small associative cache of recent page-table entries, 1000s of entries, usually in several levels. On a TLB miss the CPU has to walk the page table with extra memory reads [[pp.20–21]]. | Random access spread over many pages misses the TLB, on top of missing the caches.
huge | huge pages | 2 MB / 1 GB | Pages much larger than the default 4 KB, so one TLB entry covers far more memory. They are also physically contiguous, which DMA needs [[p.21]]. | They reduce TLB pressure, at the risk of memory fragmentation.
```

```mcq
Q: A 64 GB hash table is probed at random keys. Which change most directly cuts TLB misses?
- Switching the cache policy from write-through to write-back
- Backing the table with 1 GB huge pages instead of 4 KB pages
- Adding a stride prefetcher that fetches two lines ahead
A: 2
Why: With 4 KB pages, 64 GB needs about 16 M translations, far more than the TLB holds. With 1 GB pages it needs 64 [[p.21]].

Q: A process allocates 8 GB but touches only 1 GB. How much physical memory is backed?
- 8 GB, at allocation time
- About 1 GB, the pages that were accessed
- None until the process exits
A: 2
Why: Allocation touches no physical memory; an address is looked up or allocated in physical memory only when it is accessed [[p.20]].

Q: Which hardware unit translates a virtual address to a physical one together with the OS?
- The MMU
- The LLC
- The memory controller's refresh unit
A: 1
Why: The OS and the CPU hardware (MMU) work together; the page table is stored in memory [[p.19]].

Q: Why can huge pages also matter for DMA?
- They are physically contiguous memory
- They bypass the TLB completely
- They are never swapped to disk
A: 1
Why: Huge pages give physically contiguous memory, often needed for DMA to work efficiently [[p.21]].
```

```mcq
Q: What happens on a TLB miss?
- The cache line is marked as dirty
- The CPU walks the page table in memory
- The process is moved to another core
A: 2
Why: A TLB miss means extra memory reads to fetch the translation [[p.20]].
```

## 3 · Why caches work: locality

```keywords
tl | temporal locality | | Data used recently is likely to be used again soon. Example: `sum` in a loop, or the loop's own instructions [[pp.23–24]]. | This is why keeping recently used data close to the core pays off.
sl | spatial locality | | Data at nearby addresses tends to be used close together in time. Example: `array[i]`, `array[i+1]` [[pp.23–24]]. | This is why caches load a whole block (a cache line) instead of a single byte. Locality is the reason the hierarchy is built the way it is [[p.23]].
cl | cache line | 64 B | The unit the cache loads and evicts. Lines are always moved whole, and DRAM is efficient at moving whole blocks like this [[p.29]]. | Reading one 8 B value costs as much as reading the full 64 B line around it.
```

```mcq
Q: In `for (i…) sum += a[i];`, which locality does `sum` show?
- Spatial locality
- Temporal locality
- No locality at all
A: 2
Why: The same variable is reused every iteration, which is temporal; `a[i]` is the spatial part [[p.24]].

Q: In `for (i…) sum += a[i];`, which locality do the loop's instructions show?
- Only spatial locality
- Temporal (same code looped) and spatial (instructions in sequence)
- No locality, since code is not data
A: 2
Why: Looping over the same code is temporal; executing instructions in sequence is spatial [[p.24]].

Q: Why do caches move whole 64 B lines instead of single bytes?
- Lines keep the overhead of caching low and use spatial locality
- DRAM can only store 64 B values
- The TLB maps one line per entry
A: 1
Why: Block-wise transfers are well supported by DRAM and match spatial locality; the overhead of caching must stay reasonable [[p.29]].
```

```mcq
Q: You read one 8 B value that misses all caches. How much data enters the cache?
- 4 kilobytes
- 8 bytes
- 64 bytes
A: 3
Why: Caches load whole 64 B lines [[p.29]].
```

## 4 · How a cache is managed

```keywords
wb | write-back vs write-through | | Write-through sends each write to the next level immediately. Write-back only marks the line dirty and writes it out when it is evicted. CPU caches use write-back; a dirty line is written to DRAM when it leaves the LLC [[pp.25, 29, 31]]. | Write-back saves bandwidth, but it is the reason other cores need a coherence protocol.
repl | replacement policy / inclusivity / coloring | | When the cache is full, a policy picks which line to evict; in an inclusive cache, the lower levels usually also hold the data of the higher ones [[p.25]]. Many addresses map to the same one or few cache slots, so when those addresses are used together they evict each other; laying out data to avoid that is called cache coloring [[p.30]]. | The slide calls the replacement policy "a crucial optimization"; knowing the cache's geometry lets you avoid collisions on purpose.
pf | hardware prefetching | | The hardware loads data before you ask for it. Next-line: a miss on `a` fetches `a+1`. Stream: misses on `a, a+1` fetch `a+2, a+3`. Stride: misses on `a, a+20` fetch `a+40, a+60` [[p.27]]. | Prefetchers are deliberately simple. They help sequential and strided scans, but not irregular access.
pc | pointer chasing | | Following `node->next`: the next address is only known after the current load finishes [[pp.27, 34]]. | No prefetcher can guess the next address, so every hop pays the full DRAM latency. Linked lists, chained hash tables and trees all have this problem.
```

```mcq
Q: Why doesn't the stride prefetcher rescue a linked-list traversal?
- Linked-list nodes are always larger than one cache line.
- The TLB disables prefetching once a page boundary is hit.
- The next address depends on data that hasn't loaded yet.
A: 3
Why: A prefetcher can only guess from the pattern of past addresses. With pointer chasing, the next address is stored inside the node, so there is no pattern to find [[p.27]].

Q: When is a dirty line written to DRAM in a multi-level write-back cache?
- On every store
- When it is evicted from the LLC
- When the TLB misses
A: 2
Why: Eviction moves lines to larger levels; a dirty line is written to DRAM when evicted from the LLC [[p.31]].

Q: Many memory addresses map to the same cache slot. What is the slides' name for laying out data to avoid this?
- Cache coloring
- Write-through
- Snooping
A: 1
Why: Knowing the size and properties of the cache, data can be laid out to avoid conflicts: cache coloring [[p.30]].
```

```mcq
Q: Accesses go to a, a+20, a+40, … Which prefetcher helps?
- Stride prefetcher
- Next-line prefetcher
- No prefetcher helps
A: 1
Why: Stride prefetching detects a constant distance: miss a, a+20, fetch a+40, a+60 [[p.27]].
```

## 5 · Many cores: coherence and working set

```keywords
mesi | MESI / snooping | | Each cache line is tagged Modified, Exclusive, Shared or Invalid. Before reading or writing, a core broadcasts its intention over the interconnect, and the line's state changes both locally and in the other cores' caches. Real CPUs use more states (MOESI, MESIF) [[p.33]]. | Writing to a line that is in Exclusive state needs no messages, because no other core has a copy.
ws | working set vs LLC | | The working set is the data a program touches repeatedly. If it is larger than the last-level cache, most accesses go to DRAM [[p.34]]. | Fix: process the data in batches that fit in the cache, then combine the results. The extra work is often worth it.
```

```mcq
Q: Core 1 holds a line in Modified state; Core 2 reads it. What must happen?
- Core 2 reads the old value from DRAM
- The cores coordinate; Core 2 gets the new value
- Core 1 keeps the line Modified unseen
A: 2
Why: Coherence ensures data is never stale: intentions are broadcast and states change on both cores [[p.33]].

Q: How do cores learn about each other's cache-line changes in a snooping protocol?
- The OS sends a signal on every write
- Each core broadcasts its intention on the interconnect before a read or write
- The TLB is flushed
A: 2
Why: Before a read or write the intention is broadcast; the state changes locally and remotely [[p.33]].

Q: Range queries on a large hash table cause many TLB misses. Which change do the slides suggest?
- A sorted array instead of the hash table
- More DIMMs
- A write-through cache
A: 1
Why: Organize data differently, e.g. a sorted array instead of a hash table for ranges, or use huge pages [[p.34]].
```

```mcq
Q: Your working set is 200 MB and the LLC is 32 MB. Which fix do the slides suggest?
- Switch the caches to write-through
- Turn off the hardware prefetcher
- Process in batches that fit the LLC
A: 3
Why: Batch, then combine; the extra work can pay off [[p.34]].
```

## 6 · Use the keywords: the exam question

_Best-practice checklist_ [[p.34]]. Try to derive each line from the keywords above before opening it.

```steps
Step 1: random access across many pages | TLB bottleneck → use a sorted array (range scan) or huge pages instead of random probes over many 4 KB pages [[p.21]].
Step 2: pointer chasing | No prefetcher can help → move the "pointed-to" data up into the parent structure so fewer separate loads are needed [[p.27]].
Step 3: working set larger than the LLC | Memory-bound once it overflows the cache → process in batches that fit the LLC, then combine [[p.34]].
Step 4: how to check any of this | Measure with `perf` and hardware performance counters instead of guessing [[p.34]].
Key: Name the mechanism (TLB, prefetch, or capacity) that breaks down → say the rule it violates → apply the one fix the slides give for that mechanism.
```

## 7 · Keyword recall drill

```recall

```

## 8 · True / False

```tf
F | DRAM keeps its content as long as power is on, without any refresh. | False. That describes SRAM. DRAM's capacitors leak and need periodic refresh even while powered [[pp.6, 12]].
F | Allocating 1 GB of memory immediately uses 1 GB of physical DRAM. | False. No physical memory is touched until an address is first accessed [[p.20]].
F | The TLB caches data values, just like L1. | False. It caches page-table entries (virtual-to-physical translations) [[p.20]].
T | Huge pages reduce TLB pressure but can cause memory fragmentation. | True [[p.21]].
F | A stride prefetcher speeds up linked-list traversal. | False. With pointer chasing there is no address pattern to detect [[p.27]].
F | A write-back cache sends every store to DRAM immediately. | False. That is write-through. Write-back marks the line dirty and writes it out on eviction [[pp.25, 29]].
T | Caches load and evict whole 64 B lines, never single bytes. | True [[p.29]].
F | HBM gives more capacity than DDR DIMMs. | False. HBM has high bandwidth but modest capacity [[p.16]].
F | Transparent prefetching from SSDs is very effective, so storage systems should rely on it. | False. The cost of a wrong guess is too high; it is better to prefetch from the application (async I/O, pipelining) [[p.28]].
T | Adding chips in a rank (accessed at the same addresses) increases bandwidth, not latency. | True. A rank is several chips read at the same address in parallel [[p.12]].
T | Static memories keep their data as long as power is supplied. | True. Dynamic memories lose content over time even when powered [[p.6]].
F | A TCAM finds a location by its address. | False. It is associative: a location is found by a tag (content) [[p.7]].
T | A DIMM holds multiple ranks that can be accessed separately. | True [[p.12]].
F | DDR4 DIMMs give a nominal bandwidth of about 100 GB/s each. | False. DDR4 gives 12–25 GB/s per DIMM [[p.12]].
T | HBM uses access granularities larger than 512-bit cache lines. | True [[p.16]].
F | Real hardware prefetchers are complex, to be as accurate as possible. | False. They are kept simple; better accuracy needs more complexity [[p.27]].
T | Software prefetching from the application, like overlapping compute with I/O, is a good idea for storage. | True [[p.28]].
F | Caches only help to avoid accessing main memory. | False. Caching also avoids re-computing responses, accessing the storage medium and going through I/O drivers [[p.26]].
```

## 9 · What is …?

```whatis
associative (content-addressable) memory, with an example | Memory where a location is found by a tag (its content) instead of an address. Examples: TCAMs, and the TLB [[pp.7, 20]].
a dirty cache line | A line modified in the cache but not yet written back to DRAM. It is written when evicted from the LLC [[pp.29, 31]].
cache inclusivity | The property that lower cache levels (usually) also hold the data of the higher levels [[p.25]].
a non-allocating load | A special read instruction that does not bring the line into the cache [[p.31]].
cache coloring | Laying out data, using knowledge of the cache's geometry, so that addresses used together don't map to the same cache slot [[p.30]].
the page table, and who uses it | The virtual-to-physical mapping per process. It is stored in memory, managed by the OS and walked by the MMU [[p.19]].
stream prefetching | After misses on a and a+1, the hardware fetches a+2 and a+3 [[p.27]].
the meaning of each MESI letter | Modified (dirty, only copy), Exclusive (clean, only copy), Shared (clean, possibly other copies), Invalid [[p.33]].
a memory cell | The smallest storing unit; it holds one bit and is usually not directly accessible [[p.8]].
a rank | Several DRAM chips accessed at the same addresses, which increases bandwidth [[p.12]].
a bank in DRAM | Data organized in rows and columns inside a chip; a chip holds several banks for capacity [[p.12]].
next-line prefetching | After a miss on address a, the hardware fetches a+1 [[p.27]].
stride prefetching | After misses on a and a+20, the hardware fetches a+40 and a+60 [[p.27]].
virtual memory, from a program's view | The illusion of a continuous address space owned only by the process, which can grow without limit [[p.19]].
the four classic challenges of any cache | Low management overhead (invalidation), choosing its size, predictable data structures, and coherence when several caches hold the same data [[p.26]].
how to find memory-hierarchy problems in practice | Use perf tools that expose CPU performance counters [[p.34]].
```

## 10 · Calculations

```calc
Q: How many 4 KB pages does a 64 GB table need? How many 1 GB huge pages?
S: 64·2³⁰ / 2¹² = 2²⁴ ≈ **16.8 M** pages vs **64** huge pages [[p.21]].

Q: A TLB has 1 536 entries (an assumed number for practice). How much memory can it map with 4 KB pages, and with 2 MB pages?
S: 1 536 x 4 KB = **6 MB**; 1 536 x 2 MB = **3 GB**. Random access over more than 6 MB with 4 KB pages keeps missing the TLB [[pp.20–21]].

Q: A sequential scan of 10⁶ `int64` values without prefetching. How many cache lines are loaded, and what is the miss rate per element?
S: 8 MB / 64 B = **125 000** lines. 8 values per line, so 1 miss per 8 accesses = **12.5%**. This is spatial locality at work [[pp.24, 29]].

Q: Average access time: 90% of accesses hit L1 (4 cy), 7% L2 (10 cy), 2% L3 (40 cy), 1% DRAM (200 cy). What is the average? What if DRAM accesses go up to 5% (taking that share from L1)?
S: 0.9·4 + 0.07·10 + 0.02·40 + 0.01·200 = 3.6 + 0.7 + 0.8 + 2 = **7.1 cy**. With 86/7/2/5%: 3.44 + 0.7 + 0.8 + 10 = **14.9 cy**, about 2x slower from 4% more misses [[p.6]].

Q: Traversing a linked list of 10⁶ nodes of 64 B each, where every hop is a DRAM miss (80 ns), vs scanning the same 64 MB array at 20 GB/s. How long does each take?
S: List: 10⁶ x 80 ns = **80 ms**. Array: 64 MB / 20 GB/s ≈ **3.2 ms**, about 25x faster. Pointer chasing pays latency; a scan pays only bandwidth [[pp.12, 27, 34]].

Q: How many 2 MB huge pages does a 64 GB table need?
S: 64 GB / 2 MB = 2³⁶ / 2²¹ = 2¹⁵ = **32 768** pages, versus 16.8 M with 4 KB pages [[p.21]].
N: 32768 | 0

Q: A server has 16 DDR4 DIMMs at 25 GB/s each. What is the nominal total bandwidth?
S: 16 x 25 = **400 GB/s** [[p.12]].
N: 400 | 0

Q: An array of 10⁶ `int32` values is scanned once. How many 64 B cache lines are loaded?
S: 4 MB / 64 B = **62 500** lines; 16 values per line [[p.29]].
N: 62500 | 0

Q: Average access time: 95% L1 (4 cy), 3% L2 (10 cy), 1% L3 (40 cy), 1% DRAM (200 cy). What is it?
S: 3.8 + 0.3 + 0.4 + 2 = **6.5 cy**; the 1% DRAM share is almost a third of it; latencies from [[L01 p.6]].
N: 6.5 | 0.05

Q: A TLB with 1 536 entries (assumed for practice) maps 1 GB pages. How much memory can it cover?
S: 1 536 x 1 GB = **1 536 GB** = 1.5 TB, enough for any table on one server [[pp.20–21]].
N: 1536 | 0
```

## 11 · Exam-style questions (written)

```exam
Transfer | Name an application or data structure that suffers from excessive TLB misses, and say why [[p.36]].
Transfer | Name an application or data structure that benefits from prefetching in main memory [[p.36]].
Explain | Explain what issue or issues huge pages solve, and what new issue they can cause [[p.36]].
Argue | True or false, with justification: in directory-based cache coherence, a write to a cache line in Exclusive state incurs no coherence messaging overhead [[p.36]].
Explain | Explain why the storage hierarchy is designed the way it is, using temporal and spatial locality [[p.23]].
Compare | Compare write-through and write-back caches: when does data reach DRAM, and what does each cost [[p.25]]?
Argue | Is transparent prefetching from SSDs a good idea? Argue with the cost of a wrong guess [[p.28]].
Transfer | Your working set is larger than the LLC. Describe how processing in batches and combining the results can be worth the extra work [[p.34]].
```

## Read next

Primary source: Ulrich Drepper, [_What Every Programmer Should Know About Memory_](https://people.freebsd.org/~lstewart/articles/cpumemory.pdf). Read §2.1 (DRAM), §3.1–3.3 (caches) and §4.3 (TLB). It's long, so only skim those sections. Then review with the L02 cheat sheet.
