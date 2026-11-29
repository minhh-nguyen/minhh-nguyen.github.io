---
kind: cheat
course: PMPP
lecture: 03
topic: Memory spaces and synchronisation
title: Memory spaces and synchronisation
page_title: L03 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0014-l03-memory-sync-keywords.html
---

<h2>Numbers to memorise</h2>

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>GPU memory (B300) / CPU memory (Xeon 6990E+)</td><td>8.2 TB/s / 768 GB/s</td><td>16</td></tr>
<tr><td>PCIe 5.0 ×16</td><td>63 GB/s — &gt;100× slower than GPU memory</td><td>16</td></tr>
<tr><td>Warp size (NVIDIA) / wavefront (AMD GCN, RDNA)</td><td>32 / 64 threads</td><td>28–29</td></tr>
<tr><td>Global-memory transactions</td><td>32, 64 or 128 bytes; low 5/6/7 address bits zero</td><td>31</td></tr>
<tr><td>Word sizes a thread can access</td><td>1, 2, 4, 8 or 16 bytes</td><td>31</td></tr>
<tr><td>Reduction steps in a block of p threads</td><td>log₂ p</td><td>20</td></tr>
<tr><td>Synchronised tree reduction cost</td><td>O(n log p / p)</td><td>22</td></tr>
</table></div>

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>cudaMalloc</td><td>Device-only memory; host dereference is UB.</td><td>12–13</td></tr>
<tr><td>cudaMemcpy</td><td>Direction enum; synchronous, so no device sync needed.</td><td>14</td></tr>
<tr><td>cudaMemcpy2D/3D · cudaMemcpyAsync</td><td>Strided copies; async copies in a stream.</td><td>15</td></tr>
<tr><td>PCIe bottleneck</td><td>63 GB/s vs 8.2 TB/s → minimise transfers.</td><td>16</td></tr>
<tr><td>shared memory</td><td>Fast on-chip memory per block; static or extern dynamic.</td><td>18</td></tr>
<tr><td>__syncthreads()</td><td>Block-wide barrier.</td><td>18</td></tr>
<tr><td>barrier</td><td>Wait for all + writes become visible.</td><td>25</td></tr>
<tr><td>data race</td><td>Unordered conflicting accesses → timing-dependent result.</td><td>18</td></tr>
<tr><td>deadlock at a barrier</td><td>Some threads skip the barrier → the rest wait forever.</td><td>20, 25</td></tr>
<tr><td>__syncthreads_count/and/or · __syncwarp(mask)</td><td>Barrier + vote; warp-level barrier with lane mask.</td><td>26</td></tr>
<tr><td>parallel reduction</td><td>Tree: top half onto bottom half, log p steps.</td><td>17, 20</td></tr>
<tr><td>associativity</td><td>Regrouping allowed → chain becomes tree.</td><td>21–22</td></tr>
<tr><td>commutativity</td><td>Reordering allowed → neighbouring threads stay active.</td><td>21, 23</td></tr>
<tr><td>O(n log p / p)</td><td>Synchronised tree cost.</td><td>22</td></tr>
<tr><td>warp</td><td>32 threads by linear ID, scheduled together.</td><td>28</td></tr>
<tr><td>lane</td><td>Thread's index in its warp.</td><td>29</td></tr>
<tr><td>SIMT vs SIMD</td><td>SIMD: width visible; SIMT: per-thread code merged by hardware.</td><td>28</td></tr>
<tr><td>independent thread scheduling</td><td>Per-thread program counter; no guaranteed lockstep.</td><td>28, 30</td></tr>
<tr><td>divergence</td><td>Different paths in one warp → idle lanes.</td><td>30</td></tr>
<tr><td>wavefront / sub-group</td><td>AMD 64-thread warp; OpenCL sub-group.</td><td>29</td></tr>
<tr><td>coalescing</td><td>Aligned consecutive words in a warp → one transaction.</td><td>31</td></tr>
<tr><td>global · shared · local memory</td><td>Global = device RAM, all; shared = on-chip, block; local = device RAM, one thread.</td><td>32</td></tr>
<tr><td>constant · texture · surface · one address space</td><td>Other spaces exist; host + device share one 64-bit address space.</td><td>32</td></tr>
</table></div>
