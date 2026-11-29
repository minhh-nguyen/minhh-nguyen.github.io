---
kind: lesson
course: PMPP
lecture: 04
topic: Synchronisation across blocks
deck: L04
lesson: 0015
title: Synchronisation across blocks, in 24 keywords
page_title: 0015 · Synchronisation across blocks in keywords
subtitle: Inside a block, threads wait at a barrier. Between blocks there is no barrier — so you end the kernel, or you use streams, events, atomics or graphs.
win: You can explain the 24 keywords, walk through the two-kernel scalar product, draw the timeline of the stream/event example, and answer the lecture's three Particify questions: is float addition associative, are both events needed, and why not just use <code>atomicAdd</code>? About 50 minutes.
cheat: l04-sync-across-blocks.html
slides: ../../slides/04-Programming_Massively_Parallel_Processors-Synchronization_across_Blocks.pdf
prev: 0014-l03-memory-sync-keywords.html
prev_title: 0014
footer: <p>Something unclear? Ask me in chat. Say I don't get X and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0016-l05-scans-sorting-keywords.html">0016 · Scans, sorting, synopsis</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
bank: 20
---

## 1 · Floating point and host/device code

```keywords
hd | &#95;&#95;host&#95;&#95; &#95;&#95;device&#95;&#95; |  | A function with both specifiers can be called from normal C++ code and from device code (<code>&#95;&#95;global&#95;&#95;</code> or other <code>&#95;&#95;device&#95;&#95;</code> functions). <span class="cite">L04 p.6</span> | Write one helper, such as the reduction operator, and use it on both sides.
flags | &#45;-extended-lambda · --expt-relaxed-constexpr | nvcc flags | <ul class="kwb"><li>The first lets you put <code>&#95;&#95;host&#95;&#95;</code>/<code>&#95;&#95;device&#95;&#95;</code> on lambdas.</li><li>The second lets device code call <code>constexpr</code> functions such as <code>std::min</code>. <span class="cite">L04 p.6</span></li></ul> | This is the flag behind the <code>std::min</code>/<code>std::max</code> compile error from exercise 1.3.
fp | float addition is not associative |  | It is commutative, but every intermediate result is rounded to the nearest (even) float, so <code>(a + b) + c</code> and <code>a + (b + c)</code> can differ. <span class="cite">L04 p.7</span> | Is that a problem for parallel reduction? No: results are approximately equal, and pairwise summation has an error bound of <code>O(ε log n)</code> instead of <code>O(ε n)</code>.
accuracy | is it more accurate? |  | <ul class="kwb"><li>The lecture sums <code>0, 1, …, 2²⁰−1</code> (dot product with ones).</li><li>Exact: 549,755,289,600.</li><li>CUDA float: 549,755,289,600.</li><li>C++ serial float: 549,821,087,744.</li><li>Thrust float: 549,755,322,368. <span class="cite">L04 p.18</span></li></ul> | The parallel tree beats the serial float loop — the <code>O(ε log n)</code> bound in practice.
```

```mcq
Q: [easy] Which property does float addition lack?
- Commutativity
- Associativity
- A neutral element
A: 2
Why: Rounding makes regrouping change the result <span class="cite">L04 p.7</span>.

Q: [hard] In the lecture's test, which result matched the exact sum?
- The C++ serial float loop
- The Thrust float result
- The CUDA float reduction
A: 3
Why: CUDA float printed 549,755,289,600, the exact value <span class="cite">L04 p.18</span>.
```

## 2 · From one block to large arrays

```keywords
join | kernel launch as a join |  | <ul class="kwb"><li>Kernels launched in a stream run one after another: all blocks of the previous kernel have finished before the next starts.</li><li>A kernel launch behaves like a join. <span class="cite">L04 p.9</span></li></ul> | <code>&#95;&#95;syncthreads()</code> and <code>&#95;&#95;syncwarp()</code> only cover one block. Ending the kernel is the standard way to synchronise all blocks.
gridstride | grid-stride loop |  | <ul class="kwb"><li>Each thread handles elements <code>i, i + blockDim.x·gridDim.x, …</code> until <code>n</code>.</li><li>Block and grid size no longer depend on the input size. <span class="cite">L04 pp.10, 12</span></li></ul> | You can pick sizes that fit the GPU (the slide uses 1024 × 2048) for any <code>n</code> — and <code>block&#95;sums</code> has a fixed size.
neutral | neutral element | &#45;0.f | <ul class="kwb"><li>A value that does not change the result.</li><li>Threads with no data start from it, so no conditionals are needed.</li><li>For float addition it is <code>-0.f</code>: <code>0.f + -0.f = 0.f</code>, but <code>-0.f + -0.f = -0.f</code>. <span class="cite">L04 p.11</span></li></ul> | A favourite trick question.
monoid | monoid vs semigroup |  | <ul class="kwb"><li>Monoid: a set, an associative operator and a neutral element.</li><li>Semigroup: no neutral element, so missing elements need conditionals — and that causes divergence. <span class="cite">L04 p.11</span></li></ul> | Tells you whether surplus threads can just use a padding value.
fusion | kernel fusion |  | Combining several kernels into one, to avoid going through global memory and to avoid repeated kernel launch overhead. <span class="cite">L04 p.13</span> | The scalar-product kernel fuses the multiply (map) with the block reduction.
cost | O(n/p + log p) |  | Each of <code>p</code> threads sums <code>n/p</code> values serially, then one block tree takes <code>log p</code> steps. <span class="cite">L04 p.14</span> | Better than <code>O(n log p / p)</code> for a tree over everything: do the cheap serial work first.
```

```mcq
Q: [easy] How does the scalar product synchronise across blocks?
- With a second kernel launch
- With <code>&#95;&#95;syncthreads()</code>
- With one global atomic
A: 1
Why: Launches in a stream behave like a join <span class="cite">L04 p.9</span>.

Q: [hard] What is the neutral element of float addition on the slides?
- <code>0.f</code>
- <code>-0.f</code>
- <code>1.f</code>
A: 2
Why: <code>-0.f + -0.f = -0.f</code> <span class="cite">L04 p.11</span>.

Q: [hard] Why is the second launch <code>&lt;&lt;&lt;1, n&#95;grid / 2&gt;&gt;&gt;</code>?
- Half the block sums are zero
- Grids may only have one block
- Each thread loads two values
A: 3
Why: <code>block&#95;sum&#95;kernel</code> reduces <code>2 · blockDim.x</code> values in one block <span class="cite">L04 p.16</span>.
```

## 3 · Libraries

```keywords
cub | CUB | CUDA Unbound | <ul class="kwb"><li>A library of generic collective primitives (reduce, scan, transposed load/store …) at warp, block and device level.</li><li>Templates, usually with a fixed block size at compile time. <span class="cite">L04 p.15</span></li></ul> | Do not rewrite common patterns from scratch — and use CUB to check your own kernels.
thrust | Thrust · nvc++ |  | <ul class="kwb"><li>STL-like algorithms on the GPU (<code>thrust::sort</code>, <code>transform&#95;reduce</code>, <code>inner&#95;product</code>).</li><li>Often slower than tuned kernels or cuBLAS, but allows custom operators.</li><li>Partly replaced by C++17 parallel algorithms with <code>nvc++</code>. <span class="cite">L04 p.17</span></li></ul> | Convenient for prototypes; know the trade-off.
```

```mcq
Q: [easy] Which library gives you <code>BlockReduce</code>?
- Thrust
- cuBLAS
- CUB
A: 3
Why: CUB: warp, block and device primitives <span class="cite">L04 p.15</span>.
```

## 4 · Streams and events

```keywords
stream | stream | OpenCL: command queue | <ul class="kwb"><li>A queue of GPU operations executed in order.</li><li>Operations in <em>different</em> streams have no order and may run at the same time. <span class="cite">L04 p.19</span></li></ul> | The basic model is data-parallel; streams add task parallelism.
overlap | copy overlap |  | <ul class="kwb"><li>Split the data into chunks and give each chunk its own stream: while one chunk is copied in, another is computed and a third is copied out.</li><li>It requires <code>cudaMemcpyAsync</code>;</li><li>how many copies run at once depends on the number of copy engines. <span class="cite">L04 pp.19–20</span></li></ul> | Hides most of the slow PCIe transfer time.
concurrent | concurrent kernels |  | Kernels in different streams can run at the same time given sufficient resources — limited by threads per block, registers and shared memory. <span class="cite">L04 p.21</span> | A kernel that already fills the GPU leaves no room for another.
event | event |  | <ul class="kwb"><li>A marker in a stream.</li><li><code>cudaEventRecord</code> sets it, <code>cudaStreamWaitEvent</code> makes another stream wait for it, <code>cudaEventSynchronize</code> makes the CPU wait.</li><li>Call order matters, and events can be reused. <span class="cite">L04 pp.22–24</span></li></ul> | Launch order says nothing about order <em>between</em> streams — events are how you add it.
defaultstream | default stream | legacy · per-thread | <ul class="kwb"><li>Stream 0 is the default stream.</li><li>Legacy (the default): it synchronises with all other streams, unless they were created with <code>cudaStreamNonBlocking</code>.</li><li>Per-thread (<code>--default-stream per-thread</code>): one per CPU thread, no implicit sync. <span class="cite">L04 p.25</span></li></ul> | One launch without a stream argument can silently serialise a whole pipeline.
adapt | adapting algorithms | e.g. conjugate gradient | High-level algorithms built from basic ones (SpMV, axpy, norm, inner product) also need adapting: reuse results, fuse kernels, and avoid synchronisation — e.g. copy the residual in a separate stream and check convergence a few iterations later. <span class="cite">L04 p.26</span> | Composing kernels gives correct results; adapting them gives speed.
```

```mcq
Q: [easy] What is a stream called in OpenCL?
- A command queue
- A work group
- An NDRange
A: 1
Why: A queue of GPU operations executed in order <span class="cite">L04 p.19</span>.

Q: [hard] Are two separate events necessary in the slide's example?
- Yes, one per stream
- No, events are reusable
- Yes, events are single-use
A: 2
Why: A wait refers to the most recent record <span class="cite">L04 p.24</span>.
```

## 5 · Other ways to synchronise

```keywords
atomic | atomic operation |  | <ul class="kwb"><li>A read-modify-write on a 32-, 64- or 128-bit word in global or shared memory that nothing can interrupt: <code>atomicAdd/Sub/Min/Max/Inc/Dec/Exch/CAS/And/Or/Xor</code>.</li><li><code>atomicAdd</code> also works for float and double.</li><li>128-bit only on compute capability ≥ 9.x. <span class="cite">L04 p.28</span></li></ul> | Prevents lost updates without a barrier.
scope | atomic scope | &#95;block · default · &#95;system | <ul class="kwb"><li>By default, atomics are device-wide (and block-wide on shared memory).</li><li><code>&#95;block</code> variants are narrower, <code>&#95;system</code> variants wider (visible to the CPU and other devices). <span class="cite">L04 p.28</span></li></ul> | A narrower scope is cheaper.
cas | atomicCAS · libcu++ |  | Compare-and-swap can build higher-level synchronisation in software — but don't do that yourself: use <code>cuda::latch</code>, <code>barrier</code> and semaphores from libcu++. <span class="cite">L04 p.28</span> | Home-made locks are easy to get wrong on GPUs.
atomicvsred | atomics vs reductions |  | Why not compute the dot product with <code>atomicAdd</code>? Less generic (types/operators), non-deterministic (float order changes with timing), less scalable (the more threads access the same global memory address, the slower). <span class="cite">L04 p.29</span> | Atomics are for scattered updates like a histogram, not for one big sum.
coop | cooperative groups |  | <ul class="kwb"><li>Types for groups of threads (<code>thread&#95;block</code>, <code>grid&#95;group</code> …) with partitioning, collectives (reduce, scan) and <code>sync()</code>.</li><li>A grid-wide sync needs a cooperative launch, which requires all blocks to be on the GPU at the same time. <span class="cite">L04 p.30</span></li></ul> | Also makes block sync explicit in <code>&#95;&#95;device&#95;&#95;</code> functions (pass <code>thread&#95;block const&amp;</code>).
graph | CUDA graph |  | <ul class="kwb"><li>Define a set of operations with dependencies once, then launch it many times.</li><li>Three phases: define (nodes, or capture a stream) → instantiate → launch.</li><li>One executable graph cannot run concurrently with itself. <span class="cite">L04 pp.31–32</span></li></ul> | Saves launch overhead and lets the driver optimise the whole graph.
```

```mcq
Q: [easy] What does an atomic operation guarantee?
- A barrier for the whole grid
- Faster global memory reads
- An uninterrupted read-modify-write
A: 3
Why: <span class="cite">L04 p.28</span>

Q: [hard] Why not compute a float dot product with <code>atomicAdd</code>?
- The result can change between runs
- atomicAdd has no float version
- Atomics only work in shared memory
A: 1
Why: Plus: less generic and less scalable <span class="cite">L04 p.29</span>.
```

<h2 id="more-mcq">6 · More multiple choice</h2>

<p>Click an option. Ten extra questions across the whole lecture.</p>

```mcq
Q: [easy] Which call makes the <em>CPU</em> wait for an event?
- <code>cudaEventSynchronize</code>
- <code>cudaStreamWaitEvent</code>
- <code>cudaEventRecord</code>
A: 1
Why: <code>cudaStreamWaitEvent</code> makes another <em>stream</em> wait <span class="cite">L04 pp.22–24</span>.

Q: [easy] Which word sizes do atomics support?
- 32, 64 and 128 bit (128 only on CC ≥ 9.x)
- Only 32 bit
- 8, 16 and 32 bit
A: 1
Why: A read-modify-write on one word <span class="cite">L04 p.28</span>.

Q: [easy] Which nvcc flag allows <code>&#95;&#95;host&#95;&#95; &#95;&#95;device&#95;&#95;</code> on lambdas?
- <code>--extended-lambda</code>
- <code>--expt-relaxed-constexpr</code>
- <code>--default-stream per-thread</code>
A: 1
Why: The second flag lets device code call <code>constexpr</code> functions like <code>std::min</code> <span class="cite">L04 p.6</span>.

Q: [easy] Which library offers STL-like algorithms such as <code>transform&#95;reduce</code> on the GPU?
- Thrust
- CUB
- libcu++
A: 1
Why: CUB offers collective primitives at warp/block/device level <span class="cite">L04 pp.15–17</span>.

Q: [easy] Which call sets an event in a stream?
- <code>cudaEventRecord</code>
- <code>cudaEventSynchronize</code>
- <code>cudaStreamWaitEvent</code>
A: 1
Why: Order of the calls matters <span class="cite">L04 pp.22–24</span>.

Q: [hard] Two kernels in two streams never overlap although the GPU is idle. A plausible cause?
- A launch into the legacy default stream in between
- The kernels are too short for the scheduler
- Streams need the same block size
A: 1
Why: The legacy default stream synchronises with all other streams <span class="cite">L04 p.25</span>.

Q: [hard] Why does a semigroup (no neutral element) cause divergence in a reduction?
- Missing elements need conditionals
- The operator is not associative
- It needs atomics
A: 1
Why: A monoid avoids them with a neutral element <span class="cite">L04 p.11</span>.

Q: [hard] What is the default scope of an atomic operation on global memory?
- Device-wide
- Block-wide
- System-wide (CPU and other devices)
A: 1
Why: <code>&#95;block</code> variants are narrower, <code>&#95;system</code> wider <span class="cite">L04 p.28</span>.

Q: [hard] What does a grid-wide <code>sync()</code> of cooperative groups require?
- A cooperative launch with all blocks resident at once
- Atomics on a global counter
- A larger block size
A: 1
Why: That limits the grid size to what fits on the GPU <span class="cite">L04 p.30</span>.

Q: [hard] What is the correct order of the three graph phases?
- Define → instantiate → launch
- Instantiate → define → launch
- Launch → define → instantiate
A: 1
Why: Nodes or stream capture, then an executable graph, then launches <span class="cite">L04 pp.31–32</span>.
```

<h2 id="recall">7 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
&#95;&#95;host&#95;&#95; &#95;&#95;device&#95;&#95; | Callable from host and device.
&#45;-extended-lambda · --expt-relaxed-constexpr | Lambdas on device; constexpr functions on device.
float addition is not associative | Commutative, not associative; pairwise is still fine and more accurate.
is it more accurate? | CUDA tree = exact; serial float off by ~6.6·10⁷.
kernel launch as a join | Next kernel in the stream waits for all blocks of the previous one.
grid-stride loop | Stride = all threads; sizes independent of n.
neutral element | Identity value; -0.f for float addition.
monoid vs semigroup | Monoid has a neutral element; semigroup does not.
kernel fusion | Merge kernels: less global traffic, fewer launches.
O(n/p + log p) | Serial sums, then one tree.
CUB | Warp/block/device primitives; templates.
Thrust · nvc++ | STL-style GPU algorithms; easy, not always fastest.
stream | In-order queue; different streams can overlap.
copy overlap | Async copies in several streams overlap with kernels.
concurrent kernels | Kernels overlap only if resources remain.
event | Record in one stream, wait in another (or on the CPU).
default stream | Legacy syncs with all blocking streams; per-thread does not.
adapting algorithms | Reuse, fuse, avoid sync.
atomic operation | Uninterruptible read-modify-write.
atomic scope | Block, device (default) or system-wide.
atomicCAS · libcu++ | CAS can build anything; use libcu++ instead.
atomics vs reductions | Less generic, non-deterministic, poor scaling.
cooperative groups | Explicit thread groups + sync; grid sync needs co-resident blocks.
CUDA graph | Define/capture → instantiate → launch many times.
```

<h2 id="tf">8 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
T | [easy] Float addition is commutative. | True. But not associative <span class="cite">L04 p.7</span>.
F | [easy] <code>&#95;&#95;syncthreads()</code> can synchronise different blocks. | False. Block only; use kernel launches <span class="cite">L04 p.9</span>.
T | [easy] Kernels launched in the same stream run in order. | True. <span class="cite">L04 p.9</span>
T | [easy] <code>atomicAdd</code> supports float and double. | True. <span class="cite">L04 p.28</span>
F | [easy] Thrust is always faster than a hand-tuned kernel. | False. Often less optimal <span class="cite">L04 p.17</span>.
T | [easy] A kernel launch behaves like a join: the previous kernel has finished before the next one starts (same stream). | True. Kernels in one stream run one after another <span class="cite">L04 p.9</span>.
F | [easy] Kernels in the same stream may run in any order. | False. A stream is a queue executed in order <span class="cite">L04 p.19</span>.
F | [easy] Operations in different streams have a defined order. | False. No order and they may run at the same time <span class="cite">L04 p.19</span>.
T | [easy] <code>cudaEventSynchronize</code> makes the CPU wait for an event. | True. <code>cudaStreamWaitEvent</code> makes a stream wait <span class="cite">L04 pp.22–24</span>.
T | [easy] A <code>&#95;&#95;host&#95;&#95; &#95;&#95;device&#95;&#95;</code> function can be called from host code and from device code. | True. That is its purpose <span class="cite">L04 p.6</span>.
F | [hard] In the lecture's test, the serial C++ float loop was more accurate than the CUDA reduction. | False. CUDA float was exact; serial float was off by ~6.6·10⁷ <span class="cite">L04 p.18</span>.
F | [hard] <code>cudaStreamWaitEvent</code> can wait for a record that is issued later. | False. It refers to the last record before the call <span class="cite">L04 p.23</span>.
F | [hard] The per-thread default stream is created with <code>cudaStreamNonBlocking</code>. | False. The slide says explicitly that it is not <span class="cite">L04 p.25</span>.
F | [hard] During stream capture, the captured kernels already run. | False. They run only when the instantiated graph is launched <span class="cite">L04 p.32</span>.
F | [hard] A semigroup has a neutral element. | False. That is a monoid <span class="cite">L04 p.11</span>.
F | [hard] One executable graph can run concurrently with itself. | False. It cannot <span class="cite">L04 p.32</span>.
T | [hard] A cooperative launch requires that all blocks are on the GPU at the same time. | True. Otherwise a grid-wide barrier would deadlock <span class="cite">L04 p.30</span>.
F | [hard] A float <code>atomicAdd</code> dot product gives the same result in every run. | False. The summation order changes with timing; floats are not associative <span class="cite">L04 p.29</span>.
T | [hard] Pairwise summation has error <code>O(ε log n)</code>, serial summation <code>O(ε n)</code>. | True. That is why the tree reduction can be more accurate <span class="cite">L04 p.7</span>.
F | [hard] The slide recommends building your own locks from <code>atomicCAS</code>. | False. Don't do that yourself: use libcu++ (latch, barrier, semaphores) <span class="cite">L04 p.28</span>.
```

<h2 id="whatis">9 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] a stream? | A queue of GPU operations executed in order; operations in different streams may run concurrently <span class="cite">L04 p.19</span>.
[easy] an event? | A marker recorded in a stream that other streams (<code>cudaStreamWaitEvent</code>) or the CPU (<code>cudaEventSynchronize</code>) can wait for <span class="cite">L04 p.23</span>.
[easy] kernel fusion? | Merging several kernels into one to avoid global-memory round trips and repeated launch overhead <span class="cite">L04 p.13</span>.
[easy] a neutral element? | A value that leaves the result unchanged when combined (0 for integer +, 1 for ×, <code>-0.f</code> for float +); padding threads start from it <span class="cite">L04 p.11</span>.
[easy] an atomic operation? | A read-modify-write on one word that cannot be interrupted by other threads <span class="cite">L04 p.28</span>.
[easy] a kernel launch behaves like a join? | All blocks of the previous kernel in the stream have finished before the next kernel starts; the launch boundary is the synchronisation point across blocks <span class="cite">L04 p.9</span>.
[easy] <code>&#95;&#95;host&#95;&#95; &#95;&#95;device&#95;&#95;</code>? | Specifiers that make one function callable from normal C++ code and from device code <span class="cite">L04 p.6</span>.
[easy] CUB? | A library of generic collective primitives (reduce, scan, load/store) at warp, block and device level; templates with compile-time block size <span class="cite">L04 p.15</span>.
[easy] Thrust? | STL-like GPU algorithms (<code>sort</code>, <code>transform&#95;reduce</code>, <code>inner&#95;product</code>); often slower than tuned kernels but allows custom operators <span class="cite">L04 p.17</span>.
[easy] a copy engine, and why does it matter for overlap? | Hardware that copies data independently of the SMs; the number of copy engines limits how many copies run at once <span class="cite">L04 pp.19–20</span>.
[hard] a grid-stride loop, and what does it decouple? | A loop where each thread steps by <code>blockDim.x·gridDim.x</code>; it decouples the launch size (and the size of <code>block&#95;sums</code>) from <code>n</code> <span class="cite">L04 pp.12, 16</span>.
[hard] the difference between a monoid and a semigroup? | A monoid has a neutral element; a semigroup does not, so missing elements need conditionals (divergence) <span class="cite">L04 p.11</span>.
[hard] the legacy default stream? | The implicit default stream that synchronises with all other streams unless they were created with <code>cudaStreamNonBlocking</code> <span class="cite">L04 p.25</span>.
[hard] a cooperative launch? | A special launch that guarantees all blocks are resident at once, needed for <code>grid&#95;group::sync()</code> <span class="cite">L04 p.30</span>.
[hard] the three phases of graph submission? | Definition (explicit nodes or stream capture), instantiation (validate and set up an executable graph), execution (launch it in a stream, any number of times) <span class="cite">L04 p.31</span>.
[hard] atomic scope? | Who is ordered by the atomic: device-wide by default (block-wide on shared memory), <code>&#95;block</code> narrower, <code>&#95;system</code> wider (also CPU and other devices) <span class="cite">L04 p.28</span>.
[hard] pairwise summation, and why is its error <code>O(ε log n)</code>? | Adding in a balanced tree: each value takes part in only <code>log n</code> roundings, not <code>n</code> as in a serial loop <span class="cite">L04 p.7</span>.
[hard] the cost <code>O(n/p + log p)</code>? | <code>p</code> threads each sum <code>n/p</code> values serially, then one block tree takes <code>log p</code> steps <span class="cite">L04 p.14</span>.
[hard] <code>--expt-relaxed-constexpr</code>? | An nvcc flag that lets device code call <code>constexpr</code> host functions such as <code>std::min</code> <span class="cite">L04 p.6</span>.
[hard] stream capture? | Record the operations issued to a stream into a graph instead of running them; they run only when the graph is launched <span class="cite">L04 pp.31–32</span>.
```

<h2 id="calc">10 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] Exact value of <code>0 + 1 + … + (2²⁰ − 1)</code>?
S: <code>n(n − 1)/2 = 1,048,576 · 1,048,575 / 2 = 549,755,289,600</code> <span class="cite">L04 p.18</span>.

Q: [easy] <code>n&#95;grid = 2048</code>. How many threads does <code>block&#95;sum&#95;kernel</code> use?
S: <code>2048 / 2 = 1024</code> <span class="cite">L04 p.16</span>.

Q: [easy] <code>n&#95;block = 1024</code>, <code>n&#95;grid = 2048</code>. Stride of the grid-stride loop?
S: <code>1024 · 2048 = 2,097,152</code> <span class="cite">L04 p.12</span>.

Q: [easy] <code>n = 2²⁶</code> with that launch. Values per thread?
S: <code>2²⁶ / 2²¹ = 32</code> <span class="cite">L04 p.10</span>.

Q: [easy] Per chunk: copy in 2 ms, kernel 3 ms, copy out 2 ms. 3 chunks in one stream: total?
S: <code>3 · 7 = 21 ms</code> <span class="cite">L04 p.20</span>.

Q: [easy] <code>n&#95;block = 512</code>, <code>n&#95;grid = 1024</code>. Threads, stride of the grid-stride loop, and values per thread for <code>n = 2²⁴</code>?
S: <code>2¹⁹ = 524,288</code> threads; stride <code>524,288</code>; <code>2²⁴ / 2¹⁹ = 32</code> values per thread <span class="cite">L04 pp.10, 12</span>.

Q: [easy] Per chunk: copy in 1 ms, kernel 2 ms, copy out 1 ms. 4 chunks in one stream: total?
S: <code>4 · 4 = 16 ms</code> <span class="cite">L04 p.19</span>.

Q: [easy] Sum of <code>0 + 1 + … + 999</code>?
S: <code>999·1000/2 = 499,500</code> <span class="cite">L04 p.18</span>.

Q: [easy] The C++ serial float result is 549,821,087,744, the exact sum 549,755,289,600. Absolute error?
S: <code>65,798,144</code>, relative about <code>1.2·10⁻⁴</code>; CUDA's result was exact <span class="cite">L04 p.18</span>.

Q: [easy] 2048 block sums are reduced by <code>&lt;&lt;&lt;1, 1024&gt;&gt;&gt;</code>. Values per thread in the first step?
S: <code>2048/1024 = 2</code> <span class="cite">L04 p.16</span>.

Q: [hard] Same chunks in 3 streams, two copy engines, kernels do not overlap each other. Total?
S: Kernel-bound: <code>2 + 3·3 + 2 = 13 ms</code> <span class="cite">L04 pp.20–21</span>.

Q: [hard] Same, but 8 chunks. Pipelined and serial times?
S: <code>2 + 8·3 + 2 = 28 ms</code> vs <code>8·7 = 56 ms</code>: 2× faster <span class="cite">L04 p.20</span>.

Q: [hard] <code>n = 2²⁰</code>, <code>p = 2¹⁰</code>. Compare <code>n/p + log₂p</code> with <code>n·log₂p / p</code>.
S: <code>1024 + 10 = 1034</code> vs <code>10,240</code> — about 10× fewer steps <span class="cite">L04 p.14</span>.

Q: [hard] How far is the C++ serial float result from the exact sum, relatively?
S: <code>549,821,087,744 − 549,755,289,600 = 65,798,144</code>, about <code>1.2·10⁻⁴</code> relative <span class="cite">L04 p.18</span>.

Q: [hard] 1,000,000 threads each do one <code>atomicAdd</code> on the same address vs on 1,000 different addresses. How many updates per address in each case?
S: 1,000,000 on one address vs 1,000 per address — contention, and with it the cost, drops roughly 1000-fold <span class="cite">L04 p.29</span>.

Q: [hard] Same chunks (1/2/1 ms), 4 streams, two copy engines, kernels do <em>not</em> overlap each other. Total time?
S: Copy-ins end at 1, 2, 3, 4 ms; kernels run 1–3, 3–5, 5–7, 7–9; last copy-out 9–10: <code>10 ms</code> (kernel-bound) <span class="cite">L04 pp.19–20</span>.

Q: [hard] Chunks: copy in 2, kernel 1, copy out 2 ms; 4 chunks; two copy engines. Pipelined time and serial time?
S: Copy-ins end at 2, 4, 6, 8; last kernel 8–9; last copy-out 9–11: <code>11 ms</code> against <code>4·5 = 20 ms</code> serial <span class="cite">L04 pp.19–20</span>.

Q: [hard] Grid-stride loop with 256 threads in total, <code>n = 1000</code>. How many values do threads 0 and 255 process?
S: Thread 0: indices 0, 256, 512, 768 → 4 values. Thread 255: 255, 511, 767 → 3 values (<code>1000 = 3·256 + 232</code>: threads 0–231 get 4) <span class="cite">L04 p.12</span>.

Q: [hard] Two fused-able kernels each read 1 GB and write 1 GB. Memory traffic and time at 8.2 TB/s, unfused and fused?
S: Unfused: 4 GB → <code>≈ 0.49 ms</code>. Fused (intermediate stays in registers): 2 GB → <code>≈ 0.24 ms</code>, plus one launch less <span class="cite">L04 p.13</span>.

Q: [hard] <code>2²⁰</code> values, one <code>atomicAdd</code> per element on one address vs one per block of 1024. How many atomics on that address?
S: <code>2²⁰ = 1,048,576</code> against <code>2²⁰/1024 = 1024</code>: 1024× fewer contended operations <span class="cite">L04 p.29</span>.
```

<h2 id="code">11 · Read the code</h2>

<p>Short snippets only — a few lines each. Say what they do or what is wrong, then open the answer.</p>

```code
Q: [easy] Why <code>-0.f</code>?<pre><code>float thread&#95;sum = -0.f;</code></pre>
S: It is the neutral element of float addition, so threads without data do not change the sum (and no conditionals are needed) <span class="cite">L04 p.11</span>.

Q: [easy] Which stream does this run in?<pre><code>kernel&lt;&lt;&lt;g, b&gt;&gt;&gt;(…);</code></pre>
S: The default stream (no 4th parameter) <span class="cite">L04 p.24</span>.

Q: [easy] What does this loop do?<pre><code>for(auto i0 = static&#95;cast&lt;std::size&#95;t&gt;(blockIdx.x) &#42; blockDim.x; i0 &lt; n;&#10;	i0 += blockDim.x &#42; gridDim.x)</code></pre>
S: Grid-stride loop: each thread visits one element per tile of <code>blockDim.x · gridDim.x</code> elements <span class="cite">L04 p.12</span>.

Q: [easy] Can these two kernels overlap?<pre><code>k1&lt;&lt;&lt;g, b, 0, s1&gt;&gt;&gt;();&#10;k2&lt;&lt;&lt;g, b, 0, s2&gt;&gt;&gt;();</code></pre>
S: Yes, if resources allow and <code>s1</code>, <code>s2</code> are different streams: there is no order between streams <span class="cite">L04 pp.21–22</span>.

Q: [easy] What does this enable?<pre><code>auto add = &#91;&#93; &#95;&#95;host&#95;&#95; &#95;&#95;device&#95;&#95; (float a, float b) { return a + b; };</code></pre>
S: One lambda usable on host and device; needs <code>--extended-lambda</code> <span class="cite">L04 p.6</span>.

Q: [easy] What does the second call do?<pre><code>cudaEventRecord(ev, s0);&#10;cudaStreamWaitEvent(s1, ev);</code></pre>
S: Work submitted to <code>s1</code> afterwards waits until everything queued in <code>s0</code> before the record has finished. <span class="cite">L04 pp.22–24</span>

Q: [easy] Which scope does this atomic have?<pre><code>&#95;&#95;shared&#95;&#95; float s&#91;1&#93;;&#10;atomicAdd(&amp;s&#91;0&#93;, x);</code></pre>
S: Block-wide: only the threads of this block can see the shared variable. <span class="cite">L04 p.28</span>

Q: [easy] Why will these copies not overlap?<pre><code>cudaMemcpy(d1, h1, n, cudaMemcpyHostToDevice);   // stream s1 intended</code></pre>
S: <code>cudaMemcpy</code> is synchronous and has no stream argument. Use <code>cudaMemcpyAsync(…, s1)</code>. <span class="cite">L03 p.15; L04 p.19</span>

Q: [easy] Who waits here?<pre><code>cudaEventSynchronize(ev);</code></pre>
S: The CPU (host thread) blocks until the event has been reached. <span class="cite">L04 pp.22–24</span>

Q: [easy] Why start at <code>-INFINITY</code>?<pre><code>float m = -INFINITY;&#10;m = fmaxf(m, v);</code></pre>
S: It is the neutral element of <code>max</code>: threads without data can take part without conditionals. <span class="cite">L04 p.11</span>

Q: [hard] What is wrong?<pre><code>kernel1&lt;&lt;&lt;g, b, 0, s0&gt;&gt;&gt;(buf);&#10;cudaStreamWaitEvent(s1, ev);&#10;cudaEventRecord(ev, s0);&#10;kernel2&lt;&lt;&lt;g, b, 0, s1&gt;&gt;&gt;(buf);</code></pre>
S: Wait before record: <code>kernel2</code> does not wait for <code>kernel1</code> and may read <code>buf</code> too early. Record first, then wait <span class="cite">L04 pp.23–24</span>.

Q: [hard] Streams made with plain <code>cudaStreamCreate</code>, legacy default stream. What can overlap?<pre><code>k1&lt;&lt;&lt;g, b, 0, s1&gt;&gt;&gt;();&#10;k0&lt;&lt;&lt;g, b&gt;&gt;&gt;();&#10;k2&lt;&lt;&lt;g, b, 0, s2&gt;&gt;&gt;();</code></pre>
S: Nothing: <code>k0</code> in the legacy default stream waits for <code>k1</code>, and <code>k2</code> waits for <code>k0</code> <span class="cite">L04 p.25</span>.

Q: [hard] Name two problems.<pre><code>if(i &lt; n)&#10;	atomicAdd(result, a&#91;i&#93; &#42; b&#91;i&#93;);</code></pre>
S: Non-deterministic float result (order changes), and heavy contention on one address — plus it is not generic for other operators <span class="cite">L04 p.29</span>.

Q: [hard] Why is this not enough for a global sum?<pre><code>partial&#91;threadIdx.x&#93; = thread&#95;sum;&#10;&#95;&#95;syncthreads();&#10;// … tree in shared memory …&#10;if(threadIdx.x == 0) block&#95;sums&#91;blockIdx.x&#93; = partial&#91;0&#93;;</code></pre>
S: It only sums within each block. The per-block results need a second pass — a second kernel launch, which acts as a join <span class="cite">L04 pp.9–10</span>.

Q: [hard] When do these kernels actually run?<pre><code>cudaStreamBeginCapture(stream&#91;0&#93;, cudaStreamCaptureModeGlobal);&#10;k1&lt;&lt;&lt;g, b, 0, stream&#91;0&#93;&gt;&gt;&gt;();&#10;k2&lt;&lt;&lt;g, b, 0, stream&#91;0&#93;&gt;&gt;&gt;();&#10;// end capture, instantiate …&#10;cudaGraphLaunch(graph&#95;exec, stream&#91;1&#93;);</code></pre>
S: Only at <code>cudaGraphLaunch</code>. During capture they are recorded, not executed <span class="cite">L04 p.32</span>.

Q: [hard] What is wrong with this grid-stride loop?<pre><code>for(auto i = blockIdx.x &#42; blockDim.x + threadIdx.x; i &lt; n; i += blockDim.x)&#10;	sum += a&#91;i&#93;;</code></pre>
S: The stride must be <code>blockDim.x · gridDim.x</code>. With <code>blockDim.x</code> only, different blocks process the same elements and values are counted several times. <span class="cite">L04 p.12</span>

Q: [hard] Does the copy wait for the kernel?<pre><code>kernel&lt;&lt;&lt;g, b&gt;&gt;&gt;(d);                  // default stream&#10;cudaMemcpyAsync(h, d, n, cudaMemcpyDeviceToHost, s1);</code></pre>
S: Yes, with the legacy default stream and a normally created <code>s1</code>: the default stream synchronises with all other streams, unless they were created with <code>cudaStreamNonBlocking</code>. <span class="cite">L04 p.25</span>

Q: [hard] Why does this fail to compile?<pre><code>&#95;&#95;global&#95;&#95; void k(float&#42; x, float lo) { x&#91;0&#93; = std::min(x&#91;0&#93;, lo); }</code></pre>
S: <code>std::min</code> is a <code>constexpr</code> host function. Device code may call it only with <code>--expt-relaxed-constexpr</code>. <span class="cite">L04 p.6</span>

Q: [hard] What can be fused here, and what is saved?<pre><code>k1&lt;&lt;&lt;g, b&gt;&gt;&gt;(in, tmp);&#10;k2&lt;&lt;&lt;g, b&gt;&gt;&gt;(tmp, out);</code></pre>
S: Compute <code>k2(k1(in))</code> in one kernel with the intermediate in registers: saves the global-memory write and read of <code>tmp</code> and one launch overhead. <span class="cite">L04 p.13</span>

Q: [hard] Why might this fail for a huge grid?<pre><code>cudaLaunchCooperativeKernel(k, grid, block, args);</code></pre>
S: A cooperative launch needs all blocks resident on the GPU at once so that a grid-wide barrier cannot deadlock; grids larger than that fail. <span class="cite">L04 p.30</span>
```

<h2 id="exam">12 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Explain.</strong> What is kernel fusion? Explain it with the scalar product <span class="cite">L04 pp.12–13</span>.
[easy] <strong>Explain.</strong> What is a stream, and how do streams add task parallelism <span class="cite">L04 p.19</span>?
[easy] <strong>Explain.</strong> Why <code>-0.f</code> and not <code>0.f</code> as the neutral element? What is a monoid vs a semigroup <span class="cite">L04 p.11</span>?
[easy] <strong>Explain.</strong> Float addition is not associative. Why is a parallel reduction still fine — and even more accurate <span class="cite">L04 pp.7, 18</span>?
[easy] <strong>Argue.</strong> Give three reasons not to compute an inner product with <code>atomicAdd</code> <span class="cite">L04 p.29</span>.
[easy] <strong>Explain.</strong> A kernel launch behaves like a join. What ordering does this give within one stream, and how does the scalar product use it <span class="cite">L04 p.9</span>?
[easy] <strong>Compare.</strong> What do CUB and Thrust offer, and what is one drawback of Thrust <span class="cite">L04 pp.15–17</span>?
[easy] <strong>Explain.</strong> List the atomic operations, the supported word sizes and the three scopes <span class="cite">L04 p.28</span>.
[easy] <strong>Explain.</strong> What do <code>cudaEventRecord</code>, <code>cudaStreamWaitEvent</code> and <code>cudaEventSynchronize</code> each do, and who waits <span class="cite">L04 pp.22–24</span>?
[easy] <strong>Explain.</strong> What do <code>&#95;&#95;host&#95;&#95; &#95;&#95;device&#95;&#95;</code>, <code>--extended-lambda</code> and <code>--expt-relaxed-constexpr</code> enable <span class="cite">L04 p.6</span>?
[hard] <strong>Explain.</strong> <code>&#95;&#95;syncthreads()</code> cannot synchronise blocks. How does the scalar product still produce one global sum? Name the role of each kernel <span class="cite">L04 pp.9–16</span>.
[hard] <strong>Compute.</strong> <code>n = 2²⁶</code>, 1024 × 2048 threads: values per thread and the asymptotic cost of the whole computation <span class="cite">L04 pp.10, 14</span>.
[hard] <strong>Draw.</strong> The timeline of the event example on slide 24. Which kernels can overlap? What changes if the wait comes before the record <span class="cite">L04 pp.22–24</span>?
[hard] <strong>Explain.</strong> Why can one launch without a stream argument destroy all overlap? Name two fixes <span class="cite">L04 p.25</span>.
[hard] <strong>Compare.</strong> Kernel launches, cooperative groups and graphs: what each gives you, and the limit of a grid-wide cooperative sync <span class="cite">L04 pp.27, 30–31</span>.
[hard] <strong>Interpret.</strong> In the lecture's test, CUDA float was exact, C++ float was off by 65,798,144 and Thrust float by 32,768. Explain the ranking using the error bounds <span class="cite">L04 pp.7, 18</span>.
[hard] <strong>Design.</strong> Three chunks, three streams, two copy engines, kernels that do not overlap: draw the timeline and name what limits the total time <span class="cite">L04 pp.19–21</span>.
[hard] <strong>Explain.</strong> Why does a grid-wide sync need a cooperative launch, and what limits the grid size <span class="cite">L04 p.30</span>?
[hard] <strong>Explain.</strong> How can an iterative solver check convergence without stalling the GPU (residual copy in a separate stream) <span class="cite">L04 p.26</span>?
[hard] <strong>Explain.</strong> Why use CUDA graphs? Describe the three phases, stream capture and the limit on concurrent runs of one graph <span class="cite">L04 pp.31–32</span>.
```

## Read next

<p>Primary source: <a href="https://docs.nvidia.com/cuda/cuda-c-programming-guide/#asynchronous-concurrent-execution">CUDA Programming Guide — Asynchronous Concurrent Execution</a> and <a href="https://docs.nvidia.com/cuda/cuda-c-programming-guide/#atomic-functions">Atomic Functions</a>. Applied practice: lessons <a href="0006-atomics-and-histograms.html">0006</a> and <a href="0010-streams-events-overlap.html">0010</a>. Then review with the <a href="../reference/l04-sync-across-blocks.html">L04 cheat sheet</a>.</p>
