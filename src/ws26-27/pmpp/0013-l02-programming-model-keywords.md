---
kind: lesson
course: PMPP
lecture: 02
topic: The CUDA programming model
deck: L02
lesson: 0013
title: The CUDA programming model, in 17 keywords
page_title: 0013 · The CUDA programming model in keywords
subtitle: You write the code for one thread. The hardware runs it millions of times, each copy with its own index.
win: You can explain the 17 keywords, annotate every line of the lecture's <code>vector&#95;addition&#95;kernel</code> example, say why the bounds check and <code>cudaDeviceSynchronize()</code> are there, and translate CUDA terms into OpenCL. About 40 minutes.
cheat: l02-programming-model.html
slides: ../../slides/02-Programming_Massively_Parallel_Processors-Programming_Model.pdf
prev: 0012-l01-introduction-keywords.html
prev_title: 0012
footer: <p>Something unclear? Ask me in chat. Say I don't get X and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0014-l03-memory-sync-keywords.html">0014 · Memory spaces and synchronisation</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
bank: 20
---

## 1 · What CUDA is

```keywords
gpgpu | GPGPU | general-purpose computing on GPUs | <ul class="kwb"><li>Using graphics chips for non-graphics work.</li><li>Before 2001: fixed-function pipelines.</li><li>2001: programmable vertex and pixel pipelines.</li><li>2003: high-level shading languages and the first GPGPU numerics.</li><li>2007: CUDA.</li><li>2008: OpenCL 1.0. <span class="cite">L02 p.9</span></li></ul> | GPGPU-specific languages let non-graphics programmers use GPUs — that is where this course starts.
cuda | CUDA | platform + scalable model | A general-purpose parallel computing platform (libraries, middleware, a C++-based language, a compiler) and a <em>scalable</em> programming model: the same program runs on embedded GPUs with hundreds of cores and on data-center GPUs with thousands. <span class="cite">L02 p.12</span> | You write for the model, not for one chip. CUDA is NVIDIA-only; OpenCL has equivalents and also runs on CPUs and FPGAs.
abstractions | three key abstractions |  | A hierarchy of thread groups, shared memories, and barrier synchronisation. <span class="cite">L02 p.12</span> | Every later lecture is one of these: indexing (L02), shared memory and barriers (L03), synchronisation across blocks (L04).
kernel | kernel | <code>&#95;&#95;global&#95;&#95;</code> | <ul class="kwb"><li>A function marked <code>&#95;&#95;global&#95;&#95;</code> that runs on the GPU (the <em>device</em>), executed by many threads.</li><li>The CPU is the <em>host</em>.</li><li>OpenCL: <code>&#95;&#95;kernel</code>, thread → work item, CUDA core → processing element. <span class="cite">L02 p.15</span></li></ul> | A kernel is written from one thread's point of view. The loop over the data disappears into the launch.
```

```mcq
Q: [easy] Which keyword marks a kernel?
- <code>&#95;&#95;device&#95;&#95;</code>
- <code>&#95;&#95;global&#95;&#95;</code>
- <code>&#95;&#95;shared&#95;&#95;</code>
A: 2
Why: OpenCL uses <code>&#95;&#95;kernel</code> <span class="cite">L02 p.15</span>.

Q: [easy] What are CUDA's three key abstractions?
- Thread groups, shared memories, barriers
- Streams, events, graphs
- Kernels, pointers, copies
A: 1
Why: The slide's definition of CUDA <span class="cite">L02 p.12</span>.
```

## 2 · Threads, blocks, grids

```keywords
builtins | built-in variables | threadIdx · blockIdx · blockDim · gridDim | <ul class="kwb"><li><code>threadIdx</code>: index of the thread in its block.</li><li><code>blockIdx</code>: index of the block in the grid.</li><li><code>blockDim</code>, <code>gridDim</code>: their sizes.</li><li>They exist only in code that runs on the device. <span class="cite">L02 p.16</span></li></ul> | They are how a thread finds out which piece of data is its own.
dim3 | uint3 / dim3 |  | <ul class="kwb"><li>Indices are <code>uint3</code>, sizes are <code>dim3</code>.</li><li><code>dim3</code> is the same as <code>uint3</code>, except that unspecified components are set to 1. <span class="cite">L02 p.16</span></li></ul> | <code>dim3(64)</code> means 64 × 1 × 1. A 0 would mean no threads at all.
hier | grid of blocks of threads |  | <ul class="kwb"><li>Threads form blocks, blocks form a grid;</li><li>each level can be 1-D, 2-D or 3-D.</li><li>The 3-D indices are mostly for convenience and historical reasons: 1-D buffers, 2-D textures, 3-D voxel grids. <span class="cite">L02 p.19</span></li></ul> | Pick the dimension that matches your data: 2-D for images, 1-D for arrays.
sm | streaming multiprocessor | SM | <ul class="kwb"><li>The GPU is built from many SMs.</li><li>Threads on one SM share an L1 cache, shared memory and cheap synchronisation primitives. <span class="cite">L02 p.18</span></li></ul> | That is why blocks exist: a block runs on one SM, so its threads can cooperate. Threads of different blocks cannot.
guard | global index + bounds check |  | <ul class="kwb"><li><code>i = blockIdx.x · blockDim.x + threadIdx.x</code> rebuilds a linear index.</li><li><code>if(i &gt;= n) return;</code> stops threads with no data. <span class="cite">L02 p.20</span></li></ul> | The thread count is always a multiple of <code>blockDim.x</code>, so there are usually a few more threads than elements. Without the check they write out of bounds.
datapar | data vs task parallelism |  | <ul class="kwb"><li>Data parallelism: the same operation on many data elements (one thread per element).</li><li>Task parallelism: different tasks at the same time. <span class="cite">L02 pp.20–21</span></li></ul> | Kernels are data-parallel. CUDA's task parallelism comes from streams (lecture 04).
```

```mcq
Q: [easy] What does <code>dim3 b(8, 4);</code> give as <code>b.z</code>?
- Zero
- Four
- One
A: 3
Why: Unspecified components are set to 1 <span class="cite">L02 p.16</span>.

Q: [hard] <code>&lt;&lt;&lt;10, 128&gt;&gt;&gt;</code> for <code>n = 1200</code>. How many threads fail the bounds check?
- Eighty threads
- No threads
- One hundred twenty-eight
A: 1
Why: <code>1280 − 1200 = 80</code> <span class="cite">L02 p.20</span>.

Q: [hard] Why can threads of one block cooperate, but threads of different blocks cannot?
- Blocks use different kernels
- A block runs on one SM
- Blocks have separate grids
A: 2
Why: Threads on one SM share L1, shared memory and cheap sync <span class="cite">L02 p.18</span>.
```

## 3 · Memory and the RAII helper

```keywords
managed | managed memory | <code>cudaMallocManaged</code> | <ul class="kwb"><li>Memory both host and device can use.</li><li>Modern GPUs have paged virtual memory and move pages when a page fault happens. <span class="cite">L02 p.22</span></li></ul> | Pros: transfers happen automatically, and you can <em>oversubscribe</em> (allocate more than the GPU has). Cons: often unclear when data is transferred and where it is, harder to optimise.
cudaptr | cuda&#95;ptr&lt;T&#91;&#93;&gt; | RAII helper | <ul class="kwb"><li><code>std::unique&#95;ptr&lt;T&#91;&#93;, cuda&#95;deleter&gt;</code>;</li><li>the deleter calls <code>cudaFree</code>.</li><li>It is <code>T&#91;&#93;</code> because <code>unique&#95;ptr</code> only has <code>operator&#91;&#93;</code> for arrays. <span class="cite">L02 pp.24–26</span></li></ul> | The deleter frees memory but never runs destructors, so use it only for types where <code>std::is&#95;trivially&#95;destructible&#95;v&lt;T&gt;</code> is true <span class="cite">p.25</span>.
asyncerr | asynchronous errors | <code>cudaError&#95;t</code> | <ul class="kwb"><li>The CUDA API is pure C: results come back through pointers, the return value is an error code.</li><li>Errors such as a failed kernel launch are often reported later, by an unrelated call. <span class="cite">L02 p.27</span></li></ul> | That is why the helper only throws when the pointer is null: the error code might belong to an earlier call.
```

```mcq
Q: [easy] Name an advantage of managed memory.
- You always know where data is
- It is easier to optimise
- Transfers happen automatically
A: 3
Why: Its disadvantages are exactly the other two <span class="cite">L02 p.22</span>.

Q: [hard] Why does the helper throw only if the pointer is <code>nullptr</code>?
- The error code may come from earlier work
- cudaMallocManaged never fails
- Exceptions are not allowed in CUDA
A: 1
Why: Errors are reported asynchronously <span class="cite">L02 p.27</span>.
```

## 4 · Launching, and the rest of the world

```keywords
execconf | execution configuration | &lt;&lt;&lt;grid, block, shmem, stream&gt;&gt;&gt; | Number of blocks, threads per block (both <code>dim3</code>), bytes of dynamic shared memory, and the stream. <span class="cite">L02 p.28</span> | The last two come up again in lectures 03 and 04.
asynclaunch | asynchronous launch | <code>cudaDeviceSynchronize</code> | <ul class="kwb"><li>A kernel launch returns immediately;</li><li>the CPU keeps working in parallel.</li><li><code>cudaDeviceSynchronize()</code> waits until all GPU work is done. <span class="cite">L02 p.28</span></li></ul> | You must wait before reading results. But full-device synchronization is very costly, avoid it in real-world applications.
opencl | OpenCL terminology |  | Grid → NDRange, block → work group, thread → work item, launch → enqueue, shared memory → <em>local</em> memory, CUDA local memory → <em>private</em> memory. <span class="cite">L02 p.29</span> | A classic knowledge question — and a trap: OpenCL local means CUDA shared.
whycuda | why CUDA, not OpenCL |  | <ul class="kwb"><li>Single-source Runtime API with templated kernels.</li><li>OpenCL is closer to CUDA's lower-level Driver API, needs text templating, and compiles just-in-time, so errors appear at runtime (newer versions: ahead-of-time to SPIR-V).</li><li>CUDA has better tools;</li><li>OpenCL is deprecated on some platforms (Apple → Metal).</li><li>HIP is AMD's CUDA-like option but tends to lag. <span class="cite">L02 p.30</span></li></ul> | A typical argue a design decision question.
```

```mcq
Q: [easy] Which OpenCL term means CUDA <em>shared</em> memory?
- Private memory
- Local memory
- Global memory
A: 2
Why: OpenCL local = CUDA shared; CUDA local = OpenCL private <span class="cite">L02 p.29</span>.

Q: [hard] Why does the slide warn against <code>cudaDeviceSynchronize()</code> in real applications?
- It frees all device memory
- It waits for all GPU work, which is costly
- It resets the default stream
A: 2
Why: Full-device synchronization is very costly — it stalls the CPU until everything on the GPU is done <span class="cite">L02 p.28</span>.

Q: [hard] Why do OpenCL kernel errors often appear only when the program runs?
- Kernels are compiled just in time
- OpenCL has no type system
- OpenCL kernels are interpreted
A: 1
Why: JIT compilation delays errors to runtime <span class="cite">L02 p.30</span>.
```

<h2 id="more-mcq">5 · More multiple choice</h2>

<p>Click an option. Ten extra questions across the whole lecture.</p>

```mcq
Q: [easy] Which OpenCL term corresponds to a CUDA <em>block</em>?
- Work group
- NDRange
- Work item
A: 1
Why: Grid → NDRange, block → work group, thread → work item <span class="cite">L02 p.29</span>.

Q: [easy] Which built-in variable holds the number of blocks in the grid?
- <code>gridDim</code>
- <code>blockDim</code>
- <code>blockIdx</code>
A: 1
Why: <code>blockDim</code> and <code>gridDim</code> are sizes <span class="cite">L02 p.16</span>.

Q: [easy] In which year was CUDA publicly released?
- 2007
- 2001
- 2009
A: 1
Why: OpenCL 1.0 followed in 2008 <span class="cite">L02 p.9</span>.

Q: [easy] What does <code>cudaDeviceSynchronize()</code> do?
- Waits until all GPU work is done
- Copies the results to the host
- Starts the queued kernels
A: 1
Why: A launch returns immediately; this call waits <span class="cite">L02 p.28</span>.

Q: [easy] One thread per array element is which kind of parallelism?
- Data parallelism
- Task parallelism
- Pipeline parallelism
A: 1
Why: The same operation on many data elements <span class="cite">L02 pp.20–21</span>.

Q: [hard] A block of <code>dim3(8, 8, 4)</code>. How many threads per block?
- 256
- 64
- 20
A: 1
Why: <code>8·8·4 = 256</code> <span class="cite">L02 p.16</span>.

Q: [hard] <code>&lt;&lt;&lt;dim3(10, 10), dim3(16, 16)&gt;&gt;&gt;</code>. How many threads in total?
- 25,600
- 2,560
- 256
A: 1
Why: <code>100 blocks · 256 threads</code> <span class="cite">L02 p.28</span>.

Q: [hard] Why can a failed kernel launch show up as an error of a <em>later</em>, unrelated call?
- Launches are asynchronous
- Kernels are compiled lazily
- The error code is cached by the host
A: 1
Why: Errors are reported by whichever call notices them <span class="cite">L02 pp.27–28</span>.

Q: [hard] Why does CUDA allow 3-D grids and blocks?
- Convenience: they match 1-D buffers, 2-D images, 3-D voxel grids
- The hardware has three execution units
- Three dimensions run faster than one
A: 1
Why: Mostly for convenience and historical reasons <span class="cite">L02 p.19</span>.

Q: [hard] Which property lets the same CUDA program run on a small and on a huge GPU?
- Blocks are independent and are scheduled onto the available SMs
- The compiler removes surplus threads
- The host decides the number of cores at run time
A: 1
Why: That is what scalable programming model means <span class="cite">L02 p.12</span>.
```

<h2 id="recall">6 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
GPGPU | Non-graphics computing on GPUs; CUDA 2007, OpenCL 2008.
CUDA | NVIDIA platform + C++ extensions; scales from small to huge GPUs.
three key abstractions | Thread-group hierarchy, shared memories, barriers.
kernel | &#95;&#95;global&#95;&#95; function run by many GPU threads; host = CPU, device = GPU.
built-in variables | Thread index in block, block index in grid, and both sizes; device only.
uint3 / dim3 | dim3 fills missing components with 1.
grid of blocks of threads | Up to 3-D grid of up to 3-D blocks; matches buffers, images, voxels.
streaming multiprocessor | GPU building block; its threads share L1, shared memory, cheap sync.
global index + bounds check | Linear index; guard because thread count is a multiple of the block size.
data vs task parallelism | Same op on many data vs different tasks at once.
managed memory | Host and device can access it; automatic but opaque.
cuda&#95;ptr&lt;T&#91;&#93;&gt; | unique&#95;ptr + cudaFree deleter; T&#91;&#93; for operator&#91;&#93;; trivially destructible T only.
asynchronous errors | Error codes can belong to earlier work; check the pointer.
execution configuration | Blocks, threads per block, dynamic shared bytes, stream.
asynchronous launch | Launch returns at once; device sync waits for everything, but is costly.
OpenCL terminology | NDRange, work group, work item, enqueue, local (=shared), private (=local).
why CUDA, not OpenCL | Single source + templates, AOT, better tools; OpenCL JIT and fading.
```

<h2 id="tf">7 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
T | [easy] <code>blockDim</code> is only defined in code that runs on the device. | True. All four built-ins are device-only <span class="cite">L02 p.16</span>.
F | [easy] A kernel launch blocks the CPU until the kernel finishes. | False. Launches are asynchronous <span class="cite">L02 p.28</span>.
F | [easy] CUDA runs natively on AMD GPUs. | False. CUDA is NVIDIA-only; HIP is AMD's alternative <span class="cite">L02 pp.12, 30</span>.
T | [easy] Managed memory can be used from both host and device code. | True. Pages move on faults <span class="cite">L02 p.22</span>.
T | [easy] The bounds check is needed because the thread count is a multiple of the block size. | True. So there are usually surplus threads <span class="cite">L02 p.20</span>.
T | [easy] A function marked <code>&#95;&#95;global&#95;&#95;</code> runs on the device and is launched from the host. | True. That is a kernel <span class="cite">L02 p.15</span>.
F | [easy] <code>threadIdx</code> is the index of the thread within the whole grid. | False. It is the index within its <em>block</em> <span class="cite">L02 p.16</span>.
T | [easy] CUDA was released in 2007, one year before OpenCL 1.0. | True. CUDA 2007, OpenCL 2008 <span class="cite">L02 p.9</span>.
T | [easy] A kernel launch is asynchronous with respect to the host. | True. The CPU continues immediately <span class="cite">L02 p.28</span>.
T | [easy] OpenCL calls a thread a work item. | True. Thread → work item <span class="cite">L02 p.29</span>.
F | [hard] <code>dim3 grid(4);</code> launches no blocks because y and z are 0. | False. Unspecified components are 1 → 4 × 1 × 1 <span class="cite">L02 p.16</span>.
F | [hard] With managed memory it is always clear when data moves. | False. That is its main disadvantage <span class="cite">L02 p.22</span>.
F | [hard] OpenCL local memory corresponds to CUDA local memory. | False. OpenCL local = CUDA shared <span class="cite">L02 p.29</span>.
F | [hard] The error code returned by a CUDA call always belongs to that call. | False. Errors are often reported asynchronously <span class="cite">L02 p.27</span>.
F | [hard] The RAII helper may be used for any type <code>T</code>, including classes with destructors. | False. The deleter never runs destructors; only trivially destructible T <span class="cite">L02 p.25</span>.
F | [hard] A CUDA program has to be rewritten to use a GPU with more SMs. | False. The model is scalable: the same program runs on small and large GPUs <span class="cite">L02 p.12</span>.
T | [hard] With managed memory, modern GPUs move pages when a page fault happens. | True. Paged virtual memory <span class="cite">L02 p.22</span>.
F | [hard] OpenCL is closer to CUDA's Runtime API than to the Driver API. | False. OpenCL is closer to the lower-level Driver API <span class="cite">L02 p.30</span>.
F | [hard] <code>std::unique&#95;ptr&lt;T&gt;</code> and <code>std::unique&#95;ptr&lt;T&#91;&#93;&gt;</code> both provide <code>operator&#91;&#93;</code>. | False. Only the array form does; that is why the helper returns <code>cuda&#95;ptr&lt;T&#91;&#93;&gt;</code> <span class="cite">L02 pp.24–26</span>.
T | [hard] A CUDA call can return an error that belongs to an earlier kernel launch. | True. Asynchronous errors <span class="cite">L02 p.27</span>.
```

<h2 id="whatis">8 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] a kernel? | A <code>&#95;&#95;global&#95;&#95;</code> function that runs on the GPU, executed by many threads in parallel, launched from the host <span class="cite">L02 p.15</span>.
[easy] the host and the device? | The CPU with its memory, and the GPU with its memory <span class="cite">L02 p.15</span>.
[easy] <code>threadIdx</code>? | The index of the current thread inside its block, a <code>uint3</code>; device code only <span class="cite">L02 p.16</span>.
[easy] managed memory? | Memory allocated with <code>cudaMallocManaged</code> that both host and device can access; pages move automatically on faults <span class="cite">L02 p.22</span>.
[easy] the execution configuration? | The <code>&lt;&lt;&lt;…&gt;&gt;&gt;</code> part of a launch: blocks, threads per block, dynamic shared memory bytes, stream <span class="cite">L02 p.28</span>.
[easy] GPGPU? | General-purpose computing on GPUs: using graphics chips for non-graphics work <span class="cite">L02 p.9</span>.
[easy] a grid? | All blocks of one kernel launch; 1-D, 2-D or 3-D <span class="cite">L02 p.19</span>.
[easy] a block? | A group of threads on one SM that can share memory and synchronise; 1-D, 2-D or 3-D <span class="cite">L02 pp.18–19</span>.
[easy] <code>dim3</code>? | Same as <code>uint3</code>, but unspecified components are set to 1; used for sizes <span class="cite">L02 p.16</span>.
[easy] <code>cudaDeviceSynchronize()</code>? | A host call that blocks until all previously launched GPU work is finished <span class="cite">L02 p.28</span>.
[hard] a scalable programming model? | One where the same program runs, unchanged, on GPUs from hundreds to many thousands of cores, because the hardware spreads blocks over however many SMs it has <span class="cite">L02 p.12</span>.
[hard] oversubscription? | Allocating more managed memory than the GPU physically has; pages are moved in and out as needed. <code>cudaMalloc</code> cannot do this <span class="cite">L02 p.22; L03 p.13</span>.
[hard] the reason the helper returns <code>cuda&#95;ptr&lt;T&#91;&#93;&gt;</code> and not <code>cuda&#95;ptr&lt;T&gt;</code>? | We return an array, and <code>std::unique&#95;ptr</code> only defines <code>operator&#91;&#93;</code> for array types <span class="cite">L02 p.26</span>.
[hard] an asynchronous error? | An error from earlier GPU work (e.g. a failed kernel) that is only reported by a later, unrelated API call <span class="cite">L02 p.27</span>.
[hard] the difference between the CUDA Runtime API and the Driver API? | The Runtime API is single-source and supports templated kernels; the Driver API is lower-level, multi-source and far more complex to launch a kernel with — OpenCL resembles it <span class="cite">L02 p.30</span>.
[hard] an NDRange? | The OpenCL term for the CUDA grid: the whole index space of one launch <span class="cite">L02 p.29</span>.
[hard] paged virtual memory on the GPU, and why does it matter for managed memory? | Memory is split into pages that move between host and device on a page fault, so the program needs no explicit copies <span class="cite">L02 p.22</span>.
[hard] single-source programming? | Host code and kernels in one file, with templated kernels. CUDA's Runtime API offers it; OpenCL needs text templating <span class="cite">L02 p.30</span>.
[hard] HIP, and how does it relate to CUDA? | AMD's CUDA-like programming option; it tends to lag behind CUDA <span class="cite">L02 p.30</span>.
[hard] task parallelism in CUDA? | Different tasks at the same time, via streams (lecture 04); a single kernel launch itself is data-parallel <span class="cite">L02 pp.20–21</span>.
```

<h2 id="calc">9 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] <code>n = 1000</code>, 256 threads per block. How many blocks?
S: <code>⌈1000/256⌉ = 4</code> <span class="cite">L02 p.20</span>.

Q: [easy] Same launch: how many threads fail the bounds check?
S: <code>4 · 256 − 1000 = 24</code> <span class="cite">L02 p.20</span>.

Q: [easy] <code>blockIdx.x = 3</code>, <code>blockDim.x = 128</code>, <code>threadIdx.x = 5</code>. Global index?
S: <code>3 · 128 + 5 = 389</code> <span class="cite">L02 p.20</span>.

Q: [easy] <code>dim3 block(16, 16)</code>. Threads per block?
S: <code>16 · 16 · 1 = 256</code> <span class="cite">L02 p.16</span>.

Q: [easy] Image 1920 × 1080, block 32 × 8. <code>gridDim.x</code> and <code>gridDim.y</code>?
S: <code>1920/32 = 60</code>, <code>⌈1080/8⌉ = 135</code> <span class="cite">L02 p.19</span>.

Q: [easy] <code>n = 5000</code>, 128 threads per block. Blocks needed, and surplus threads?
S: <code>⌈5000/128⌉ = 40</code> blocks; <code>40·128 − 5000 = 120</code> surplus threads <span class="cite">L02 p.20</span>.

Q: [easy] <code>dim3 block(8, 8, 4)</code>. Threads per block?
S: <code>8·8·4 = 256</code> <span class="cite">L02 p.16</span>.

Q: [easy] Grid <code>(12, 3)</code>, block <code>(32, 4)</code>. Total threads?
S: <code>36 blocks · 128 threads = 4608</code> <span class="cite">L02 p.28</span>.

Q: [easy] <code>blockIdx.x = 7</code>, <code>blockDim.x = 64</code>, <code>threadIdx.x = 63</code>. Global index?
S: <code>7·64 + 63 = 511</code> <span class="cite">L02 p.20</span>.

Q: [easy] Image 640 × 480, block 16 × 16. <code>gridDim.x</code> and <code>gridDim.y</code>?
S: <code>640/16 = 40</code> and <code>480/16 = 30</code>; no surplus threads <span class="cite">L02 p.20</span>.

Q: [hard] Same image and block: how many threads fail the bounds check?
S: <code>60 · 135 · 256 = 2,073,600 = 1920 · 1080</code> → none. Keep the check anyway: other image sizes need it <span class="cite">L02 p.20</span>.

Q: [hard] Image 4032 × 3024, block 32 × 32. Total threads, and how many are surplus?
S: Grid <code>126 × 95</code> (3024/32 = 94.5 → 95). Threads <code>126·95·1024 = 12,257,280</code>; pixels <code>12,192,768</code>; surplus <code>64,512</code> — all in the last block row <span class="cite">L02 p.20</span>.

Q: [hard] Without the cast, <code>blockIdx.x · blockDim.x</code> is 32-bit unsigned. <code>blockIdx.x = 5,000,000</code>, <code>blockDim.x = 1024</code>. What index results?
S: <code>5,120,000,000 − 2³² = 825,032,704</code>: it wraps around silently. That is why the slide casts to <code>std::size&#95;t</code> first <span class="cite">L02 p.20</span>.

Q: [hard] Linear thread ID of <code>threadIdx = (1, 2, 3)</code> in a 4 × 4 × 4 block?
S: <code>1 + 2·4 + 3·16 = 57</code> <span class="cite">L02 p.19</span>.

Q: [hard] 1-D launch with 64-thread blocks over the <em>width</em> 4032 of a 4032 × 3024 image. Blocks, threads, and pixels per thread if every pixel is covered?
S: <code>4032/64 = 63</code> blocks, <code>4032</code> threads; each thread covers one column of <code>3024</code> pixels — the row must be a loop inside the thread <span class="cite">L02 p.20</span>.

Q: [hard] Image 1000 × 700, block 16 × 16. Grid size, total threads, surplus?
S: <code>⌈1000/16⌉ = 63</code>, <code>⌈700/16⌉ = 44</code>; <code>1008 · 704 = 709,632</code> threads; surplus <code>9,632</code> <span class="cite">L02 p.20</span>.

Q: [hard] <code>blockIdx.x = 2²²</code>, <code>blockDim.x = 2¹⁰</code>, both 32-bit unsigned. What is <code>blockIdx.x · blockDim.x</code> without a cast?
S: <code>2³²</code> does not fit into 32 bits and wraps to <code>0</code>: that is why the lecture casts to <code>std::size&#95;t</code> first <span class="cite">L02 p.20</span>.

Q: [hard] <code>threadIdx = (3, 2, 1)</code> in a block of <code>(8, 4, 2)</code>. Linear thread ID?
S: <code>x + y·8 + z·8·4 = 3 + 16 + 32 = 51</code> <span class="cite">L02 p.16</span>.

Q: [hard] A 1920 × 1080 image is processed as <code>n = 2,073,600</code> elements with 256-thread 1-D blocks. Blocks and surplus?
S: <code>2,073,600 / 256 = 8100</code> blocks exactly; surplus <code>0</code> <span class="cite">L02 p.20</span>.

Q: [hard] <code>n = 1,000,000</code>, 384 threads per block. Blocks and surplus?
S: <code>⌈1,000,000/384⌉ = 2605</code> blocks; <code>2605·384 − 10⁶ = 320</code> surplus <span class="cite">L02 p.20</span>.
```

<h2 id="code">10 · Read the code</h2>

<p>Short snippets only — a few lines each. Say what they do or what is wrong, then open the answer.</p>

```code
Q: [easy] What does each thread do?<pre><code>auto i = static&#95;cast&lt;std::size&#95;t&gt;(blockIdx.x) &#42; blockDim.x + threadIdx.x;&#10;if(i &gt;= n) return;&#10;c&#91;i&#93; = a&#91;i&#93; + b&#91;i&#93;;</code></pre>
S: Computes its global index, stops if it has no element, and adds one pair <code>a&#91;i&#93; + b&#91;i&#93;</code> — the lecture's vector addition <span class="cite">L02 p.14</span>.

Q: [easy] What is missing?<pre><code>auto i = blockIdx.x &#42; blockDim.x + threadIdx.x;&#10;out&#91;i&#93; = 2.0f &#42; in&#91;i&#93;;</code></pre>
S: The bounds check <code>if(i &gt;= n) return;</code>. Surplus threads in the last block read and write out of bounds <span class="cite">L02 p.20</span>.

Q: [easy] How many threads run?<pre><code>kernel&lt;&lt;&lt;dim3(4, 2), dim3(32, 8)&gt;&gt;&gt;(…);</code></pre>
S: <code>4·2 = 8</code> blocks × <code>32·8 = 256</code> threads = <code>2048</code> <span class="cite">L02 p.16</span>.

Q: [easy] What does the 3rd launch parameter mean?<pre><code>kernel&lt;&lt;&lt;g, b, 1024&gt;&gt;&gt;(…);</code></pre>
S: 1024 bytes of dynamic shared memory per block <span class="cite">L02 p.28</span>.

Q: [easy] Where is the bug? (managed memory)<pre><code>add&lt;&lt;&lt;g, b&gt;&gt;&gt;(a.get(), b.get(), c.get(), n);&#10;std::printf("%f&#92;n", c&#91;0&#93;);</code></pre>
S: The launch is asynchronous: <code>c&#91;0&#93;</code> may be read before the kernel has finished. Call <code>cudaDeviceSynchronize()</code> first <span class="cite">L02 p.28</span>.

Q: [easy] What is wrong?<pre><code>&#95;&#95;global&#95;&#95; void k(float&#42; x) { x&#91;threadIdx.x&#93; = 0.f; }&#10;// launched as k&lt;&lt;&lt;4, 32&gt;&gt;&gt;(x);</code></pre>
S: The index ignores <code>blockIdx</code>: all four blocks write the same 32 elements and the other elements are never touched.

Q: [easy] What is wrong?<pre><code>dim3 b(256);&#10;dim3 g(n / 256);   // n = 1000</code></pre>
S: Integer division rounds down: 3 blocks = 768 threads, so 232 elements are never processed. Round up: <code>(n + 255) / 256</code>.

Q: [easy] How many threads run?<pre><code>kernel&lt;&lt;&lt;0, 128&gt;&gt;&gt;(…);</code></pre>
S: None: zero blocks means no threads, whatever the block size. Always check the error code.

Q: [easy] What does the second line do?<pre><code>kernel&lt;&lt;&lt;g, b&gt;&gt;&gt;(p);&#10;cudaDeviceSynchronize();</code></pre>
S: The host waits until the kernel has finished. Without it, the host would continue immediately after the launch.

Q: [easy] How many lines are printed?<pre><code>&#95;&#95;global&#95;&#95; void k() { printf("%d&#92;n", threadIdx.x); }&#10;// k&lt;&lt;&lt;2, 4&gt;&gt;&gt;();</code></pre>
S: <code>2 · 4 = 8</code> lines: every thread of every block runs the kernel once (with <code>cudaDeviceSynchronize()</code> so the output is flushed).

Q: [hard] Why the cast?<pre><code>auto i = static&#95;cast&lt;std::size&#95;t&gt;(blockIdx.x) &#42; blockDim.x + threadIdx.x;</code></pre>
S: Without it the product is computed in 32-bit unsigned and wraps for very large grids. Casting first makes the multiplication 64-bit <span class="cite">L02 p.20</span>.

Q: [hard] What is wrong with this host code?<pre><code>float&#42; p;&#10;cudaMalloc(&amp;p, n &#42; sizeof(float));&#10;p&#91;0&#93; = 1.0f;</code></pre>
S: <code>p</code> is a device pointer; dereferencing it on the host is undefined behaviour. Copy with <code>cudaMemcpy</code> or use managed memory <span class="cite">L03 p.13</span>.

Q: [hard] Why <code>T&#91;&#93;</code>?<pre><code>template&lt;typename T&gt;&#10;cuda&#95;ptr&lt;T&#91;&#93;&gt; make&#95;managed&#95;cuda&#95;array(std::size&#95;t elements);</code></pre>
S: It returns an array, and <code>unique&#95;ptr</code> only provides <code>operator&#91;&#93;</code> for array types <span class="cite">L02 p.26</span>.

Q: [hard] Why not throw when <code>err != cudaSuccess</code>?<pre><code>auto err = cudaMallocManaged(&amp;pointer, sizeof(T) &#42; elements, flags);&#10;if(error) &#42;error = err;&#10;if(!pointer) throw std::bad&#95;alloc();</code></pre>
S: The error code may belong to earlier asynchronous work. A null pointer reliably means this allocation failed <span class="cite">L02 p.27</span>.

Q: [hard] 2-D launch over a w × h image. Which axis does <code>threadIdx.x</code> cover, and why?<pre><code>auto x = blockIdx.x &#42; blockDim.x + threadIdx.x;&#10;auto y = blockIdx.y &#42; blockDim.y + threadIdx.y;&#10;if(x &gt;= w &#124;&#124; y &gt;= h) return;&#10;dst&#91;x + y &#42; w&#93; = f(src&#91;x + y &#42; w&#93;);</code></pre>
S: Columns (x). Neighbouring threads then touch neighbouring addresses in the row-major image, which coalesces (lecture 03). Both axes need the guard <span class="cite">L02 p.20; L03 p.31</span>.

Q: [hard] What is risky?<pre><code>cudaMallocManaged(&amp;p, n &#42; sizeof(float));&#10;k&lt;&lt;&lt;g, b&gt;&gt;&gt;(p);&#10;p&#91;0&#93; = 1.0f;</code></pre>
S: The host touches managed memory while the kernel may still run: launches are asynchronous. Synchronise with <code>cudaDeviceSynchronize()</code> before the host access.

Q: [hard] Which element is written out of bounds?<pre><code>auto i = blockIdx.x &#42; blockDim.x + threadIdx.x;&#10;if(i &gt; n) return;&#10;a&#91;i&#93; = 0.f;</code></pre>
S: <code>a&#91;n&#93;</code>: for <code>i == n</code> the test <code>i &gt; n</code> is false. It must be <code>i &gt;= n</code> for an array of <code>n</code> elements.

Q: [hard] Why does this not compile?<pre><code>cuda&#95;ptr&lt;float&#91;&#93;&gt; a = make&#95;managed&#95;cuda&#95;array&lt;float&gt;(n);&#10;auto b = a;</code></pre>
S: <code>std::unique&#95;ptr</code> cannot be copied: it has exactly one owner. Use <code>std::move</code> to transfer ownership. <span class="cite">L02 pp.24–26</span>

Q: [hard] What does <code>err</code> report?<pre><code>kernel&lt;&lt;&lt;g, b&gt;&gt;&gt;(bad&#95;args);&#10;auto err = cudaMalloc(&amp;q, 16);</code></pre>
S: Possibly the failed <em>launch</em>, not the allocation: errors are asynchronous and reported by a later, unrelated call <span class="cite">L02 p.27</span>.

Q: [hard] What does every thread compute?<pre><code>auto i = blockIdx.y &#42; blockDim.y + threadIdx.y;&#10;// launched with a 1-D grid and 1-D blocks</code></pre>
S: <code>0</code>: <code>y</code> components are 1 for <code>dim3</code>, so <code>blockIdx.y</code> and <code>threadIdx.y</code> are always 0. All threads work on element 0.
```

<h2 id="exam">11 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Explain.</strong> What is CUDA? Name its three key abstractions <span class="cite">L02 p.12</span>.
[easy] <strong>Explain.</strong> What do <code>threadIdx</code>, <code>blockIdx</code>, <code>blockDim</code> and <code>gridDim</code> contain <span class="cite">L02 p.16</span>?
[easy] <strong>Explain.</strong> Data parallelism vs task parallelism, with one CUDA example of each <span class="cite">L02 p.21; L04 p.19</span>.
[easy] <strong>Translate.</strong> Each thread of a block reads from shared memory; the grid is launched once — in OpenCL terms <span class="cite">L02 p.29</span>.
[easy] <strong>Explain.</strong> Why does <code>vector&#95;addition&#95;kernel</code> need <code>if(i &gt;= n) return;</code> <span class="cite">L02 p.20</span>?
[easy] <strong>Explain.</strong> Give the history of GPGPU in four steps (before 2001, 2001, 2003, 2007/2008) <span class="cite">L02 p.9</span>.
[easy] <strong>Explain.</strong> What is a streaming multiprocessor, and what do threads on one SM share <span class="cite">L02 p.18</span>?
[easy] <strong>Explain.</strong> Name the four parameters of the execution configuration and what each one means <span class="cite">L02 p.28</span>.
[easy] <strong>Explain.</strong> How does managed memory move data between host and device <span class="cite">L02 p.22</span>?
[easy] <strong>Translate.</strong> Give the OpenCL term for grid, block, thread, launch, shared memory and CUDA local memory <span class="cite">L02 p.29</span>.
[hard] <strong>Annotate.</strong> Explain every line of the vector-addition example and its launch, including the cast and <code>cudaDeviceSynchronize()</code> <span class="cite">L02 pp.14, 20, 28</span>.
[hard] <strong>Explain.</strong> Why are blocks and grids 3-D, and why is a thread hierarchy good for the hardware <span class="cite">L02 pp.17–19</span>?
[hard] <strong>Compare.</strong> Two advantages and two disadvantages of managed memory versus explicit device memory <span class="cite">L02 p.22; L03 pp.13–16</span>.
[hard] <strong>Explain.</strong> Why is checking <code>err != cudaSuccess</code> unreliable in the RAII helper <span class="cite">L02 p.27</span>?
[hard] <strong>Argue.</strong> Three reasons for CUDA over OpenCL, and one reason someone might still choose OpenCL <span class="cite">L02 pp.12, 30</span>.
[hard] <strong>Explain.</strong> What does scalable programming model mean? Describe the same grid running on a small and on a large GPU <span class="cite">L02 p.12</span>.
[hard] <strong>Explain.</strong> Why is a kernel launch asynchronous, what does <code>cudaDeviceSynchronize()</code> do, why does the slide warn against it in real applications, and how are errors reported <span class="cite">L02 pp.27–28</span>?
[hard] <strong>Design.</strong> Process a 1000 × 700 image with a 2-D launch: block size, grid size, global indices, guard condition, and surplus threads <span class="cite">L02 pp.19–20</span>.
[hard] <strong>Argue.</strong> Why is <code>cuda&#95;ptr</code> a <code>std::unique&#95;ptr</code> with a custom deleter? What happens on an early return or an exception <span class="cite">L02 pp.24–26</span>?
[hard] <strong>Compare.</strong> CUDA's Runtime API and OpenCL: source model, templates, compilation time, tools, portability <span class="cite">L02 p.30</span>.
```

## Read next

<p>Primary source: <a href="https://docs.nvidia.com/cuda/cuda-c-programming-guide/#programming-model">CUDA C++ Programming Guide — Programming Model</a> (kernels, thread hierarchy). Applied practice: <a href="0001-thread-index-and-bounds.html">lesson 0001</a> and <a href="0002-from-loops-to-kernels.html">lesson 0002</a>. Then review with the <a href="../reference/l02-programming-model.html">L02 cheat sheet</a>.</p>
