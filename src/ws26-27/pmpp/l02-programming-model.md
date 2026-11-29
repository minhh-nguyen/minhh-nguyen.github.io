---
kind: cheat
course: PMPP
lecture: 02
topic: The CUDA programming model
title: The CUDA programming model
page_title: L02 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0013-l02-programming-model-keywords.html
---

<h2>Numbers to memorise</h2>

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>Exam split</td><td>50 % simple knowledge · 50 % complex applied questions</td><td>8</td></tr>
<tr><td>Programmable shaders / high-level shading languages</td><td>2001 / 2003</td><td>9</td></tr>
<tr><td>CUDA public release / OpenCL 1.0</td><td>2007 / 2008 (implementations 2009)</td><td>9</td></tr>
<tr><td><code>dim3</code> default for unspecified components</td><td>1</td><td>16</td></tr>
<tr><td>Execution configuration</td><td>&lt;&lt;&lt;grid, block, dynamic shared bytes, stream&gt;&gt;&gt;</td><td>28</td></tr>
<tr><td>Global index</td><td>blockIdx.x · blockDim.x + threadIdx.x</td><td>20</td></tr>
</table></div>

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>GPGPU</td><td>Non-graphics computing on GPUs; CUDA 2007, OpenCL 2008.</td><td>9</td></tr>
<tr><td>CUDA</td><td>NVIDIA platform + C++ extensions; scales from small to huge GPUs.</td><td>12</td></tr>
<tr><td>three key abstractions</td><td>Thread-group hierarchy, shared memories, barriers.</td><td>12</td></tr>
<tr><td>kernel</td><td>__global__ function run by many GPU threads; host = CPU, device = GPU.</td><td>15</td></tr>
<tr><td>built-in variables</td><td>Thread index in block, block index in grid, and both sizes; device only.</td><td>16</td></tr>
<tr><td>uint3 / dim3</td><td>dim3 fills missing components with 1.</td><td>16</td></tr>
<tr><td>grid of blocks of threads</td><td>Up to 3-D grid of up to 3-D blocks; matches buffers, images, voxels.</td><td>17–19</td></tr>
<tr><td>streaming multiprocessor</td><td>GPU building block; its threads share L1, shared memory, cheap sync.</td><td>18</td></tr>
<tr><td>global index + bounds check</td><td>Linear index; guard because thread count is a multiple of the block size.</td><td>20</td></tr>
<tr><td>data vs task parallelism</td><td>Same op on many data vs different tasks at once.</td><td>20–21</td></tr>
<tr><td>managed memory</td><td>Host and device can access it; automatic but opaque.</td><td>22</td></tr>
<tr><td>cuda_ptr&lt;T[]&gt;</td><td>unique_ptr + cudaFree deleter; T[] for operator[]; trivially destructible T only.</td><td>24–26</td></tr>
<tr><td>asynchronous errors</td><td>Error codes can belong to earlier work; check the pointer.</td><td>27</td></tr>
<tr><td>execution configuration</td><td>Blocks, threads per block, dynamic shared bytes, stream.</td><td>28</td></tr>
<tr><td>asynchronous launch</td><td>Launch returns at once; device sync waits for everything, but is costly.</td><td>28</td></tr>
<tr><td>OpenCL terminology</td><td>NDRange, work group, work item, enqueue, local (=shared), private (=local).</td><td>29</td></tr>
<tr><td>why CUDA, not OpenCL</td><td>Single source + templates, AOT, better tools; OpenCL JIT and fading.</td><td>30</td></tr>
</table></div>
