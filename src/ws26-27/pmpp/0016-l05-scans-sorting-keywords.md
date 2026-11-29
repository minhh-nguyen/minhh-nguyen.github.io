---
kind: lesson
course: PMPP
lecture: 05
topic: scans, sorting, and synopsis
deck: L05
lesson: 0016
title: Lecture 05 — scans, sorting, and synopsis, in 21 keywords
page_title: 0016 — Lecture 05 in keywords
subtitle: Learn the keywords, then compare the two scans by work and steps, partition an array with one scan, and explain how a GPU merges sorted blocks.
minutes: 35
win: You can define all 21 keywords, compute work and step counts for both scans, run the slide's partition, and explain merge path and bank conflicts with the right vocabulary.
slides: ../../slides/05-Programming_Massively_Parallel_Processors-Scans_Sorting_and_Synopsis.pdf
prev: 0015-l04-sync-across-blocks-keywords.html
prev_title: 0015
links: <a href="../lectures/05-scans-sorting.html">lecture hub</a>
footer: <p>Something unclear? Ask in chat — say <em>I don't get X</em> and the agent explains it again step by step, starting from what X builds on (in Vietnamese first if you ask, then in English). Say <em>quiz me on lecture NN</em> for a Socratic drill. </p>
exam_note: &nbsp;
---

<p>Every keyword below follows the same pattern: <strong>term → one-line definition → why it matters → slide</strong>. Read a card, then try to say it back before moving on. Citations like <span class="cite">L03 p.18</span> are the page of the PDF in <code>slides/</code>.</p>

## 1 · Scans

```keywords
scan | scan / prefix sum | inclusive · exclusive | <ul class="kwb"><li>Every prefix of a sequence: inclusive <code>b&#91;j&#93; = a&#91;0&#93; ⊕ … ⊕ a&#91;j&#93;</code>, exclusive up to <code>a&#91;j−1&#93;</code> (starting with the neutral element).</li><li>Serial cost <code>O(n)</code>. <span class="cite">L05 p.7</span></li></ul> | The exclusive scan answers how many came before me? — the basis of partition, compaction and sorting.
hs | Hillis–Steele scan |  | <ul class="kwb"><li>At step d every element adds the element d positions left, d = 1, 2, 4, …;</li><li>from APL (Iverson 1962) and Hillis &amp;</li><li>Steele. <span class="cite">L05 p.8</span></li></ul> | <code>O(log n)</code> time only if <code>p ≥ n</code>; on GPUs <code>n ≫ p</code>, so its extra work costs real time.
workeff | work efficiency |  | <ul class="kwb"><li>An algorithm is work-efficient if it does asymptotically no more operations than the best serial one.</li><li>Hillis–Steele does <code>O(n log n)</code> instead of <code>O(n)</code>. <span class="cite">L05 pp.8, 10</span></li></ul> | With fewer processors than elements, total work, not step count, decides runtime.
dbuf | double buffering |  | <ul class="kwb"><li>Read from one array, write to another, swap each step — needed by Hillis–Steele when <code>p &lt;</code></li><li>n, because elements are read and written in the same step. <span class="cite">L05 p.8</span></li></ul> | Doubles the memory; the work-efficient scan avoids it by working in place.
blelloch | work-efficient scan | up-sweep · down-sweep | <ul class="kwb"><li>Up-sweep: a reduction towards the rightmost element, building a tree of partial sums.</li><li>Down-sweep: set the root to the neutral element and travel back down, updating partial sums.</li><li><code>O(n)</code> work, in place. <span class="cite">L05 pp.9–10</span></li></ul> | The scan used in practice (CUB, Thrust); about <code>2n</code> operations in <code>2 log n</code> steps.
largescan | scanning large arrays |  | Scan each block, store the block sums in an auxiliary array, scan that array, then add the scanned block sums to every value of the corresponding block. <span class="cite">L05 p.11</span> | Same multi-kernel structure as the two-pass reduction (launch = join).
```

```mcq
Q: Quiz 1. Why can Hillis–Steele not run in place when there are fewer processors than elements?
- Each step reads values it also overwrites
- It requires atomics on every element
- Its total work is only linear in n
A: 1
Why: Element i reads i − d in the same step that i − d is updated → double buffering <span class="cite">L05 p.8</span>.
```

## 2 · What scans are for

```keywords
partition | partitioning |  | Reorder so all elements with <code>P = 0</code> come before all with <code>P = 1</code>: <code>f = exscan(¬P)</code>, <code>m = f&#91;n−1&#93; + ¬P&#91;n−1&#93;</code>, <code>t&#91;i&#93; = i − f&#91;i&#93; + m</code>, new index <code>f&#91;i&#93;</code> or <code>t&#91;i&#93;</code>, scatter. <span class="cite">L05 pp.12–13</span> | One scan gives every element a unique slot — deterministic and stable, no atomics. Essential for many sorting algorithms.
compact | stream compaction |  | <ul class="kwb"><li>Keep only elements with <code>P = 1</code>: exclusive scan of <code>P</code> gives each kept element its output index;</li><li>count = last scan value + last flag. <span class="cite">L05 pp.12, 14</span></li></ul> | Discarding unwanted results.
sat | summed-area table | SAT | <ul class="kwb"><li>A 2-D inclusive scan of an image;</li><li>any box sum then needs four lookups. <span class="cite">L05 p.12</span></li></ul> | Box filters of arbitrary size in <code>O(1)</code> per pixel.
```

```mcq
Q: Quiz 2. <code>P = &#91;0, 1, 1, 0&#93;</code>. After partitioning, at which index does <code>d1</code> land?
- Index one, right after the first element
- Index two, the first slot of the true group
- Index three, the very last slot of the array
A: 2
Why: <code>¬P = &#91;1,0,0,1&#93;</code>, <code>f = &#91;0,1,1,1&#93;</code>, <code>m = 2</code>; <code>t&#91;1&#93; = 1 − 1 + 2 = 2</code> <span class="cite">L05 p.13</span>.
```

## 3 · Sorting

```keywords
sortfactors | choosing a sort |  | <ul class="kwb"><li>The best algorithm depends on stability requirements, whether non-comparison sorting is possible, number and size of data, cache size and locality, and presortedness.</li><li>Fast GPU sorts combine strategies per warp, block and grid. <span class="cite">L05 p.16</span></li></ul> | Exam answers that just say O(n log n) miss the point.
stable | stable sort |  | Equal keys keep their original relative order. <span class="cite">L05 p.16</span> | Required e.g. for radix sort's digit passes and sort-by-key; partition via scan is stable.
radix | radix sort | O(b·n) | <ul class="kwb"><li>Non-comparison sort over the bits/digits of the key;</li><li><code>O(n)</code> for a fixed key size but a large constant, and it cannot sort by an arbitrary comparator. <span class="cite">L05 p.17</span></li></ul> | Asymptotics are a poor predictor of real performance.
asym | complexity ≠ performance |  | <ul class="kwb"><li>Quicksort: <code>O(n log n)</code> average, <code>O(n²)</code> worst, great cache locality.</li><li>Bubble sort: <code>O(n²)</code>, but <code>O(n)</code> with a tiny constant on presorted data. <span class="cite">L05 p.17</span></li></ul> | Constant factors, locality and input shape matter as much as the big-O.
network | sorting network |  | <ul class="kwb"><li>Sorts a fixed number of values with a fixed, data-independent sequence of compare-and-swap operations;</li><li>each stage is fully parallel.</li><li><code>O(n log² n)</code> comparisons — not work-efficient, but great within blocks. <span class="cite">L05 p.18</span></li></ul> | No data-dependent branches → little divergence.
bitonic | bitonic mergesort · odd-even mergesort |  | <ul class="kwb"><li>The two popular sorting networks (bitonic shown on the slide;</li><li>Batcher's odd-even mergesort). <span class="cite">L05 p.18</span></li></ul> | Names to know for the knowledge half of the exam.
```

```mcq
Q: Quiz 3. Why are sorting networks well suited to sorting inside a block?
- They are work-efficient for every input size
- Their comparisons are fixed and data-independent
- They never need any shared memory at all
A: 2
Why: Same operations for any input → easy to parallelise, no divergence <span class="cite">L05 p.18</span>.
```

## 4 · Merging and shared memory

```keywords
mergelarge | sorting large arrays by merging |  | Sort blocks of size <code>m₀</code>, then merge pairs repeatedly (<code>m₀ → 2m₀ → 4m₀ …</code>) until one block remains. <span class="cite">L05 p.19</span> | Turns the problem into: how do many threads merge two sorted arrays?
mergematrix | merge matrix |  | <ul class="kwb"><li>The matrix <code>M&#91;i&#93;&#91;j&#93; = (a&#91;i&#93; ≥ b&#91;j&#93;)</code>;</li><li>its 0/1 boundary is a staircase. <span class="cite">L05 p.20</span></li></ul> | Merging becomes geometry: find where a path crosses a diagonal.
mergepath | merge path |  | <ul class="kwb"><li>The path along that boundary (vertical step = take from a, horizontal = from b).</li><li>Binary search along cross-diagonals splits the output into equal segments;</li><li>each thread merges its segment without conflicts.</li><li>Partitioning <code>O(p log n)</code> work, merging <code>O(n)</code>, time <code>O(log n + n/p)</code>. <span class="cite">L05 p.20</span></li></ul> | Load-balanced parallel merging — each thread finds its start independently.
gpumerge | GPU merge path | moving window | Load k values from each input into shared memory (coalesced), find the merge path for k outputs inside shared memory, write one output per thread (coalesced), refill, repeat. <span class="cite">L05 p.21</span> | Serial per-thread merging of big chunks would not coalesce; the window fixes that.
bank | bank conflict |  | <ul class="kwb"><li>Shared memory has 32 banks of successive 32-bit words;</li><li>threads of a warp hitting the same bank at different addresses are serialised — an n-way conflict is an n× slowdown.</li><li>Odd strides avoid conflicts, even strides cause them. <span class="cite">L05 p.23</span></li></ul> | Strided shared-memory algorithms (scan trees, transposes) need care.
broadcast | broadcast · padding |  | <ul class="kwb"><li>Several threads reading the <em>same</em> word: no conflict (broadcast).</li><li>Padding an array (e.g. row width 33 instead of 32) turns an even stride into an odd one. <span class="cite">L05 p.23</span></li></ul> | The standard fix for conflicts in tiles and scan trees.
```

```mcq
Q: Quiz 4. A warp reads <code>s&#91;lane &#42; 2&#93;</code> from shared memory (4-byte words). What happens?
- No conflict, because two is a small stride
- A two-way bank conflict and serialisation
- A thirty-two-way conflict on bank zero
A: 2
Why: Even stride 2 → lanes <code>i</code> and <code>i+16</code> share a bank → 2-way <span class="cite">L05 p.23</span>.
```

## 5 · Keyword recall drill

<p>Cover the page. For each keyword, say a one-sentence definition <em>and</em> why it matters, then open it to check. If you miss one, click it in the strip at the top and re-read only that card. Then do the shuffled <a href="0009-interleaved-review.html">review deck</a>, which mixes keywords from all lectures.</p>

```recall
scan / prefix sum | All prefix sums; exclusive = sum of elements before me.
Hillis–Steele scan | Add element d to the left, doubling d; log n steps.
work efficiency | No more total operations than serial O(n); Hillis–Steele fails this.
double buffering | Separate source/destination arrays because a step reads what it overwrites.
work-efficient scan | Reduce up to the root, then sweep down; O(n), in place.
scanning large arrays | Block scans + scan of block sums + add back.
partitioning | exscan of ¬P gives false slots; i − f + m gives true slots; scatter.
stream compaction | exscan of P → output index of each kept element.
summed-area table | 2-D scan → any rectangle sum from 4 lookups.
choosing a sort | Stability, keys, size, cache, presortedness; combine levels.
stable sort | Equal keys keep input order.
radix sort | Digit-wise, O(bn), big constant, no custom comparator.
complexity ≠ performance | Big-O misleads: constants, locality, presortedness.
sorting network | Fixed comparator sequence; parallel stages; n log² n; good inside blocks.
bitonic mergesort · odd-even mergesort | The two classic sorting networks (Batcher).
sorting large arrays by merging | Sort blocks, merge pairwise until one.
merge matrix | a&#91;i&#93; ≥ b&#91;j&#93; matrix; staircase boundary.
merge path | Diagonal binary search → equal output segments per thread.
GPU merge path | Shared-memory window: coalesced loads, path search, coalesced writes.
bank conflict | Same bank, different words → serialised; n-way = n× slower.
broadcast · padding | Same word = free broadcast; pad to make strides odd.
```

<h2 id="practice">6 · Practice questions</h2>

<p>Four formats, twenty questions each — ten <span class="badge ok">easy</span> then ten <span class="badge warn">hard</span> — covering every keyword above. Formats A–C check themselves; D has no answers on purpose: write them out and bring them to the chat for grading. The exam is written: half knowledge questions, half applied questions <span class="cite">L02 p.8</span>.</p>

<div class="toc"><span class="label">Formats</span><ol><li><a href="#pq-mc">Multiple choice</a></li><li><a href="#pq-tf">True / false</a></li><li><a href="#pq-ex">Exercises — compute, trace, find the bug</a></li><li><a href="#pq-open">Open-ended (no answers given)</a></li></ol></div>

<h3 id="pq-mc">A · Multiple choice</h3>

```mcq
Q: [easy] A1. Exclusive scan (addition) of <code>&#91;1, 2, 3&#93;</code>?
- <code>&#91;1, 3, 6&#93;</code>
- <code>&#91;0, 1, 3&#93;</code>
- <code>&#91;0, 1, 2&#93;</code>
- <code>&#91;1, 2, 3&#93;</code>
A: 2
Why: Each entry is the sum of the elements before it. <span class="cite">L05 p.7</span>

Q: [easy] A2. Total work of the Hillis–Steele scan?
- <code>O(n log n)</code>
- <code>O(n)</code>
- <code>O(log n)</code>
- <code>O(n²)</code>
A: 1
Why: Not work-efficient; the serial scan is <code>O(n)</code>. <span class="cite">L05 p.8</span>

Q: [easy] A3. Which application of scan gives <code>O(1)</code> box filters of any size?
- Stream compaction
- Partitioning
- Merge path
- Summed-area tables
A: 4
Why: A 2-D scan of the image; four lookups per box. <span class="cite">L05 p.12</span>

Q: [easy] A4. What characterises a sorting network?
- It compares only neighbouring keys
- Its comparisons are fixed in advance
- It uses no comparisons at all
- It is always work-efficient
A: 2
Why: A data-independent sequence of compare-and-swap operations. <span class="cite">L05 p.18</span>

Q: [easy] A5. How many banks does shared memory have?
- Sixteen banks
- Sixty-four banks
- Thirty-two banks
- One hundred twenty-eight
A: 3
Why: 32 banks of successive 32-bit words. <span class="cite">L05 p.23</span>

Q: [easy] A6. What is the first element of an exclusive scan with addition?
- <code>a&#91;0&#93;</code>
- <code>0</code> (the neutral element)
- <code>a&#91;n − 1&#93;</code>
- The sum of all elements
A: 2
Why: Exclusive means: up to <code>a&#91;j−1&#93;</code>, so the first output is empty. <span class="cite">L05 p.7</span>

Q: [easy] A7. Which scan adds, at step <code>d</code>, the element <code>d</code> positions to the left?
- Hillis–Steele
- Blelloch
- Merge path
- Bitonic
A: 1
Why: <code>d = 1, 2, 4, …</code> <span class="cite">L05 p.8</span>

Q: [easy] A8. What does stream compaction preserve?
- Nothing about the order
- Only the number of elements
- The relative order of the kept elements
- The sorted order
A: 3
Why: The exclusive scan gives increasing output indices. <span class="cite">L05 p.14</span>

Q: [easy] A9. Why does Hillis–Steele need double buffering when <code>p &lt; n</code>?
- It saves shared memory
- Elements are read and written in the same step
- The scan is not associative
- It avoids bank conflicts
A: 2
Why: Read from one array, write to the other, then swap. <span class="cite">L05 p.8</span>

Q: [easy] A10. What is a stable sort?
- It never changes the array
- It sorts in <code>O(n)</code>
- It is data-independent
- Equal keys keep their original relative order
A: 4
Why: Important when sorting by one key after another. <span class="cite">L05 p.16</span>

Q: [hard] A11. Additions of the work-efficient scan for <code>n = 16</code> (up-sweep + down-sweep)?
- Thirty additions
- Forty-nine additions
- Sixty-four additions
- Fifteen additions
A: 1
Why: <code>2(n − 1) = 30</code>; Hillis–Steele needs <code>16·4 − 15 = 49</code>. <span class="cite">L05 pp.8–10</span>

Q: [hard] A12. Partition with <code>P = &#91;1, 0, 0, 1&#93;</code> (false first). Resulting order?
- <code>d0 d3 d1 d2</code>
- <code>d1 d2 d3 d0</code>
- <code>d2 d1 d0 d3</code>
- <code>d1 d2 d0 d3</code>
A: 4
Why: <code>f = &#91;0,0,1,2&#93;</code>, <code>m = 2</code>; d1→0, d2→1, d0→t=2, d3→t=3 — stable. <span class="cite">L05 p.13</span>

Q: [hard] A13. Work of the partitioning step of merge path with p threads?
- <code>O(p log n)</code>
- <code>O(n log p)</code>
- <code>O(n / p)</code>
- <code>O(p²)</code>
A: 1
Why: p binary searches of <code>O(log n)</code>; merging itself is <code>O(n)</code>. <span class="cite">L05 p.20</span>

Q: [hard] A14. Bubble sort on already sorted input runs in:
- <code>O(n log n)</code>
- <code>O(n²)</code>
- <code>O(n)</code>
- <code>O(log n)</code>
A: 3
Why: With a tiny constant — asymptotics alone mislead. <span class="cite">L05 p.17</span>

Q: [hard] A15. A warp reads <code>s&#91;4 · lane&#93;</code> (4-byte words). Bank-conflict degree?
- No conflict at all
- Two-way conflict
- Four-way conflict
- Thirty-two-way
A: 3
Why: Banks <code>4·lane mod 32</code> → 8 distinct banks, 4 lanes each → 4-way, 4× slower. <span class="cite">L05 p.23</span>

Q: [hard] A16. Hillis–Steele on <code>n = 1024</code>: how many additions in total?
- <code>9217</code>
- <code>10,240</code>
- <code>1023</code>
- <code>2046</code>
A: 1
Why: <code>n·log₂n − n + 1 = 10,240 − 1023</code>; the work-efficient scan needs <code>2(n−1) = 2046</code>. <span class="cite">L05 pp.8–10</span>

Q: [hard] A17. In merge path, what does the binary search of thread <code>k</code> find?
- The median of both inputs
- Where the merge path crosses its cross-diagonal: the start of its output segment
- The largest element of <code>a</code>
- A free bank in shared memory
A: 2
Why: Each thread then merges its segment without conflicts. <span class="cite">L05 p.20</span>

Q: [hard] A18. A warp reads <code>s&#91;32 · lane&#93;</code> (4-byte words). Bank-conflict degree?
- No conflict
- Two-way conflict
- Sixteen-way conflict
- Thirty-two-way conflict
A: 4
Why: <code>32·lane mod 32 = 0</code>: all lanes hit bank 0, a 32× slowdown. <span class="cite">L05 p.23</span>

Q: [hard] A19. Why does padding a shared 32×32 tile to 32×33 help for column access?
- It makes the tile larger than the cache
- It enables broadcast
- The stride 33 is odd and therefore coprime with 32 banks
- It removes the need for a barrier
A: 3
Why: An odd stride spreads the 32 lanes over 32 different banks. <span class="cite">L05 p.23</span>

Q: [hard] A20. Which sort cannot be used if you only have an arbitrary comparison operator?
- Radix sort
- Bitonic mergesort
- Merge sort
- Quicksort
A: 1
Why: Radix sort works on the digits of the key, not on comparisons. <span class="cite">L05 p.17</span>
```

<h3 id="pq-tf">B · True or false — decide, then justify in one sentence</h3>

```tf
T | [easy] B1. The first element of an exclusive scan is the neutral element. | On the slide: <code>b&#91;0&#93; = -0.f</code>. <span class="cite">L05 p.7</span>
F | [easy] B2. Radix sort can sort with an arbitrary comparison operator. | It needs keys split into digits. <span class="cite">L05 p.17</span>
T | [easy] B3. Stream compaction keeps the kept elements in their original order. | The exclusive scan assigns increasing indices. <span class="cite">L05 p.14</span>
F | [easy] B4. Many threads of a warp reading the same 32-bit word cause a bank conflict. | Broadcast — no conflict. <span class="cite">L05 p.23</span>
F | [easy] B5. The Hillis–Steele scan is work-efficient. | <code>O(n log n)</code> vs <code>O(n)</code>. <span class="cite">L05 p.8</span>
T | [easy] B6. A serial scan costs <code>O(n)</code>. | One pass over the data. <span class="cite">L05 p.7</span>
T | [easy] B7. A summed-area table is a 2-D inclusive scan of the image. | Any box sum then needs four lookups. <span class="cite">L05 p.12</span>
F | [easy] B8. Radix sort is a comparison sort. | It is a non-comparison sort over digits. <span class="cite">L05 p.17</span>
F | [easy] B9. The comparisons of a sorting network depend on the data. | A fixed, data-independent sequence. <span class="cite">L05 p.18</span>
T | [easy] B10. Bank conflicts concern shared memory. | 32 banks of 32-bit words. <span class="cite">L05 p.23</span>
T | [hard] B11. The work-efficient scan can be done in place in shared memory. | Values are not read and written in the same pass. <span class="cite">L05 p.10</span>
F | [hard] B12. Bitonic sort performs <code>O(n log n)</code> comparisons. | <code>O(n log² n)</code> — not work-efficient. <span class="cite">L05 p.18</span>
F | [hard] B13. Quicksort has <code>O(n log n)</code> worst-case complexity. | Average <code>O(n log n)</code>, worst <code>O(n²)</code>. <span class="cite">L05 p.17</span>
T | [hard] B14. With 4-byte words, accessing shared memory with an odd stride avoids bank conflicts. | Odd strides are coprime with 32. <span class="cite">L05 p.23</span>
F | [hard] B15. In merge path, threads must communicate to find where their output segments start. | Each thread does its own binary search on its diagonal. <span class="cite">L05 p.20</span>
T | [hard] B16. The down-sweep of the work-efficient scan starts by setting the root to the neutral element. | Then it travels back down, updating partial sums. <span class="cite">L05 p.9</span>
T | [hard] B17. Merge path partitioning costs <code>O(p log n)</code> work. | <code>p</code> binary searches of <code>O(log n)</code>. <span class="cite">L05 p.20</span>
F | [hard] B18. With 32-bit words, an even stride avoids bank conflicts. | Even strides cause conflicts, odd strides avoid them. <span class="cite">L05 p.23</span>
T | [hard] B19. A large-array scan must scan the block sums before the fix-up step. | The scanned sums are added to the blocks. <span class="cite">L05 p.11</span>
F | [hard] B20. Asymptotic complexity alone decides which sort is fastest in practice. | Constants and cache locality matter: bubble sort is <code>O(n)</code> on presorted data. <span class="cite">L05 p.17</span>
```

<h3 id="pq-ex">C · Exercises — work on paper first</h3>

```calc
Q: [easy] C1. Inclusive scan of <code>&#91;3, 1, 4, 1, 5&#93;</code>: last element?
S: <code>&#91;3, 4, 8, 9, 14&#93;</code> → <strong>14</strong>. <span class="cite">L05 p.7</span>
N: 14 | 0

Q: [easy] C2. Exclusive scan of <code>&#91;3, 1, 4, 1, 5&#93;</code>: element at index 3?
S: <code>&#91;0, 3, 4, 8, 9&#93;</code> → <strong>8</strong>. <span class="cite">L05 p.7</span>
N: 8 | 0

Q: [easy] C3. Stream compaction with <code>P = &#91;1, 0, 1, 1, 0, 1&#93;</code>: how many elements are kept?
S: Exclusive scan <code>&#91;0,1,1,2,3,3&#93;</code>; count = last scan value + last flag = <code>3 + 1 = 4</code>. <span class="cite">L05 p.14</span>
N: 4 | 0

Q: [easy] C4. Which bank holds 32-bit word 70 of shared memory?
S: <code>70 mod 32 = 6</code>. <span class="cite">L05 p.23</span>
N: 6 | 0

Q: [easy] C5. Hillis–Steele on <code>n = 64</code>: how many steps?
S: <code>log₂ 64 = 6</code> (d = 1, 2, 4, 8, 16, 32). <span class="cite">L05 p.8</span>
N: 6 | 0

Q: [easy] C6. Exclusive scan of <code>&#91;2, 5, 1, 3&#93;</code>: the last element?
S: <code>&#91;0, 2, 7, 8&#93;</code> → <strong>8</strong>. <span class="cite">L05 p.7</span>
N: 8 | 0

Q: [easy] C7. Inclusive scan of <code>&#91;2, 5, 1, 3&#93;</code>: the last element?
S: <code>&#91;2, 7, 8, 11&#93;</code> → <strong>11</strong>. <span class="cite">L05 p.7</span>
N: 11 | 0

Q: [easy] C8. Compaction with <code>P = &#91;0, 1, 1, 0, 1&#93;</code>: output index of the last kept element?
S: Exclusive scan of <code>P</code> = <code>&#91;0, 0, 1, 2, 2&#93;</code>; the last element (index 4) gets <strong>2</strong>. <span class="cite">L05 p.14</span>
N: 2 | 0

Q: [easy] C9. Which bank holds 32-bit word 100 of shared memory?
S: <code>100 mod 32 = 4</code>. <span class="cite">L05 p.23</span>
N: 4 | 0

Q: [easy] C10. Work-efficient scan on <code>n = 32</code>: how many up-sweep steps?
S: <code>log₂ 32 = 5</code>. <span class="cite">L05 p.9</span>
N: 5 | 0

Q: [hard] C11. Hillis–Steele on <code>n = 64</code>: total additions (step d does n − d)?
S: <code>6·64 − 63 = 321</code>, vs <code>2·63 = 126</code> for the work-efficient scan. <span class="cite">L05 pp.8–10</span>
N: 321 | 0

Q: [hard] C12. Partition <code>P = &#91;1, 0, 1, 1, 0, 0&#93;</code>. New index of <code>d3</code>?
S: <code>¬P = &#91;0,1,0,0,1,1&#93;</code>, <code>f = &#91;0,0,1,1,1,2&#93;</code>, <code>m = 2 + 1 = 3</code>; d3 is true: <code>t = 3 − 1 + 3 = 5</code>. Order: <code>d1 d4 d5 d0 d2 d3</code>. <span class="cite">L05 p.13</span>
N: 5 | 0

Q: [hard] C13. Bitonic sort of <code>n = 16</code>: <code>log₂n(log₂n+1)/2</code> stages of <code>n/2</code> comparators. Total comparators?
S: <code>4·5/2 = 10</code> stages × 8 = <strong>80</strong>. <span class="cite">L05 p.18</span>
N: 80 | 0

Q: [hard] C14. Large-array inclusive scan: blocks <code>&#91;1,2,3&#93; &#91;4,5,6&#93; &#91;7,8,9&#93;</code>. What value is added to every element of block 2 in the fix-up step?
S: Block sums <code>&#91;6, 15, 24&#93;</code>, exclusive scan <code>&#91;0, 6, 21&#93;</code> → <strong>21</strong>; block 2 becomes <code>&#91;28, 36, 45&#93;</code>. <span class="cite">L05 p.11</span>
N: 21 | 0

Q: [hard] C15. Trace the work-efficient scan on <code>&#91;2, 1, 3, 4&#93;</code>: write the array after every up-sweep and down-sweep step.
S: <p>Up d=1: <code>&#91;2, 3, 3, 7&#93;</code> · up d=2: <code>&#91;2, 3, 3, 10&#93;</code> · set last to 0: <code>&#91;2, 3, 3, 0&#93;</code> · down d=2 (pair 1,3): <code>&#91;2, 0, 3, 3&#93;</code> · down d=1 (pairs 0,1 and 2,3): <code>&#91;0, 2, 3, 6&#93;</code> = exclusive scan ✓.</p> <span class="cite">L05 pp.9–10</span>

Q: [hard] C16. Hillis–Steele on <code>n = 1024</code>: total additions?
S: <code>10·1024 − 1023 = 9217</code>, against <code>2·1023 = 2046</code> for the work-efficient scan. <span class="cite">L05 pp.8–10</span>
N: 9217 | 0

Q: [hard] C17. Partition <code>P = &#91;0, 1, 0, 1, 1&#93;</code>. New index of <code>d1</code>?
S: <code>¬P = &#91;1,0,1,0,0&#93;</code>, <code>f = &#91;0,1,1,2,2&#93;</code>, <code>m = 2 + 0 = 2</code>; d1 is true: <code>t = 1 − 1 + 2 = 2</code>. Order: <code>d0 d2 d1 d3 d4</code>. <span class="cite">L05 p.13</span>
N: 2 | 0

Q: [hard] C18. Bitonic sort of <code>n = 8</code>: total comparators (<code>log₂n(log₂n+1)/2</code> stages of <code>n/2</code>)?
S: <code>3·4/2 = 6</code> stages × 4 = <strong>24</strong>. <span class="cite">L05 p.18</span>
N: 24 | 0

Q: [hard] C19. A large scan over <code>n = 2²⁰</code> elements uses blocks of 1024. How many block sums does the auxiliary array hold?
S: <code>2²⁰ / 2¹⁰ = 1024</code>, which a single block of 1024 threads can scan in one more launch. <span class="cite">L05 p.11</span>
N: 1024 | 0

Q: [hard] C20. Trace the work-efficient scan on <code>&#91;1, 2, 3, 4, 5, 6, 7, 8&#93;</code>: array after every step.
S: <p>Up d=1: <code>&#91;1,3,3,7,5,11,7,15&#93;</code> · up d=2: <code>&#91;1,3,3,10,5,11,7,26&#93;</code> · up d=4: <code>&#91;1,3,3,10,5,11,7,36&#93;</code> · root := 0: <code>&#91;1,3,3,10,5,11,7,0&#93;</code> · down d=4: <code>&#91;1,3,3,0,5,11,7,10&#93;</code> · down d=2: <code>&#91;1,0,3,3,5,10,7,21&#93;</code> · down d=1: <code>&#91;0,1,3,6,10,15,21,28&#93;</code> = exclusive scan ✓.</p> <span class="cite">L05 pp.9–10</span>
```

<h3 id="pq-open">D · Open-ended — no answers given</h3>

<p>Answer in full sentences using the keywords. Then paste your answers into the chat: the agent grades them like an examiner and asks follow-up questions.</p>

```exam
[easy] Define inclusive and exclusive scan and give an example of each on five values <span class="cite">L05 p.7</span>.
[easy] What is stream compaction, how is it computed with a scan, and where would you use it <span class="cite">L05 pp.12, 14</span>?
[easy] What is a stable sort, and why does it matter for sorting by key <span class="cite">L05 p.16</span>?
[easy] When do shared-memory bank conflicts occur, when does a broadcast avoid them, and how does padding help <span class="cite">L05 p.23</span>?
[easy] Why are sorting networks a good fit for sorting inside a block even though they are not work-efficient <span class="cite">L05 p.18</span>?
[easy] Compare the serial and the parallel scan. Name three applications of scan <span class="cite">L05 pp.7, 12–14</span>.
[easy] Explain the Hillis–Steele scan step by step on eight values, including why it needs double buffering when <code>p &lt; n</code> <span class="cite">L05 p.8</span>.
[easy] What is a summed-area table, and how does it give box filters of any size in <code>O(1)</code> <span class="cite">L05 p.12</span>?
[easy] What is a sorting network? Give two properties and two examples <span class="cite">L05 p.18</span>.
[easy] What is the idea of radix sort, and what are its limits <span class="cite">L05 p.17</span>?
[hard] For <code>n = 1024</code>, compute additions and steps of Hillis–Steele and of the work-efficient scan. Which is better on a GPU, and why <span class="cite">L05 pp.8–10</span>?
[hard] Partition <code>P = &#91;1, 0, 1, 1, 0, 0&#93;</code> with the scan-based method: give <code>f</code>, <code>m</code>, <code>t</code> and the final order, and explain why the result is stable <span class="cite">L05 p.13</span>.
[hard] How do you scan an array much larger than one block? Why does this need several kernel launches <span class="cite">L05 p.11; L04 p.9</span>?
[hard] Radix sort is <code>O(n)</code> and quicksort <code>O(n log n)</code>. Why is radix sort not always faster, and which factors decide the choice of sorting algorithm <span class="cite">L05 pp.16–17</span>?
[hard] Explain the merge matrix and merge path, how p threads find their output segment independently, and why the GPU version uses a shared-memory window <span class="cite">L05 pp.20–21</span>.
[hard] Derive the work and the number of steps of the up-sweep/down-sweep scan, and explain why the total is <code>2(n − 1)</code> additions <span class="cite">L05 pp.9–10</span>.
[hard] Explain the GPU merge path: shared-memory window, search inside the window, coalesced loads and stores, refill <span class="cite">L05 p.21</span>.
[hard] Describe the three kernels of a large-array scan and explain why each kernel boundary is needed <span class="cite">L05 p.11; L04 p.9</span>.
[hard] You must compact an array and then sort the survivors by an integer key. Choose algorithms and justify them with the factors from the lecture <span class="cite">L05 pp.14–17</span>.
[hard] A 32 × 32 float tile in shared memory is read by column. Analyse the bank conflicts, and fix them with padding <span class="cite">L05 p.23</span>.
```

## Read next

<p>Primary source: <a href="https://developer.nvidia.com/gpugems/gpugems3/part-vi-gpu-computing/chapter-39-parallel-prefix-sum-scan-cuda">GPU Gems 3, ch. 39</a> (scan) and <em>PMPP</em> chapters 11–13, as listed on <span class="cite">L05 pp.15, 22</span>. Practice: lessons <a href="0007-scan-and-compaction.html">0007</a> and <a href="0011-work-efficient-scan-partition-sort.html">0011</a>. Checklist: <a href="../reference/slide-checklist.html#l05">lecture 05</a>.</p>
