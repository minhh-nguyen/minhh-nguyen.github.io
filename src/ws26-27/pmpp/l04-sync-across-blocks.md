---
kind: cheat
course: PMPP
lecture: 04
topic: Synchronisation across blocks
title: Synchronisation across blocks
page_title: L04 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0015-l04-sync-across-blocks-keywords.html
---

<h2>Numbers to memorise</h2>

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>Float addition</td><td>commutative, not associative</td><td>7</td></tr>
<tr><td>Error bound: pairwise vs serial summation</td><td>O(ε log n) vs O(ε n)</td><td>7</td></tr>
<tr><td>Scalar product launch</td><td>1024 threads × 2048 blocks, then &lt;&lt;&lt;1, 1024&gt;&gt;&gt;</td><td>10, 16</td></tr>
<tr><td>Neutral element of float +</td><td>-0.f</td><td>11</td></tr>
<tr><td>Cost: tree only vs serial + tree</td><td>O(n log p / p) vs O(n/p + log p)</td><td>14</td></tr>
<tr><td>Accuracy test: exact / CUDA float / C++ float / Thrust float</td><td>549,755,289,600 / 549,755,289,600 / 549,821,087,744 / 549,755,322,368</td><td>18</td></tr>
<tr><td>Atomic word sizes</td><td>32, 64, 128 bit (128 only CC ≥ 9.x)</td><td>28</td></tr>
</table></div>

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>__host__ __device__</td><td>Callable from host and device.</td><td>6</td></tr>
<tr><td>--extended-lambda · --expt-relaxed-constexpr</td><td>Lambdas on device; constexpr functions on device.</td><td>6</td></tr>
<tr><td>float addition is not associative</td><td>Commutative, not associative; pairwise is still fine and more accurate.</td><td>7</td></tr>
<tr><td>is it more accurate?</td><td>CUDA tree = exact; serial float off by ~6.6·10⁷.</td><td>18</td></tr>
<tr><td>kernel launch as a join</td><td>Next kernel in the stream waits for all blocks of the previous one.</td><td>9</td></tr>
<tr><td>grid-stride loop</td><td>Stride = all threads; sizes independent of n.</td><td>10, 12, 16</td></tr>
<tr><td>neutral element</td><td>Identity value; -0.f for float addition.</td><td>11</td></tr>
<tr><td>monoid vs semigroup</td><td>Monoid has a neutral element; semigroup does not.</td><td>11</td></tr>
<tr><td>kernel fusion</td><td>Merge kernels: less global traffic, fewer launches.</td><td>12–13</td></tr>
<tr><td>O(n/p + log p)</td><td>Serial sums, then one tree.</td><td>14</td></tr>
<tr><td>CUB</td><td>Warp/block/device primitives; templates.</td><td>15</td></tr>
<tr><td>Thrust · nvc++</td><td>STL-style GPU algorithms; easy, not always fastest.</td><td>17</td></tr>
<tr><td>stream</td><td>In-order queue; different streams can overlap.</td><td>19</td></tr>
<tr><td>copy overlap</td><td>Async copies in several streams overlap with kernels.</td><td>19–20</td></tr>
<tr><td>concurrent kernels</td><td>Kernels overlap only if resources remain.</td><td>21</td></tr>
<tr><td>event</td><td>Record in one stream, wait in another (or on the CPU).</td><td>22–24</td></tr>
<tr><td>default stream</td><td>Legacy syncs with all blocking streams; per-thread does not.</td><td>25</td></tr>
<tr><td>adapting algorithms</td><td>Reuse, fuse, avoid sync.</td><td>26</td></tr>
<tr><td>atomic operation</td><td>Uninterruptible read-modify-write.</td><td>28</td></tr>
<tr><td>atomic scope</td><td>Block, device (default) or system-wide.</td><td>28</td></tr>
<tr><td>atomicCAS · libcu++</td><td>CAS can build anything; use libcu++ instead.</td><td>28</td></tr>
<tr><td>atomics vs reductions</td><td>Less generic, non-deterministic, poor scaling.</td><td>29</td></tr>
<tr><td>cooperative groups</td><td>Explicit thread groups + sync; grid sync needs co-resident blocks.</td><td>30</td></tr>
<tr><td>CUDA graph</td><td>Define/capture → instantiate → launch many times.</td><td>31–32</td></tr>
</table></div>
