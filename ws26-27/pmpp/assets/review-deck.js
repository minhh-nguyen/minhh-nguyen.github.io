/* review-deck.js — the spaced-review deck for learn/.
   Rendered by drills.js into any element with [data-review-deck].

   Card fields
     id    stable, unique; never rename (it keys the saved schedule)
     tag   the lesson it trains: L0001 … L0008, or EXAM for integrative questions
     kind  "recall" (explain from memory) · "predict" (compute a number / outcome) · "bug" (find the defect)
     q     question, HTML allowed
     code  optional plain-text snippet (escaped when rendered)
     a     model answer, HTML allowed
     link  optional relative link (from lessons/) back to the teaching material

   Rules for adding cards
     - One idea per card. If the model answer needs two paragraphs, split the card.
     - Every bug snippet is generic course code, never exercise code.
     - Add a card only after the idea was taught in a lesson. */

window.REVIEW_DECK = [
	/* ---------- L0001 — thread index and bounds ---------- */
	{
		id: "d-0001-surplus",
		tag: "L0001",
		kind: "predict",
		q: "Launch <code>&lt;&lt;&lt;dim3(126, 95), dim3(32, 32)&gt;&gt;&gt;</code> over a 4032 × 3024 image, one thread per pixel. How many threads fail the bounds check, and on which axis?",
		a: "<p>Columns: 126 · 32 = 4032, exact. Rows: 95 · 32 = 3040, so 16 surplus rows. 16 · 4032 = <strong>64,512</strong> threads, all in the last block row, all failing <code>y &lt; h</code>.</p>",
		link: "0002-from-loops-to-kernels.html"
	},
	{
		id: "d-0001-address",
		tag: "L0001",
		kind: "recall",
		q: "Write the global x, global y and the linear address of a pixel in a row-major image, and say which built-in must vary along x — and why.",
		a: "<p><code>x = blockIdx.x·blockDim.x + threadIdx.x</code>, <code>y = blockIdx.y·blockDim.y + threadIdx.y</code>, <code>addr = x + y·w</code>. <code>threadIdx.x</code> must run along x because consecutive lanes of a warp then touch consecutive addresses (coalescing).</p>",
		link: "0001-thread-index-and-bounds.html"
	},
	{
		id: "d-0001-guard",
		tag: "L0001",
		kind: "bug",
		q: "Launched with <code>compute_dim(n, 256)</code> blocks of 256 threads, for any <code>n</code>. What is wrong?",
		code: "__global__ void scale(float const* in, float* out, int n)\n{\n\tint i = blockIdx.x * blockDim.x + threadIdx.x;\n\tout[i] = 2.0f * in[i];\n}",
		a: "<p>No bounds check. When <code>n</code> is not a multiple of 256 the last block has surplus threads with <code>i ≥ n</code>, which read and write past the allocation — silent corruption or a crash. Needs <code>if(i &gt;= n) return;</code> before the access.</p>",
		link: "0001-thread-index-and-bounds.html"
	},

	/* ---------- L0002 — from loops to kernels ---------- */
	{
		id: "d-0002-three-questions",
		tag: "L0002",
		kind: "recall",
		q: "Which three questions do you answer before writing any kernel?",
		a: "<p>(1) What is the unit of parallelism (pixel, column, element)? → 1D or 2D launch. (2) How many units? → <code>grid = ⌈n / block⌉</code>. (3) Are there surplus threads? → if yes, a guard is required.</p>",
		link: "0002-from-loops-to-kernels.html"
	},
	{
		id: "d-0002-1d-launch",
		tag: "L0002",
		kind: "predict",
		q: "A kernel over a w × h image is launched as <code>&lt;&lt;&lt;compute_dim(w, 64), 64&gt;&gt;&gt;</code>. What is the unit of parallelism, and what value does <code>blockIdx.y</code> have in every thread?",
		a: "<p>One <strong>column</strong> per thread — only the width was used to size the grid. <code>gridDim.y = 1</code>, so <code>blockIdx.y = 0</code> everywhere. Rows must be a loop inside the thread; using <code>blockIdx.y</code> as the row processes only row 0.</p>",
		link: "0002-from-loops-to-kernels.html"
	},
	{
		id: "d-0002-kernel-is-body",
		tag: "L0002",
		kind: "recall",
		q: "In one sentence: what is a kernel, relative to the serial loop it replaces?",
		a: "<p>The <em>body</em> of the loop plus a reconstruction of the loop index from <code>blockIdx</code>, <code>blockDim</code>, <code>threadIdx</code> — the loop itself disappears and is replaced by the launch.</p>",
		link: "0002-from-loops-to-kernels.html"
	},

	/* ---------- L0003 — memory spaces ---------- */
	{
		id: "d-0003-pcie",
		tag: "L0003",
		kind: "predict",
		q: "A 48.77 MB image: roughly how long does one PCIe 5.0 ×16 copy take (63 GB/s), and how does that compare to one full read from GPU memory (8.2 TB/s)?",
		a: "<p>≈ 0.77 ms over PCIe vs ≈ 6 µs from GPU memory — about <strong>130×</strong>. Design rule: copy in once, run many kernels, copy out once.</p>",
		link: "0003-choosing-memory-spaces.html"
	},
	{
		id: "d-0003-sizeof",
		tag: "L0003",
		kind: "bug",
		q: "The image is <code>uint32</code> pixels. The result is correct in the top quarter and garbage below. Why?",
		code: "cudaMemcpy(d_img, h_img, width * height, cudaMemcpyHostToDevice);",
		a: "<p>The byte count is missing <code>sizeof(std::uint32_t)</code>: it copies <code>w·h</code> <em>bytes</em> = a quarter of the data. Nothing crashes — a classic silent failure.</p>",
		link: "0003-choosing-memory-spaces.html"
	},
	{
		id: "d-0003-managed",
		tag: "L0003",
		kind: "recall",
		q: "Give two concrete reasons the slides give for not using managed memory everywhere.",
		a: "<p>It hides the transfer, it does not make it faster: you no longer know <em>where</em> the data is or <em>when</em> it moves, so you cannot measure or optimise transfers (prefetching has to be added deliberately).</p>",
		link: "0003-choosing-memory-spaces.html"
	},

	/* ---------- L0004 — shared memory and reduction ---------- */
	{
		id: "d-0004-break",
		tag: "L0004",
		kind: "bug",
		q: "This block reduction hangs. Explain exactly which threads wait for whom.",
		code: "for(int m = blockDim.x / 2; m >= 1; m /= 2)\n{\n\tif(threadIdx.x >= m)\n\t\tbreak;\n\ts[threadIdx.x] += s[threadIdx.x + m];\n\t__syncthreads();\n}",
		a: "<p>In the first iteration the upper half of the block breaks out of the loop; the lower half reaches <code>__syncthreads()</code>, which waits for <em>all</em> threads of the block — those that left never arrive. The barrier must be outside the condition; the condition guards only the addition.</p>",
		link: "0004-shared-memory-and-reduction.html"
	},
	{
		id: "d-0004-barrier-count",
		tag: "L0004",
		kind: "predict",
		q: "Tree reduction of 256 values in one block, the version from lesson 0004 (load, barrier, then one barrier per level). How many <code>__syncthreads()</code> calls are executed?",
		a: "<p>log₂ 256 = 8 levels → 8 barriers, plus 1 after loading = <strong>9</strong>.</p>",
		link: "0004-shared-memory-and-reduction.html"
	},
	{
		id: "d-0004-neutral",
		tag: "L0004",
		kind: "recall",
		q: "Surplus threads in a float sum reduction must contribute a neutral element. Which value, and why not the obvious one?",
		a: "<p><code>-0.f</code>. <code>x + (-0.f) = x</code> for every x, including <code>-0.f</code>; but <code>(-0.f) + 0.f = 0.f</code>, so padding with <code>0.f</code> flips the sign when all inputs are <code>-0.f</code>.</p>",
		link: "0004-shared-memory-and-reduction.html"
	},
	{
		id: "d-0004-race-symptom",
		tag: "L0004",
		kind: "recall",
		q: "You forgot the barrier between two levels of a shared-memory reduction. What does the output look like, and how do you detect it?",
		a: "<p>No crash. The result is one of several plausible-looking wrong values and can <strong>change between runs</strong>. Detect by running several times and by comparing against a known total.</p>",
		link: "0004-shared-memory-and-reduction.html"
	},

	/* ---------- L0005 — warps, divergence, coalescing ---------- */
	{
		id: "d-0005-warp-of-thread",
		tag: "L0005",
		kind: "predict",
		q: "Block 16 × 16. Thread <code>(threadIdx.x, threadIdx.y) = (3, 5)</code>: which warp and which lane?",
		a: "<p><code>tid = 3 + 5·16 = 83</code> → warp <code>83 / 32 = 2</code>, lane <code>83 % 32 = 19</code>. With 16-wide blocks, one warp covers <em>two</em> rows.</p>",
		link: "0005-warps-divergence-coalescing.html"
	},
	{
		id: "d-0005-swapped",
		tag: "L0005",
		kind: "bug",
		q: "Results are correct but the kernel is ~10× slower than expected on a 4032-wide image. Why?",
		code: "auto x = blockIdx.y * blockDim.y + threadIdx.y;\nauto y = blockIdx.x * blockDim.x + threadIdx.x;\ndst[x + y * w] = f(src[x + y * w]);",
		a: "<p>x and y are swapped: consecutive lanes now differ in <code>y</code>, so they touch addresses <code>w · 4 = 16,128</code> bytes apart — 32 transactions per warp instead of 1. Coalescing is destroyed.</p>",
		link: "0005-warps-divergence-coalescing.html"
	},
	{
		id: "d-0005-divergence-free",
		tag: "L0005",
		kind: "recall",
		q: "Which of these branches cause warp divergence: <code>if(blockIdx.x == 0)</code>, <code>if(threadIdx.x % 2)</code>, <code>if(pixel &gt; 128)</code>? Why?",
		a: "<p>Not the first: the whole block, hence every warp, goes the same way. The second always diverges (half the lanes per branch). The third depends on data — it diverges whenever lanes of one warp see different pixel values.</p>",
		link: "0005-warps-divergence-coalescing.html"
	},
	{
		id: "d-0005-bank",
		tag: "L0005",
		kind: "predict",
		q: "A warp reads <code>s[lane * stride]</code> (4-byte words). Conflict degree for stride 2, 3, 32, 33?",
		a: "<p>2 → 2-way, 3 → none (gcd(3, 32) = 1), 32 → 32-way, 33 → none. Bank = word address mod 32.</p>",
		link: "0005-warps-divergence-coalescing.html"
	},

	/* ---------- L0006 — atomics and histograms ---------- */
	{
		id: "d-0006-flat",
		tag: "L0006",
		kind: "recall",
		q: "Your histogram bars are nearly flat. Name the three diagnostics that tell lost updates apart from processing too few pixels.",
		a: "<p>Sum of all bins: ≪ pixel count but not a clean number → lost updates (race). Sum exactly equal to the width (e.g. 4032) → only one row processed (launch/loop mismatch). Two runs giving different sums → definitely a race.</p>",
		link: "0006-atomics-and-histograms.html"
	},
	{
		id: "d-0006-privatise",
		tag: "L0006",
		kind: "recall",
		q: "In a shared-memory privatised histogram, why are there two barriers, and why is the final flush still atomic?",
		a: "<p>Barrier 1: the shared bins must be zeroed before anyone increments them. Barrier 2: all shared increments must be complete before anyone flushes. The flush is atomic because many <em>blocks</em> add into one global histogram concurrently.</p>",
		link: "0006-atomics-and-histograms.html"
	},
	{
		id: "d-0006-atomics-count",
		tag: "L0006",
		kind: "predict",
		q: "Image of 12,192,768 pixels, 63 blocks, 32 bins. Global atomics with the naive global-atomic version vs the privatised version?",
		a: "<p>Naive: one per pixel = 12,192,768. Privatised: 63 · 32 = 2,016. About <strong>6,000×</strong> fewer global atomics, and on far fewer contended moments.</p>",
		link: "0006-atomics-and-histograms.html"
	},

	/* ---------- L0007 — scan and compaction ---------- */
	{
		id: "d-0007-exclusive",
		tag: "L0007",
		kind: "predict",
		q: "Exclusive scan of <code>[2, 0, 3, 1, 4]</code>?",
		a: "<p><code>[0, 2, 2, 5, 6]</code> — each entry is the sum of everything <em>before</em> it. (Inclusive would be <code>[2, 2, 5, 6, 10]</code>.)</p>",
		link: "0007-scan-and-compaction.html"
	},
	{
		id: "d-0007-compact",
		tag: "L0007",
		kind: "recall",
		q: "Why is stream compaction done with a scan rather than with an <code>atomicAdd</code> on an output counter?",
		a: "<p>The exclusive scan of the keep-flags gives every kept element a unique, contiguous output index <em>in input order</em>. An atomic counter also gives unique slots, but the order becomes nondeterministic, and all threads contend on one address.</p>",
		link: "0007-scan-and-compaction.html"
	},
	{
		id: "d-0007-hs-work",
		tag: "L0007",
		kind: "recall",
		q: "Hillis–Steele scan: number of steps, total work, and why it cannot run in place without care.",
		a: "<p>log₂ n steps, O(n log n) work (not work-efficient). Step d reads values written in step d/2, so it needs a barrier between steps and double buffering (separate source and destination), otherwise a thread may read an already-updated neighbour.</p>",
		link: "0007-scan-and-compaction.html"
	},

	/* ---------- L0008 — tiled stencil with halo ---------- */
	{
		id: "d-0008-tile-size",
		tag: "L0008",
		kind: "predict",
		q: "Block 16 × 16, 5 × 5 filter. Input tile size, loads per output, and the naive loads per output?",
		a: "<p>r = 2 → tile 20 × 20 = 400 words; 400 / 256 ≈ <strong>1.56</strong> loads per output vs 25 naive — about 16× fewer.</p>",
		link: "0008-tiled-stencil-with-halo.html"
	},
	{
		id: "d-0008-early-return",
		tag: "L0008",
		kind: "bug",
		q: "Tiled convolution, image height not a multiple of the block height. The kernel hangs or the bottom rows are wrong. Why?",
		code: "if(x >= w || y >= h)\n\treturn;\nload_my_part_of_tile(...);\n__syncthreads();\ncompute_and_write(...);",
		a: "<p>Out-of-image threads return before loading their part of the tile and before the barrier: tile words stay unwritten and <code>__syncthreads()</code> is reached by only part of the block. Fix the order: everyone loads (clamped) → barrier → guard only the final write.</p>",
		link: "0008-tiled-stencil-with-halo.html"
	},
	{
		id: "d-0008-bank-34",
		tag: "L0008",
		kind: "recall",
		q: "A 34-word-wide shared tile. When does it cause 2-way bank conflicts, and when does it cause none?",
		a: "<p>A warp reading one <em>row</em> (consecutive columns) hits 32 distinct banks → none; this is the case in a 32 × 32 block. A warp reading down a <em>column</em> steps 34 words → bank <code>2·row mod 32</code> → 2-way. Padding the width to 35 fixes the column case.</p>",
		link: "0008-tiled-stencil-with-halo.html"
	},
	{
		id: "d-0008-constant",
		tag: "L0008",
		kind: "recall",
		q: "Why is the filter kernel a good fit for <code>__constant__</code> memory?",
		a: "<p>It is small, read-only during the kernel, and all lanes of a warp read the <em>same</em> tap at the same time — the access pattern constant memory serves with a single broadcast.</p>",
		link: "0008-tiled-stencil-with-halo.html"
	},

	/* ---------- L0010 — streams, events, overlap ---------- */
	{
		id: "d-0010-pipeline",
		tag: "L0010",
		kind: "predict",
		q: "Per chunk: H2D 2 ms, kernel 3 ms, D2H 2 ms; 4 chunks in 4 streams, two copy engines, pinned memory, kernels do not overlap each other. Total time vs serial?",
		a: "<p>Kernel-bound: <code>2 + 4·3 + 2 = 16 ms</code> vs <code>4·7 = 28 ms</code> serially.</p>",
		link: "0010-streams-events-overlap.html"
	},
	{
		id: "d-0010-no-overlap",
		tag: "L0010",
		kind: "recall",
		q: "Name three reasons a multi-stream copy/compute pipeline shows no overlap.",
		a: "<p>(1) Host buffers are pageable, not pinned (<code>cudaMallocHost</code>) → async copies are staged/synchronous. (2) Work goes to the legacy default stream (forgotten stream argument), which synchronises with all blocking streams. (3) A kernel already occupies the whole GPU (threads, registers, shared memory), so nothing else fits.</p>",
		link: "0010-streams-events-overlap.html"
	},
	{
		id: "d-0010-event-order",
		tag: "L0010",
		kind: "bug",
		q: "kernel2b reads kernel1's output, but sometimes sees stale data. Why?",
		code: "kernel1<<<g, b, 0, s0>>>(buf);\ncudaStreamWaitEvent(s1, ev);\ncudaEventRecord(ev, s0);\nkernel2b<<<g, b, 0, s1>>>(buf);",
		a: "<p>The wait is issued before the record, so it refers to an earlier (or no) record and does not wait for <code>kernel1</code>. Record first, then wait: <code>cudaEventRecord(ev, s0); cudaStreamWaitEvent(s1, ev);</code></p>",
		link: "0010-streams-events-overlap.html"
	},
	{
		id: "d-0010-graph-phases",
		tag: "L0010",
		kind: "recall",
		q: "The three phases of CUDA graph work submission, and what happens to kernels launched during stream capture?",
		a: "<p>Define (explicit nodes or stream capture) → instantiate (validate, set up an executable graph) → launch in a stream, any number of times. During capture kernels are recorded, not executed.</p>",
		link: "0010-streams-events-overlap.html"
	},
	{
		id: "d-0010-default-stream",
		tag: "L0010",
		kind: "recall",
		q: "Legacy vs per-thread default stream: how does each interact with other streams, and which nvcc flag selects it?",
		a: "<p>Legacy (<code>--default-stream legacy</code>, the default): one implicit stream that synchronises with all other streams unless they were created <code>cudaStreamNonBlocking</code>. Per-thread (<code>--default-stream per-thread</code>): one default stream per CPU thread, no implicit synchronisation.</p>",
		link: "0010-streams-events-overlap.html"
	},

	/* ---------- L0011 — work-efficient scan, partition, sort ---------- */
	{
		id: "d-0011-blelloch-trace",
		tag: "L0011",
		kind: "predict",
		q: "Work-efficient scan of <code>[1, 2, 3, 4]</code>: array after the up-sweep, and the final result.",
		a: "<p>Up-sweep d=1: <code>[1, 3, 3, 7]</code>; d=2: <code>[1, 3, 3, 10]</code>. Set last to 0: <code>[1, 3, 3, 0]</code>. Down-sweep d=2: <code>[1, 0, 3, 3]</code>; d=1: <code>[0, 1, 3, 6]</code> — the exclusive scan.</p>",
		link: "0011-work-efficient-scan-partition-sort.html"
	},
	{
		id: "d-0011-partition",
		tag: "L0011",
		kind: "predict",
		q: "Partition with <code>P = [0, 1, 0, 1]</code> using <code>f = exscan(¬P)</code>, <code>m</code>, <code>t = i − f + m</code>. New positions of d0..d3?",
		a: "<p><code>¬P = [1,0,1,0]</code>, <code>f = [0,1,1,2]</code>, <code>m = 2 + 0 = 2</code>. d0 → f=0, d1 → t=1−1+2=2, d2 → f=1, d3 → t=3−2+2=3. Order: <code>d0 d2 d1 d3</code>.</p>",
		link: "0011-work-efficient-scan-partition-sort.html"
	},
	{
		id: "d-0011-merge-path",
		tag: "L0011",
		kind: "recall",
		q: "How does merge path let p threads merge two sorted arrays without conflicts?",
		a: "<p>Thread t takes output position k = t·n/p, i.e. cross-diagonal i + j = k of the merge matrix <code>a[i] ≥ b[j]</code>. A binary search along that diagonal finds where the merge path crosses it — how many elements of a and b precede output k. Each thread then merges its n/p outputs serially. O(p log n) partitioning, O(n) merging.</p>",
		link: "0011-work-efficient-scan-partition-sort.html"
	},
	{
		id: "d-0011-sat",
		tag: "L0011",
		kind: "recall",
		q: "What is a summed-area table and why does it make box filters O(1)?",
		a: "<p>A 2-D inclusive scan: S(x,y) = sum of the rectangle (0,0)–(x,y). Any box sum = S(x₂,y₂) − S(x₁−1,y₂) − S(x₂,y₁−1) + S(x₁−1,y₁−1): four lookups regardless of box size.</p>",
		link: "0011-work-efficient-scan-partition-sort.html"
	},

	/* ---------- Slide knowledge (lectures 01–05) ---------- */
	{
		id: "d-k01-latency-throughput",
		tag: "KNOW",
		kind: "recall",
		q: "List four design features of a latency-oriented CPU and four of a throughput-oriented MPP.",
		a: "<p>CPU: low-latency ALUs/FPUs, large last-level caches, branch prediction, superscalar + out-of-order execution (also legacy OS/I/O support, high clocks, SMT). MPP: many FP units for throughput, very wide memory buses, fewer caches + programmable on-chip memory, wide SIMD/SIMT, simple control (no OoO), usually a coprocessor, lower clocks.</p>",
		link: "../reference/slide-checklist.html#l01"
	},
	{
		id: "d-k01-cuda-cores",
		tag: "KNOW",
		kind: "recall",
		q: "Why are 18,944 \"CUDA cores\" not comparable to 288 CPU cores? What is the right CPU-core analogue?",
		a: "<p>A CUDA core is roughly one FP32/INT32 arithmetic unit, not an independent core. The analogue of a CPU core is the <strong>SM</strong> (B300: 160 SMs × 128 CUDA cores).</p>",
		link: "../reference/slide-checklist.html#l01"
	},
	{
		id: "d-k02-key-abstractions",
		tag: "KNOW",
		kind: "recall",
		q: "The slides name three key abstractions of CUDA. Which?",
		a: "<p>A hierarchy of thread groups, shared memories, and barrier synchronisation.</p>",
		link: "../reference/slide-checklist.html#l02"
	},
	{
		id: "d-k02-opencl",
		tag: "KNOW",
		kind: "recall",
		q: "OpenCL names for: grid, block, thread, launch, shared memory, CUDA local memory, CUDA core, stream.",
		a: "<p>NDRange, work group, work item, enqueue, local memory, private memory, processing element, command queue.</p>",
		link: "../reference/slide-checklist.html#l02"
	},
	{
		id: "d-k02-dim3",
		tag: "KNOW",
		kind: "predict",
		q: "<code>dim3 block(64);</code> — what are <code>block.y</code> and <code>block.z</code>, and why?",
		a: "<p>Both 1: <code>dim3</code> is like <code>uint3</code> except unspecified components are initialised to 1. A 0 would mean zero threads.</p>",
		link: "../reference/slide-checklist.html#l02"
	},
	{
		id: "d-k03-assoc-noncomm",
		tag: "KNOW",
		kind: "recall",
		q: "Give three operations that are associative but not commutative. Can they be reduced in parallel?",
		a: "<p>Quaternion multiplication, square-matrix multiplication, concatenation. Yes — associativity is what a tree needs — but operand order must be kept, so you cannot reorder for nicer memory access.</p>",
		link: "../reference/slide-checklist.html#l03"
	},
	{
		id: "d-k03-local-memory",
		tag: "KNOW",
		kind: "recall",
		q: "Where does CUDA local memory physically live, who can access it, and when is it used?",
		a: "<p>In device memory (off-chip), private to one thread, interleaved so same-relative-address accesses coalesce. Used for arrays indexed in non-unrollable loops, the stack, and register spills.</p>",
		link: "../reference/slide-checklist.html#l03"
	},
	{
		id: "d-k04-atomics-vs-reduction",
		tag: "KNOW",
		kind: "recall",
		q: "<code>atomicAdd</code> supports float. Give the slides' three reasons not to compute a dot product with it.",
		a: "<p>Less generic (only certain types/operators; others via expensive <code>atomicCAS</code>), non-deterministic (float addition is not associative and the order varies with timing), less scalable (cost grows with contention on one address).</p>",
		link: "../reference/slide-checklist.html#l04"
	},
	{
		id: "d-k04-accuracy",
		tag: "KNOW",
		kind: "recall",
		q: "In the lecture-04 experiment, which was closer to the exact dot product: the serial C++ float loop or the CUDA tree reduction? Why?",
		a: "<p>The CUDA tree reduction (exact 549,755,289,600, same as double); the serial float loop was off by ~6.6·10⁷. Pairwise summation has error O(ε log n) vs O(ε n).</p>",
		link: "../reference/slide-checklist.html#l04"
	},

	/* ---------- EXAM — integrative ---------- */
	{
		id: "d-exam-silent-classes",
		tag: "EXAM",
		kind: "recall",
		q: "Name three distinct classes of \"no crash, wrong numbers\" bugs and the symptom that identifies each.",
		a: "<p><strong>Missing work</strong> (wrong mapping / launch): deterministic, a clean fraction of the data is untouched (e.g. one row). <strong>Lost updates / races</strong> (no atomic, no barrier): totals too low or random, vary between runs. <strong>Wrong formula</strong> (tap order, rounding, unsigned wrap): deterministic, every run identical, often only at borders or off by one.</p>",
		link: "0006-atomics-and-histograms.html"
	},
	{
		id: "d-exam-unsigned",
		tag: "EXAM",
		kind: "bug",
		q: "The output is correct except along the left column — or the program crashes there. Why?",
		code: "std::uint64_t x = /* output column */;\nstd::uint64_t sx = std::max<std::uint64_t>(0, x - 1);\nauto v = src[sx + y * w];",
		a: "<p><code>x - 1</code> is unsigned: at <code>x = 0</code> it wraps to 2⁶⁴−1, and <code>max(0, huge)</code> is still huge — the clamp does nothing, because every unsigned value is already ≥ 0. The read goes far out of bounds. Do index arithmetic in a signed type, clamp, then convert.</p>",
		link: "../lectures/03-memory-spaces.html#conv"
	},
	{
		id: "d-exam-amdahl",
		tag: "EXAM",
		kind: "predict",
		q: "Amdahl: 90 % of a program parallelises perfectly. Maximum speedup with infinitely many processors? With 10?",
		a: "<p>∞ processors: 1 / 0.1 = <strong>10×</strong>. 10 processors: 1 / (0.1 + 0.9/10) = 1 / 0.19 ≈ <strong>5.3×</strong>.</p>",
		link: "../lectures/01-introduction.html"
	},
	{
		id: "d-exam-launch-join",
		tag: "EXAM",
		kind: "recall",
		q: "There is no barrier across all blocks inside an ordinary kernel. How does a two-pass reduction get a global synchronisation point anyway?",
		a: "<p>The kernel boundary: launches in the same stream execute in order, so the second kernel starts only after every block of the first has finished and its writes are visible. The launch acts as a join.</p>",
		link: "../lectures/04-synchronization-across-blocks.html"
	},
	{
		id: "d-exam-async-error",
		tag: "EXAM",
		kind: "recall",
		q: "A kernel faults, but the error is reported at a later, unrelated <code>cudaMemcpy</code>. Why, and how do you pin it to the kernel?",
		a: "<p>Kernel launches are asynchronous; the fault is only noticed at the next synchronising call. Check <code>cudaGetLastError()</code> right after the launch (launch errors) and <code>cudaDeviceSynchronize()</code> (execution errors) while debugging.</p>",
		link: "../lectures/02-programming-model.html"
	}
];
