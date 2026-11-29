---
kind: cheat
course: PMPP
lecture: 01
topic: Why massively parallel
title: Why massively parallel
page_title: L01 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0012-l01-introduction-keywords.html
---

<h2>Numbers to memorise</h2>

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>CPU clocks grew exponentially until</td><td>~2003</td><td>22</td></tr>
<tr><td>dynamic power</td><td>P ~ C · V² · f</td><td>23</td></tr>
<tr><td>Amdahl speedup</td><td>S = 1 / ((1 − p) + p/N), limit 1/(1 − p)</td><td>24</td></tr>
<tr><td>B300 memory bus / bandwidth</td><td>2 × 4096-bit / 2 × 4.1 = 8.2 TB/s</td><td>31</td></tr>
<tr><td>Xeon 6990E+ memory bus / bandwidth</td><td>768-bit / 768 GB/s</td><td>31</td></tr>
<tr><td>CPU clock: base / boost</td><td>~2.5 GHz / up to 6 GHz</td><td>30</td></tr>
<tr><td>GPU clock: base / boost</td><td>~1.2 GHz / &lt; 4 GHz</td><td>32</td></tr>
<tr><td>Blackwell Ultra (full chip)</td><td>160 SMs × 128 CUDA cores</td><td>34</td></tr>
<tr><td>CPU core counts (Threadripper 9995WX / Xeon 6990E+)</td><td>96 / 288</td><td>34</td></tr>
<tr><td>GPU cores (MI455X / B300)</td><td>32,768 stream processors / 18,944 CUDA cores</td><td>34</td></tr>
<tr><td>Bonus</td><td>≤ ⅓ grade exercises + ≤ ⅔ grade project, only if the exam is passed</td><td>10</td></tr>
</table></div>

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>Moore's law</td><td>Transistor count doubles about every 2 years; still going.</td><td>22</td></tr>
<tr><td>end of clock scaling</td><td>Clocks stalled ~2003 because of power → parallelism.</td><td>22</td></tr>
<tr><td>dynamic power</td><td>Higher f needs higher V, V is squared → power grows faster than f.</td><td>23–24</td></tr>
<tr><td>Amdahl's law</td><td>Serial fraction caps speedup at 1/(1−p).</td><td>24</td></tr>
<tr><td>p grows with problem size</td><td>Bigger problems → larger p → better scaling.</td><td>25</td></tr>
<tr><td>Green500</td><td>HPC ranked by flop/s per W; top 10 all use GPUs.</td><td>25</td></tr>
<tr><td>HPC to embedded</td><td>GPUs everywhere: HPC, consoles, phones, Jetson.</td><td>26</td></tr>
<tr><td>latency-oriented design</td><td>Make one thread fast: big caches, complex control.</td><td>29</td></tr>
<tr><td>branch prediction · superscalar · out-of-order</td><td>CPU tricks for one thread; GPUs drop them.</td><td>29, 32</td></tr>
<tr><td>SIMD · SMT · multicore</td><td>CPUs: multicore + SIMD + SMT.</td><td>30</td></tr>
<tr><td>throughput-oriented design</td><td>Maximise total work: many units, wide buses, programmable on-chip memory.</td><td>31</td></tr>
<tr><td>memory bandwidth</td><td>GPU ~8.2 TB/s vs CPU 768 GB/s.</td><td>31</td></tr>
<tr><td>coprocessor</td><td>GPU needs a CPU for OS and I/O.</td><td>32</td></tr>
<tr><td>manycore processor</td><td>Many simpler, slower-clocked cores.</td><td>32</td></tr>
<tr><td>MPP ≠ GPU</td><td>Not all MPPs are GPUs: Xeon Phi, PEZY, Sunway, Cerebras.</td><td>33</td></tr>
<tr><td>SM vs CUDA core</td><td>CUDA core ≈ one ALU; SM ≈ CPU core.</td><td>34</td></tr>
<tr><td>specialisation, not convergence</td><td>Power limits keep CPUs and GPUs specialised.</td><td>35</td></tr>
<tr><td>RAII</td><td>Constructor acquires, destructor releases; no paired calls.</td><td>20</td></tr>
<tr><td>rule of zero / rule of five</td><td>All five special functions or none; one resource per class.</td><td>20</td></tr>
</table></div>
