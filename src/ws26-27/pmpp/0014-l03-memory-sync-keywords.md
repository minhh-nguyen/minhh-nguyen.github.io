---
kind: lesson
course: PMPP
lecture: 03
topic: Memory spaces and synchronisation
deck: L03
lesson: 0014
title: Memory spaces and synchronisation, in 23 keywords
page_title: 0014 · Memory spaces and synchronisation in keywords
subtitle: Where your data lives decides how fast you are. When threads share it, someone has to wait.
win: You can explain the 23 keywords, trace the lecture's shared-memory reduction, answer its discussion question why not <code>break</code> when <code>threadIdx.x &gt;= m</code>?, and say for any access pattern whether it coalesces and whether a warp diverges. About 45 minutes.
cheat: l03-memory-sync.html
slides: ../../slides/03-Programming_Massively_Parallel_Processors-Memory_Spaces_and_Synchronization.pdf
prev: 0013-l02-programming-model-keywords.html
prev_title: 0013
footer: <p>Something unclear? Ask me in chat. Say I don't get X and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0015-l04-sync-across-blocks-keywords.html">0015 · Synchronisation across blocks</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
bank: 20
---

## 1 · Host and device memory

```keywords
cudamalloc | cudaMalloc | device memory | <ul class="kwb"><li>Allocates memory on the device only.</li><li>No oversubscription: it fails when the GPU is full.</li><li>The pointer must not be dereferenced on the host — <code>&#42;p</code>, <code>p&#91;i&#93;</code>, <code>p-&gt;</code> are undefined behaviour. <span class="cite">L03 pp.12–13</span></li></ul> | Host memory is just as unusable on the device, so data has to be copied explicitly. That is more work than managed memory, but you control every transfer.
memcpy | cudaMemcpy | cudaMemcpyKind | <ul class="kwb"><li>Copies data in one direction: <code>HostToDevice</code>, <code>DeviceToHost</code>, <code>DeviceToDevice</code>, <code>HostToHost</code> (a more expensive <code>std::memcpy</code>) or <code>Default</code> (direction inferred).</li><li>It is <strong>synchronous</strong>. <span class="cite">L03 p.14</span></li></ul> | Because it waits, the explicit-memory example needs no <code>cudaDeviceSynchronize()</code>.
memcpyvar | cudaMemcpy2D/3D · cudaMemcpyAsync |  | <ul class="kwb"><li>2-D and 3-D copies for strided data such as images and voxel grids;</li><li><code>Async</code> versions take a stream and return immediately. <span class="cite">L03 p.15</span></li></ul> | Async copies are what lets copying overlap with computing (lecture 04).
pcie | PCIe bottleneck |  | GPU memory 8.2 TB/s, CPU memory 768 GB/s, but a PCIe 5.0 ×16 slot only 63 GB/s — &gt;100× slower than GPU memory, and the latency is high too. <span class="cite">L03 p.16</span> | Copy in once, run many kernels, copy out once.
```

```mcq
Q: [easy] Is <code>cudaMemcpy</code> synchronous or asynchronous?
- Asynchronous, like a launch
- Synchronous
- Depends on the copy kind
A: 2
Why: It returns after the copy is done <span class="cite">L03 p.14</span>.

Q: [hard] Host code writes <code>p&#91;0&#93; = 1.0f</code> where <code>p</code> came from <code>cudaMalloc</code>. What happens?
- Undefined behaviour
- A page fault moves the page
- The write goes over PCIe
A: 1
Why: Device pointers are not dereferenceable on the host; page-fault migration is managed memory <span class="cite">L03 p.13</span>.
```

## 2 · Shared memory and barriers

```keywords
shared | shared memory | <code>&#95;&#95;shared&#95;&#95;</code> | <ul class="kwb"><li>On-chip memory that all threads of one block can access;</li><li>much faster than global memory, effectively a programmable L1 cache.</li><li>Fixed size: <code>&#95;&#95;shared&#95;&#95; float s&#91;512&#93;;</code>.</li><li>Size set at launch: <code>extern &#95;&#95;shared&#95;&#95; float s&#91;&#93;;</code> plus the 3rd launch parameter. <span class="cite">L03 p.18</span></li></ul> | The place where threads of a block swap intermediate results.
syncthreads | &#95;&#95;syncthreads() | block barrier | Every thread of the block waits at it until all threads of the block have arrived. <span class="cite">L03 p.18</span> | Necessary to ensure that all writes to shared memory have been completed, and prevent data races.
barrier | barrier | memory fence | <ul class="kwb"><li>A group of threads stops at the barrier until all of them get there.</li><li>Memory accesses are serialised across it: writes before the barrier are visible to the whole group after it. <span class="cite">L03 p.25</span></li></ul> | A barrier means both wait and now everyone sees the writes.
race | data race |  | <ul class="kwb"><li>Two threads touch the same location, at least one writes, and nothing orders them.</li><li>The result depends on timing. <span class="cite">L03 p.18</span></li></ul> | A race does not crash. It gives plausible wrong numbers that can change between runs.
deadlock | deadlock at a barrier |  | All threads in the group must reach the barrier to avoid a deadlock. If some threads leave a loop early, the others wait forever. <span class="cite">L03 pp.20, 25</span> | That is why the reduction uses <code>if(threadIdx.x &lt; m)</code> around the addition but keeps <code>&#95;&#95;syncthreads()</code> outside it.
syncvariants | &#95;&#95;syncthreads&#95;count/and/or · &#95;&#95;syncwarp(mask) |  | <ul class="kwb"><li>Block barriers that also combine a true/false predicate over the block;</li><li>and a barrier for only the warp lanes whose bit is set in <code>mask</code> (the mask must be the same for all participating lanes). <span class="cite">L03 p.26</span></li></ul> | Use the smallest barrier that does the job.
```

```mcq
Q: [easy] Who can access a block's shared memory?
- All threads of the grid
- Only the threads of that block
- Only one thread
A: 2
Why: On-chip, per block <span class="cite">L03 p.18</span>.

Q: [hard] Why does the reduction loop not <code>break</code> when <code>threadIdx.x &gt;= m</code>?
- A break would be slower
- Threads that leave never reach the barrier
- Device code cannot break
A: 2
Why: The others wait at <code>&#95;&#95;syncthreads()</code> forever: deadlock <span class="cite">L03 p.20</span>.
```

## 3 · Parallel reduction

```keywords
reduction | parallel reduction |  | <ul class="kwb"><li>Adds the top half of the values onto the bottom half and halves the number of active threads each step, until s contains the sum of all values.</li><li><code>O(log p)</code> steps.</li><li>The lecture's kernel reduces <code>blockDim.x</code> values in shared memory, from <code>2·blockDim.x</code> inputs. <span class="cite">L03 pp.17, 20</span></li></ul> | The first algorithm where threads must cooperate — and the model for scan, histogram and scalar product.
assoc | associativity | required | <ul class="kwb"><li><code>(a ⊕ b) ⊕ c = a ⊕ (b ⊕ c)</code>.</li><li>It lets you turn a chain of operations into a tree. <span class="cite">L03 pp.21–22</span></li></ul> | Without it there is no parallel reduction. Associative but <em>not</em> commutative: quaternion multiplication, square-matrix multiplication, concatenation.
comm | commutativity | for speed | <ul class="kwb"><li><code>a ⊕ b = b ⊕ a</code>.</li><li>It lets you reorder operations, e.g.</li><li><code>(a0 ⊕ a2) ⊕ (a1 ⊕ a3)</code>. <span class="cite">L03 pp.21, 23</span></li></ul> | Reordering keeps the active threads next to each other: less divergence and coalesced loads.
redcost | O(n log p / p) |  | The runtime of the synchronised tree: because of the barriers, all cores remain in use, even if they are idle. <span class="cite">L03 p.22</span> | Lecture 04 improves this to <code>O(n/p + log p)</code>.
```

```mcq
Q: [easy] Which property must an operator have for a parallel reduction?
- Commutativity
- Associativity
- A neutral element
A: 2
Why: Associativity turns the chain into a tree; commutativity only helps speed <span class="cite">L03 p.21</span>.

Q: [hard] How many loop iterations does the reduction run with <code>blockDim.x = 256</code>?
- Eight
- Seven
- Two hundred fifty-six
A: 1
Why: <code>m = 128, 64, …, 1</code> → 8 <span class="cite">L03 p.20</span>.
```

## 4 · Warps

```keywords
warp | warp | 32 threads | <ul class="kwb"><li>Each SM creates, manages, schedules, and executes threads in groups of 32.</li><li>A block is split into warps by linear thread ID. <span class="cite">L03 p.28</span></li></ul> | Warps are not part of the CUDA programming model, but a performance-relevant hardware property.
lane | lane |  | The index of a thread inside its warp (or of an element inside a SIMD vector). <span class="cite">L03 p.29</span> | <code>lane = tid % 32</code>, <code>warp = tid / 32</code>.
simt | SIMT vs SIMD |  | <ul class="kwb"><li>SIMD exposes the vector width to software.</li><li>SIMT instructions describe what one thread does, and the scheduler merges threads into warp-wide operations. <span class="cite">L03 p.28</span></li></ul> | You write ordinary per-thread code; the hardware vectorises it — as long as the threads do the same thing.
its | independent thread scheduling |  | <ul class="kwb"><li>On modern GPUs each thread in a warp has its own program counter.</li><li>Re-convergence after a branch is not guaranteed;</li><li><code>&#95;&#95;syncwarp()</code> can help. <span class="cite">L03 pp.28, 30</span></li></ul> | Never assume the 32 threads run in lockstep.
divergence | divergence |  | <ul class="kwb"><li>Threads of one warp take different paths.</li><li>Only threads doing the same operation run together;</li><li>the others sit idle. <span class="cite">L03 p.30</span></li></ul> | Branching on <code>blockIdx</code> is free. Branching on data or on <code>threadIdx.x % 2</code> wastes half the warp.
wavefront | wavefront / sub-group |  | <ul class="kwb"><li>AMD's equivalent of a warp (64 threads on GCN/RDNA).</li><li>OpenCL calls it a sub-group, and its size is not in the specification. <span class="cite">L03 pp.23, 29</span></li></ul> | Knowing the target's sub-group size matters for performance.
```

```mcq
Q: [easy] How many threads form a warp?
- Sixteen
- Sixty-four
- Thirty-two
A: 3
Why: AMD wavefronts have 64 <span class="cite">L03 pp.28–29</span>.

Q: [hard] Block 8 × 8. Which warp holds thread <code>(x = 3, y = 5)</code>?
- Warp one
- Warp five
- Warp three
A: 1
Why: Linear ID <code>3 + 5·8 = 43</code>, <code>43 / 32 = 1</code> <span class="cite">L03 p.28</span>.
```

## 5 · Coalescing and memory spaces

```keywords
coalescing | coalescing |  | <ul class="kwb"><li>Global memory is accessed in aligned 32-, 64- or 128-byte transactions (the low 5/6/7 address bits are zero).</li><li>Threads read words of 1, 2, 4, 8 or 16 bytes.</li><li>When a warp reads correctly aligned, consecutive words, the hardware merges them. <span class="cite">L03 p.31</span></li></ul> | Example from the slide: 32 floats at <code>0x800…0x87f</code> → one transaction. Unaligned or scattered reads need more; fix with padding or transposed layouts.
spaces | global · shared · local memory |  | <ul class="kwb"><li>Global: device RAM, all threads.</li><li>Shared: on-chip, one block.</li><li>Local: also device RAM but private to one thread, interleaved so it still coalesces;</li><li>used for arrays in non-unrollable loops, the stack and register spills. <span class="cite">L03 p.32</span></li></ul> | Local does not mean fast.
other | constant · texture · surface · one address space |  | <ul class="kwb"><li>Further memory spaces the lecture skips.</li><li>On modern GPUs, all global and host memory is in the same 64-bit address space. <span class="cite">L03 p.32</span></li></ul> | One address space is what lets <code>cudaMemcpyDefault</code> infer the direction.
```

```mcq
Q: [easy] Where does CUDA <em>local</em> memory physically live?
- In device memory
- In registers only
- In shared memory
A: 1
Why: Private per thread, but in device RAM <span class="cite">L03 p.32</span>.

Q: [hard] A warp reads floats at a stride of 32 floats. How many 128-byte transactions?
- One
- Four
- Thirty-two
A: 3
Why: Every lane lands in a different 128-byte segment <span class="cite">L03 p.31</span>.
```

<h2 id="more-mcq">6 · More multiple choice</h2>

<p>Click an option. Ten extra questions across the whole lecture.</p>

```mcq
Q: [easy] A warp of 32 threads reads one aligned, consecutive <code>float</code> each. How many bytes is that?
- 128 bytes
- 32 bytes
- 64 bytes
A: 1
Why: <code>32 · 4 = 128</code>: one transaction <span class="cite">L03 p.31</span>.

Q: [easy] Which memory space is private to one thread?
- Local memory
- Shared memory
- Global memory
A: 1
Why: Local memory also lives in device RAM <span class="cite">L03 p.32</span>.

Q: [easy] How wide is an AMD wavefront on GCN/RDNA?
- 64 threads
- 32 threads
- 16 threads
A: 1
Why: NVIDIA: 32, AMD: 64 <span class="cite">L03 pp.28–29</span>.

Q: [easy] What is guaranteed for writes made <em>before</em> a barrier?
- They are visible to the whole group after it
- They reach global memory at once
- They are discarded
A: 1
Why: Memory accesses are serialised across a barrier <span class="cite">L03 p.25</span>.

Q: [easy] Which call makes all threads of a block wait for each other?
- <code>&#95;&#95;syncthreads()</code>
- <code>cudaDeviceSynchronize()</code>
- <code>&#95;&#95;syncwarp()</code>
A: 1
Why: <code>cudaDeviceSynchronize()</code> is a host call <span class="cite">L03 p.18</span>.

Q: [hard] The lecture's reduction runs with <code>blockDim.x = 512</code>. How many loop iterations?
- 9
- 8
- 10
A: 1
Why: <code>m = 256, 128, …, 1</code> is <code>log₂ 512 = 9</code> steps <span class="cite">L03 p.20</span>.

Q: [hard] A 1-D block has 100 threads. How many warps does it get?
- 4
- 3
- 5
A: 1
Why: <code>⌈100/32⌉ = 4</code>; the last warp is only partly filled <span class="cite">L03 p.28</span>.

Q: [hard] A warp reads 32 floats starting <em>one float</em> after a 128-byte boundary. How many 128-byte transactions?
- 2
- 1
- 32
A: 1
Why: The 128 bytes straddle two aligned segments <span class="cite">L03 p.31</span>.

Q: [hard] What does associativity give a parallel reduction?
- It turns a chain of operations into a tree
- It lets threads read in any order from global memory
- It makes float addition exact
A: 1
Why: Commutativity is the one that reorders operands <span class="cite">L03 pp.21–22</span>.

Q: [hard] Why do threads that no longer add anything still execute <code>&#95;&#95;syncthreads()</code> in the reduction?
- A barrier needs every thread of the block, or it deadlocks
- They must write to global memory
- The compiler forbids early exit
A: 1
Why: All threads in the group must reach the barrier <span class="cite">L03 pp.20, 25</span>.
```

<h2 id="recall">7 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
cudaMalloc | Device-only memory; host dereference is UB.
cudaMemcpy | Direction enum; synchronous, so no device sync needed.
cudaMemcpy2D/3D · cudaMemcpyAsync | Strided copies; async copies in a stream.
PCIe bottleneck | 63 GB/s vs 8.2 TB/s → minimise transfers.
shared memory | Fast on-chip memory per block; static or extern dynamic.
&#95;&#95;syncthreads() | Block-wide barrier.
barrier | Wait for all + writes become visible.
data race | Unordered conflicting accesses → timing-dependent result.
deadlock at a barrier | Some threads skip the barrier → the rest wait forever.
&#95;&#95;syncthreads&#95;count/and/or · &#95;&#95;syncwarp(mask) | Barrier + vote; warp-level barrier with lane mask.
parallel reduction | Tree: top half onto bottom half, log p steps.
associativity | Regrouping allowed → chain becomes tree.
commutativity | Reordering allowed → neighbouring threads stay active.
O(n log p / p) | Synchronised tree cost.
warp | 32 threads by linear ID, scheduled together.
lane | Thread's index in its warp.
SIMT vs SIMD | SIMD: width visible; SIMT: per-thread code merged by hardware.
independent thread scheduling | Per-thread program counter; no guaranteed lockstep.
divergence | Different paths in one warp → idle lanes.
wavefront / sub-group | AMD 64-thread warp; OpenCL sub-group.
coalescing | Aligned consecutive words in a warp → one transaction.
global · shared · local memory | Global = device RAM, all; shared = on-chip, block; local = device RAM, one thread.
constant · texture · surface · one address space | Other spaces exist; host + device share one 64-bit address space.
```

<h2 id="tf">8 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
T | [easy] Dereferencing a <code>cudaMalloc</code> pointer in host code is undefined behaviour. | True. <span class="cite">L03 p.13</span>
F | [easy] Shared memory is slower than global memory. | False. It is on-chip and much faster <span class="cite">L03 p.18</span>.
F | [easy] <code>&#95;&#95;syncthreads()</code> synchronises all threads of the grid. | False. Only the current block <span class="cite">L03 p.18</span>.
T | [easy] Warps are formed from consecutive linear thread IDs. | True. Not from <code>threadIdx.x</code> alone <span class="cite">L03 p.28</span>.
T | [easy] <code>cudaMemcpyHostToHost</code> is just a more expensive <code>std::memcpy</code>. | True. <span class="cite">L03 p.14</span>
F | [easy] <code>cudaMalloc</code> allocates memory on the host. | False. It allocates on the device only <span class="cite">L03 pp.12–13</span>.
T | [easy] An NVIDIA warp has 32 threads. | True. The SM schedules threads in groups of 32 <span class="cite">L03 p.28</span>.
F | [easy] Shared memory can be accessed by all blocks of the grid. | False. Only by the threads of <em>one</em> block <span class="cite">L03 p.18</span>.
T | [easy] <code>cudaMemcpyAsync</code> takes a stream and returns immediately. | True. The synchronous <code>cudaMemcpy</code> does not <span class="cite">L03 p.15</span>.
F | [easy] Local memory is physically on chip next to the ALUs. | False. It lives in device RAM; it is only <em>private</em> to a thread <span class="cite">L03 p.32</span>.
T | [hard] Writes to shared memory before <code>&#95;&#95;syncthreads()</code> are visible to the whole block after it. | True. The barrier acts as a memory fence <span class="cite">L03 p.25</span>.
F | [hard] A parallel reduction requires a commutative operator. | False. Associativity is required; commutativity only helps performance <span class="cite">L03 p.21</span>.
F | [hard] On modern GPUs, the 32 threads of a warp are guaranteed to run in lockstep. | False. Independent thread scheduling <span class="cite">L03 p.28</span>.
F | [hard] Branching on <code>blockIdx.x</code> causes warp divergence. | False. The whole block takes the same path <span class="cite">L03 p.30</span>.
F | [hard] Local memory is fast because it is private to one thread. | False. It lives in device memory <span class="cite">L03 p.32</span>.
F | [hard] On modern GPUs, threads of a warp are guaranteed to re-converge after every branch. | False. Independent thread scheduling gives no such guarantee <span class="cite">L03 pp.28, 30</span>.
T | [hard] For <code>&#95;&#95;syncwarp(mask)</code> all participating lanes must pass the same mask. | True. The mask names the lanes that take part <span class="cite">L03 p.26</span>.
T | [hard] A PCIe 5.0 ×16 link is more than 100× slower than the GPU's own memory. | True. 63 GB/s against 8.2 TB/s <span class="cite">L03 p.16</span>.
F | [hard] Associativity alone allows a reduction to reorder its operands freely. | False. Associativity regroups; reordering needs commutativity <span class="cite">L03 pp.21–23</span>.
T | [hard] In a barrier-synchronised tree reduction, idle threads still take part in the barrier. | True. All cores remain in use, even if they are idle <span class="cite">L03 p.22</span>.
```

<h2 id="whatis">9 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] shared memory? | On-chip memory, accessible by all threads of one block; much faster than global memory, effectively a programmable L1 cache <span class="cite">L03 p.18</span>.
[easy] a barrier? | A point where a group of threads waits until all of them have arrived; memory writes before it are visible to the group after it <span class="cite">L03 p.25</span>.
[easy] a warp? | A group of 32 threads with consecutive linear IDs that an SM schedules and executes together <span class="cite">L03 p.28</span>.
[easy] a lane? | The index of a thread within its warp <span class="cite">L03 p.29</span>.
[easy] a data race? | Unordered accesses of two threads to the same location, at least one a write; the result depends on timing <span class="cite">L03 p.18</span>.
[easy] <code>cudaMalloc</code>? | Allocates memory on the device only; no oversubscription; the pointer must not be dereferenced on the host <span class="cite">L03 pp.12–13</span>.
[easy] <code>cudaMemcpy</code>? | A synchronous copy in one direction (HostToDevice, DeviceToHost, DeviceToDevice, HostToHost, or Default = inferred) <span class="cite">L03 p.14</span>.
[easy] the PCIe bottleneck? | The host–device link: 63 GB/s against 8.2 TB/s on the GPU, so copies are expensive and should be minimised <span class="cite">L03 p.16</span>.
[easy] a wavefront? | AMD's equivalent of a warp: 64 threads on GCN/RDNA; OpenCL calls it a sub-group <span class="cite">L03 pp.23, 29</span>.
[easy] <code>extern &#95;&#95;shared&#95;&#95; float s&#91;&#93;;</code>? | Dynamic shared memory: the size is the 3rd launch parameter, not part of the declaration <span class="cite">L03 p.18</span>.
[hard] the difference between SIMD and SIMT? | SIMD exposes the vector width to software; SIMT instructions describe a single thread and the scheduler coalesces threads into warp-wide operations <span class="cite">L03 p.28</span>.
[hard] independent thread scheduling? | Each thread of a warp has its own program counter, so threads can interleave finely; re-convergence after branches is not guaranteed <span class="cite">L03 pp.28, 30</span>.
[hard] coalescing? | Merging the loads/stores of a warp into few aligned 32/64/128-byte transactions, possible when threads access correctly aligned, consecutive words <span class="cite">L03 p.31</span>.
[hard] local memory? | Per-thread memory that lives in device RAM, interleaved for coalescing; used for non-unrollable arrays, the stack and register spills <span class="cite">L03 p.32</span>.
[hard] the role of commutativity in a reduction? | It is not required, but it allows reordering so active threads stay contiguous — less divergence, better coalescing <span class="cite">L03 pp.21, 23</span>.
[hard] <code>&#95;&#95;syncthreads&#95;count/and/or</code>? | Block barriers that also combine a predicate over the whole block (count, all true, any true) <span class="cite">L03 p.26</span>.
[hard] associativity versus commutativity? | Associativity: <code>(a⊕b)⊕c = a⊕(b⊕c)</code> → regroup into a tree. Commutativity: <code>a⊕b = b⊕a</code> → reorder operands <span class="cite">L03 pp.21–23</span>.
[hard] the cost <code>O(n log p / p)</code> of the synchronised tree? | <code>p</code> threads, <code>log p</code> steps over <code>n/p</code> values each, all cores kept busy or idle at barriers <span class="cite">L03 p.22</span>.
[hard] a memory transaction of 32, 64 or 128 bytes? | An aligned chunk of global memory (low 5/6/7 address bits zero) that the hardware fetches in one go; coalescing means a warp's accesses fall into as few as possible <span class="cite">L03 p.31</span>.
[hard] a register spill? | When a thread needs more registers than available, the excess lives in local memory (device RAM) <span class="cite">L03 p.32</span>.
```

<h2 id="calc">10 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] Copy 48.77 MB over PCIe 5.0 ×16 (63 GB/s). How long?
S: <code>48.77 / 63,000 s ≈ 0.77 ms</code> <span class="cite">L03 p.16</span>.

Q: [easy] Block 32 × 32. How many warps?
S: <code>1024 / 32 = 32</code> — one per row <span class="cite">L03 p.28</span>.

Q: [easy] Reduce <code>&#91;3, 1, 4, 1, 5, 9, 2, 6&#93;</code> by adding the top half onto the bottom half. Array after the first step?
S: <code>&#91;8, 10, 6, 7&#93;</code> (3+5, 1+9, 4+2, 1+6) <span class="cite">L03 p.20</span>.

Q: [easy] <code>blockDim.x = 256</code>. How many values of <code>a</code> does one block of the lecture's reduction kernel sum?
S: <code>2 · 256 = 512</code>: each thread loads two <span class="cite">L03 pp.17–18</span>.

Q: [easy] Block 32 × 32. Warp and lane of thread <code>(x = 10, y = 2)</code>?
S: ID <code>10 + 2·32 = 74</code> → warp 2, lane 10 <span class="cite">L03 p.28</span>.

Q: [easy] Copy 4 MiB (<code>2²⁰</code> floats) over PCIe 5.0 ×16 (63 GB/s). How long?
S: <code>4,194,304 B / 63·10⁹ B/s ≈ 67 µs</code> <span class="cite">L03 p.16</span>.

Q: [easy] A 1-D block with 100 threads. How many warps, and how many lanes of the last warp are active?
S: <code>⌈100/32⌉ = 4</code> warps; the last warp has <code>100 − 96 = 4</code> active lanes <span class="cite">L03 p.28</span>.

Q: [easy] Add the top half onto the bottom half of <code>&#91;2, 4, 6, 8, 10, 12, 14, 16&#93;</code>. Array after the first step, and the final result?
S: <code>&#91;12, 16, 20, 24&#93;</code> → <code>&#91;32, 40&#93;</code> → <code>&#91;72&#93;</code>; the sum is 72 <span class="cite">L03 p.20</span>.

Q: [easy] <code>blockDim.x = 128</code>. Loop iterations of the reduction?
S: <code>log₂ 128 = 7</code> <span class="cite">L03 p.20</span>.

Q: [easy] GPU memory 8.2 TB/s, PCIe 63 GB/s. How many times slower is PCIe?
S: <code>8200 / 63 ≈ 130×</code> <span class="cite">L03 p.16</span>.

Q: [hard] <code>blockDim.x = 256</code>. How many <code>&#95;&#95;syncthreads()</code> does each thread of the reduction kernel execute?
S: 1 after loading + 8 in the loop = 9 <span class="cite">L03 p.17</span>.

Q: [hard] Finish the reduction of <code>&#91;8, 10, 6, 7&#93;</code>: values after each remaining step, and the final sum?
S: <code>m = 2</code>: <code>&#91;14, 17&#93;</code>; <code>m = 1</code>: <code>&#91;31&#93;</code>. Check: 3+1+4+1+5+9+2+6 = 31 <span class="cite">L03 p.20</span>.

Q: [hard] A warp reads floats at <code>base + 8·lane</code> bytes, <code>base</code> 128-byte aligned. How many 128-byte transactions?
S: The warp spans 256 bytes → 2; half of the fetched bytes are wasted <span class="cite">L03 p.31</span>.

Q: [hard] A warp reads 32 consecutive floats starting at byte <code>0x804</code>. How many aligned 32-byte segments are touched?
S: Bytes 2052–2179 → segments 64 to 68 → 5, instead of 4 for an aligned access <span class="cite">L03 p.31</span>.

Q: [hard] Block <code>dim3(16, 16)</code>. Which rows of the block does warp 3 cover?
S: IDs 96–127 → rows <code>y = 6</code> and <code>y = 7</code>. With 16-wide blocks a warp covers two half-rows <span class="cite">L03 p.28</span>.

Q: [hard] Time to move 1 GB through GPU memory (8.2 TB/s) versus through PCIe (63 GB/s)?
S: GPU memory: <code>10⁹ / 8.2·10¹² ≈ 0.12 ms</code>; PCIe: <code>10⁹ / 63·10⁹ ≈ 15.9 ms</code> <span class="cite">L03 p.16</span>.

Q: [hard] A warp reads floats at <code>base + 16·lane</code> bytes (stride of 4 floats), <code>base</code> 128-byte aligned. How many 128-byte transactions?
S: The warp spans <code>32·16 = 512</code> bytes: <code>4</code> transactions instead of 1 <span class="cite">L03 p.31</span>.

Q: [hard] Block <code>(8, 8, 2)</code>, thread <code>(x=7, y=7, z=1)</code>. Linear ID, warp and lane?
S: <code>7 + 7·8 + 1·64 = 127</code> → warp <code>3</code>, lane <code>31</code> <span class="cite">L03 pp.28–29</span>.

Q: [hard] Each block reduces <code>2·blockDim.x</code> inputs, <code>blockDim.x = 256</code>. How many blocks for <code>n = 2²⁰</code>?
S: <code>2²⁰ / 512 = 2048</code> blocks <span class="cite">L03 p.20</span>.

Q: [hard] <code>n = 2²⁰</code>, <code>p = 2¹⁰</code>. Evaluate <code>n·log₂p / p</code> and compare with the serial <code>n</code>.
S: <code>2²⁰·10 / 2¹⁰ = 10,240</code> steps against <code>1,048,576</code>: about <code>100×</code> fewer <span class="cite">L03 p.22</span>.
```

<h2 id="code">11 · Read the code</h2>

<p>Short snippets only — a few lines each. Say what they do or what is wrong, then open the answer.</p>

```code
Q: [easy] What is the size of <code>s</code>?<pre><code>extern &#95;&#95;shared&#95;&#95; float s&#91;&#93;;&#10;// launched as kernel&lt;&lt;&lt;g, 256, 256 &#42; sizeof(float)&gt;&gt;&gt;</code></pre>
S: 256 floats per block, set by the 3rd launch parameter <span class="cite">L03 p.18</span>.

Q: [easy] Why the barrier?<pre><code>s&#91;threadIdx.x&#93; = a&#91;threadIdx.x&#93;;&#10;&#95;&#95;syncthreads();&#10;float right = s&#91;threadIdx.x + 1&#93;;</code></pre>
S: Without it, a thread could read <code>s&#91;threadIdx.x + 1&#93;</code> before its neighbour has written it (data race) <span class="cite">L03 p.18</span>.

Q: [easy] Do threads of one warp diverge here?<pre><code>if(blockIdx.x == 0)&#10;	do&#95;a();&#10;else&#10;	do&#95;b();</code></pre>
S: No — all threads of a block, and so of every warp, take the same branch <span class="cite">L03 p.30</span>.

Q: [easy] Do they diverge here?<pre><code>if(threadIdx.x % 2 == 0)&#10;	do&#95;a();&#10;else&#10;	do&#95;b();</code></pre>
S: Yes — even and odd lanes take different paths; the warp runs both, half idle each time <span class="cite">L03 p.30</span>.

Q: [easy] Coalesced?<pre><code>auto i = blockIdx.x &#42; blockDim.x + threadIdx.x;&#10;out&#91;i&#93; = in&#91;i&#93;;</code></pre>
S: Yes — consecutive lanes read consecutive 4-byte words <span class="cite">L03 p.31</span>.

Q: [easy] How many bytes?<pre><code>&#95;&#95;shared&#95;&#95; float s&#91;512&#93;;</code></pre>
S: <code>512 · 4 = 2048</code> bytes of shared memory per block.

Q: [easy] What is wrong?<pre><code>// all threads of the block&#10;s&#91;0&#93; += s&#91;threadIdx.x&#93;;</code></pre>
S: A data race: all threads read and write <code>s&#91;0&#93;</code> with nothing ordering them. The result depends on timing.

Q: [easy] Does the warp diverge?<pre><code>if(threadIdx.x &lt; 32) do&#95;a(); else do&#95;b();   // 1-D block</code></pre>
S: No: the condition is constant within each warp (warp 0 takes <code>do&#95;a</code>, others <code>do&#95;b</code>).

Q: [easy] Is the read coalesced?<pre><code>auto v = in&#91;threadIdx.x &#42; 32&#93;;</code></pre>
S: No: stride of 32 floats = 128 bytes between neighbouring lanes, so each lane hits a different transaction (32 instead of 1).

Q: [easy] What does this copy?<pre><code>cudaMemcpy(dst, src, bytes, cudaMemcpyDefault);</code></pre>
S: The direction is inferred from the pointer addresses (one address space on modern GPUs). <span class="cite">L03 pp.14, 32</span>

Q: [hard] What happens?<pre><code>for(auto m = blockDim.x / 2; m &gt;= 1; m /= 2)&#10;{&#10;	if(threadIdx.x &gt;= m) break;&#10;	s&#91;threadIdx.x&#93; += s&#91;threadIdx.x + m&#93;;&#10;	&#95;&#95;syncthreads();&#10;}</code></pre>
S: Deadlock: threads that break never reach the barrier, the others wait forever <span class="cite">L03 p.20</span>.

Q: [hard] What is missing?<pre><code>s&#91;threadIdx.x&#93; = a&#91;threadIdx.x&#93; + a&#91;threadIdx.x + blockDim.x&#93;;&#10;for(auto m = blockDim.x / 2; m &gt;= 1; m /= 2)&#10;{&#10;	if(threadIdx.x &lt; m) s&#91;threadIdx.x&#93; += s&#91;threadIdx.x + m&#93;;&#10;	&#95;&#95;syncthreads();&#10;}</code></pre>
S: A <code>&#95;&#95;syncthreads()</code> after the load. Otherwise the first step can read <code>s&#91;threadIdx.x + m&#93;</code> before it is written <span class="cite">L03 p.17</span>.

Q: [hard] Coalesced? (row-major image, width <code>w</code>)<pre><code>auto x = blockIdx.y &#42; blockDim.y + threadIdx.y;&#10;auto y = blockIdx.x &#42; blockDim.x + threadIdx.x;&#10;v = img&#91;x + y &#42; w&#93;;</code></pre>
S: No — x and y are swapped, so consecutive lanes are <code>w</code> words apart: one transaction per lane <span class="cite">L03 p.31</span>.

Q: [hard] Why is this barrier dangerous?<pre><code>if(threadIdx.x &lt; 32)&#10;{&#10;	s&#91;threadIdx.x&#93; &#42;= 2;&#10;	&#95;&#95;syncthreads();&#10;}</code></pre>
S: Only 32 threads reach it; the barrier must be reached by all threads of the block → deadlock / undefined behaviour <span class="cite">L03 p.25</span>.

Q: [hard] Which memory space will <code>tmp</code> probably end up in, and why?<pre><code>float tmp&#91;64&#93;;&#10;for(int k = 0; k &lt; n; ++k)   // n unknown at compile time&#10;	tmp&#91;k % 64&#93; += x&#91;k&#93;;</code></pre>
S: Local memory: an array indexed in a loop that cannot be unrolled cannot live in registers, so it goes to per-thread device memory <span class="cite">L03 p.32</span>.

Q: [hard] What is wrong?<pre><code>if(threadIdx.x % 2 == 0)&#10;{&#10;	x = s&#91;threadIdx.x&#93;;&#10;	&#95;&#95;syncthreads();&#10;}</code></pre>
S: Only half of the threads reach the barrier: deadlock or undefined behaviour. All threads of the block must reach it.

Q: [hard] What is missing in the reduction loop?<pre><code>for(auto m = blockDim.x / 2; m &gt;= 1; m /= 2)&#10;{&#10;	if(threadIdx.x &lt; m) s&#91;threadIdx.x&#93; += s&#91;threadIdx.x + m&#93;;&#10;}</code></pre>
S: A <code>&#95;&#95;syncthreads()</code> at the end of each iteration: otherwise some threads read values that other threads have not yet written in the previous step.

Q: [hard] Which lanes take part?<pre><code>&#95;&#95;syncwarp(0x0000ffff);</code></pre>
S: Lanes 0–15 (the 16 low bits are set). All of those lanes must call it with the same mask. <span class="cite">L03 p.26</span>

Q: [hard] What goes wrong?<pre><code>extern &#95;&#95;shared&#95;&#95; float s&#91;&#93;;&#10;k&lt;&lt;&lt;g, b&gt;&gt;&gt;(…);   // 3rd parameter omitted</code></pre>
S: Zero bytes of dynamic shared memory are reserved, so any access to <code>s&#91;i&#93;</code> is out of bounds. The size is the 3rd launch parameter. <span class="cite">L03 p.18</span>

Q: [hard] How many 128-byte transactions does a warp need?<pre><code>struct P { float x, y, z; };&#10;auto v = p&#91;i&#93;.x;   // i = global thread index</code></pre>
S: Neighbouring lanes are <code>12</code> bytes apart: <code>32·12 = 384</code> bytes → <code>3</code> transactions instead of 1 for 128 useful bytes. <span class="cite">L03 p.31</span>
```

<h2 id="exam">12 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Explain.</strong> What is a data race? Give an example from a shared-memory reduction <span class="cite">L03 p.18</span>.
[easy] <strong>Explain.</strong> Static vs dynamic shared memory, and how the size of the dynamic array is set <span class="cite">L03 p.18</span>.
[easy] <strong>Explain.</strong> The PCIe bottleneck, with numbers, and the design rule that follows <span class="cite">L03 p.16</span>.
[easy] <strong>Compare.</strong> Global, shared and local memory: where each lives, who can use it, when local memory is used <span class="cite">L03 p.32</span>.
[easy] <strong>Argue.</strong> Two reasons to use <code>cudaMalloc</code> + <code>cudaMemcpy</code> even though managed memory is easier <span class="cite">L03 p.16</span>.
[easy] <strong>Explain.</strong> The usual <code>cudaMalloc</code> → <code>cudaMemcpy</code> → kernel → <code>cudaMemcpy</code> workflow. Why must the device pointer not be dereferenced on the host <span class="cite">L03 pp.12–14</span>?
[easy] <strong>Explain.</strong> What is a warp, how is a block split into warps, and what is a lane <span class="cite">L03 pp.28–29</span>?
[easy] <strong>Explain.</strong> What is coalescing? State transaction sizes, alignment and word sizes <span class="cite">L03 p.31</span>.
[easy] <strong>Explain.</strong> What does <code>&#95;&#95;syncthreads()</code> guarantee, and how can it cause a deadlock <span class="cite">L03 pp.18, 25</span>?
[easy] <strong>Explain.</strong> Where does the data of the block reduction live, and why is shared memory a good fit <span class="cite">L03 pp.18–20</span>?
[hard] <strong>Explain.</strong> In the lecture's reduction kernel, why is there a barrier after the load and another one in the loop? What goes wrong without each <span class="cite">L03 pp.17–20</span>?
[hard] <strong>Explain.</strong> Why must the loop not <code>break</code> for <code>threadIdx.x &gt;= m</code>? Use the words barrier and deadlock <span class="cite">L03 pp.19–20</span>.
[hard] <strong>Compare.</strong> What do associativity and commutativity each give a parallel reduction? Name an operation that is associative but not commutative <span class="cite">L03 pp.21–23</span>.
[hard] <strong>Compute and explain.</strong> <code>blockDim = (16, 16)</code>: warp and lane of thread <code>(5, 3)</code>. Do the lanes of its warp read consecutive addresses of a 4032-wide row-major image? What does that mean for coalescing <span class="cite">L03 pp.28, 31</span>?
[hard] <strong>Explain.</strong> SIMD vs SIMT, and what independent thread scheduling changes for code that assumes lockstep <span class="cite">L03 pp.28, 30</span>.
[hard] <strong>Compute and explain.</strong> Block <code>(8, 8, 2)</code>: warp and lane of thread <code>(7, 7, 1)</code>; how many warps does the block have <span class="cite">L03 pp.28–29</span>?
[hard] <strong>Explain.</strong> What changed with independent thread scheduling, why is re-convergence not guaranteed, and what does <code>&#95;&#95;syncwarp</code> do <span class="cite">L03 pp.28–30</span>?
[hard] <strong>Derive.</strong> Why does the synchronised tree reduction cost <code>O(n log p / p)</code>, and what happens to the idle threads <span class="cite">L03 pp.20–22</span>?
[hard] <strong>Argue.</strong> A warp reads an array of 12-byte structs, field <code>x</code> only. How many transactions, why, and how would you change the layout <span class="cite">L03 p.31</span>?
[hard] <strong>Compare.</strong> Warp, wavefront and sub-group; SIMD and SIMT: what each term means and who uses it <span class="cite">L03 pp.23, 28–29</span>.
```

## Read next

<p>Primary source: <a href="https://docs.nvidia.com/cuda/cuda-c-programming-guide/#shared-memory">CUDA Programming Guide — Shared Memory</a> and the Best Practices Guide section on <a href="https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/#coalesced-access-to-global-memory">coalesced access</a>. Applied practice: lessons <a href="0004-shared-memory-and-reduction.html">0004</a> and <a href="0005-warps-divergence-coalescing.html">0005</a>. Then review with the <a href="../reference/l03-memory-sync.html">L03 cheat sheet</a>.</p>
