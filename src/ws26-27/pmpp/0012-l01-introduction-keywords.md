---
kind: lesson
course: PMPP
lecture: 01
topic: Why massively parallel
deck: L01
lesson: 0012
title: Why massively parallel, in 19 keywords
page_title: 0012 · Why massively parallel in keywords
subtitle: Clocks stopped getting faster around 2003. Since then, speed comes from doing many things at once.
win: You can explain the 19 keywords, compute an Amdahl bound, explain the power wall with <code>P ~ C·V²·f</code>, and answer the lecture's two show-of-hands questions: are CUDA cores comparable to CPU cores, and are CPUs and GPUs converging? About 35 minutes.
cheat: l01-introduction.html
slides: ../../slides/01-Programming_Massively_Parallel_Processors-Introduction.pdf
footer: <p>Something unclear? Ask me in chat. Say I don't get X and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0013-l02-programming-model-keywords.html">0013 · The CUDA programming model</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
bank: 20
---

## 1 · Why chips went parallel

```keywords
moore | Moore's law |  | <ul class="kwb"><li>The number of transistors on a chip doubles roughly every two years.</li><li>The slide calls it technically an observation (and goal), not a law. <span class="cite">L01 p.22</span></li></ul> | It still holds. What stopped was the clock speed, not the growth in transistors. The extra transistors now go into more cores and wider units.
clock | end of clock scaling | ~2003 | <ul class="kwb"><li>Until about 2003, clock rates grew exponentially.</li><li>Then power limits stopped the trend. <span class="cite">L01 p.22</span></li></ul> | Waiting for a faster CPU no longer makes old code faster. The only way left to compensate is parallelism.
power | dynamic power | P ~ C · V² · f | <ul class="kwb"><li><code>C</code> is gate capacitance, <code>V</code> voltage, <code>f</code> frequency.</li><li>To switch faster, the voltage must go up so the gate reaches its threshold sooner — and <code>V</code> is squared. <span class="cite">L01 p.23</span></li></ul> | Power rises super-linearly with frequency. With more cores at the same clock, power rises only linearly — as does performance, if the code is perfectly parallel. <span class="cite">p.24</span>
amdahl | Amdahl's law | S = 1 / ((1−p) + p/N) | <ul class="kwb"><li><code>S</code> is the speedup on <code>N</code> processors when a fraction <code>p</code> of the work is parallel.</li><li>The serial part <code>1 − p</code> never shrinks. <span class="cite">L01 p.24</span></li></ul> | Even with infinitely many cores, <code>S ≤ 1/(1 − p)</code>. The slide's conclusion: massively parallel processors require massively parallel algorithms.
pgrows | p grows with problem size |  | In many real-world problems the parallel fraction <code>p</code> gets larger as the problem gets larger. <span class="cite">L01 p.25</span> | That is why big simulations and big images scale well, even though Amdahl looks pessimistic for small inputs.
green | Green500 | flop/s per watt | <ul class="kwb"><li>A ranking of the 500 fastest public HPC systems by energy efficiency.</li><li>In June 2025, all top-10 systems use GPU accelerators. <span class="cite">L01 p.25</span></li></ul> | In HPC, energy is a big cost factor. GPUs win not only on speed but on work per joule.
embedded | HPC to embedded |  | Programmable GPUs are also in gaming PCs, consoles, phones and embedded boards such as the Jetson Nano (quad-core ARM, 4 GiB RAM, embedded Linux). <span class="cite">L01 p.26</span> | What you learn here applies in every domain of computing, not only in supercomputers.
```

```mcq
Q: [easy] What stopped around 2003 and pushed chips towards parallelism?
- Growth in transistor count
- Growth in clock frequency
- Growth in memory size
A: 2
Why: Transistor counts kept doubling; clocks stalled because of power <span class="cite">L01 p.22</span>.

Q: [hard] Doubling the clock of a core does what to its dynamic power?
- About doubles it
- Leaves it the same
- Much more than doubles it
A: 3
Why: Higher <code>f</code> needs higher <code>V</code>, and <code>V</code> is squared <span class="cite">L01 p.23</span>.

Q: [hard] 90 % of a program is parallel. What is its speedup on 10 cores?
- About 5.3
- About 9.0
- About 10
A: 1
Why: <code>1 / (0.1 + 0.9/10) = 1 / 0.19 ≈ 5.3</code> <span class="cite">L01 p.24</span>.
```

## 2 · Two ways to build a processor

```keywords
latency | latency-oriented design | CPU | ALUs and FPUs built for low latency, large last-level caches, and sophisticated control: branch prediction, superscalar and out-of-order execution. <span class="cite">L01 p.29</span> | All of this makes <em>one</em> thread fast. It costs chip area and power that a GPU spends on arithmetic units instead.
ooo | branch prediction · superscalar · out-of-order |  | <ul class="kwb"><li>Branch prediction guesses which way a branch goes.</li><li>Superscalar issues several instructions per cycle.</li><li>Out-of-order runs instructions in a different order than written. <span class="cite">L01 p.29</span></li></ul> | GPUs have limited or no branch prediction and no OoO execution <span class="cite">p.32</span> — they hide waiting with many threads instead.
cpupar | SIMD · SMT · multicore | parallel features of CPUs | Modern CPUs are parallel too: several cores per die, SIMD vector extensions (one instruction on several values), and simultaneous multithreading (several hardware threads per core to hide latency). <span class="cite">L01 p.30</span> | Parallelism is not unique to GPUs. GPUs push the same ideas much further.
throughput | throughput-oriented design | MPP / GPU | Built for total work per second: many floating-point units, wide memory buses, fewer cache levels plus programmable on-chip memory, very wide SIMD or SIMT units. <span class="cite">L01 p.31</span> | Each thread is slow, but the total is huge. That is why CUDA programs launch millions of threads.
bandwidth | memory bandwidth |  | <ul class="kwb"><li>B300: 2 × 4096-bit bus, 8.2 TB/s.</li><li>Xeon 6990E+: 768-bit bus, 768 GB/s. <span class="cite">L01 p.31</span></li></ul> | About 10× more bandwidth on the GPU. Most kernels wait on memory, so this number usually decides how fast they run.
coproc | coprocessor | host + device | <ul class="kwb"><li>A GPU is usually a coprocessor: it needs a CPU for the operating system and I/O.</li><li>Exception: Intel Xeon Phi KNL. <span class="cite">L01 p.32</span></li></ul> | Every CUDA program has two sides: host code on the CPU and kernels on the device. Data moves between them (lectures 02–03).
manycore | manycore processor |  | <ul class="kwb"><li>Another name for a massively parallel processor: simpler control, lower clocks (~1.2 GHz base, &lt;</li><li>4 GHz boost), many cores. <span class="cite">L01 p.32</span></li></ul> | Lower clocks are fine: you win on numbers, not on single-thread speed.
```

```mcq
Q: [easy] Which feature belongs to a throughput-oriented processor?
- Deep out-of-order execution
- Wide memory buses
- A very high boost clock
A: 2
Why: Wide buses and programmable on-chip memory; simple control <span class="cite">L01 pp.31–32</span>.

Q: [easy] Why does a GPU usually need a CPU next to it?
- It is too slow at arithmetic
- It cannot store any data
- It cannot run the OS or I/O
A: 3
Why: It is a coprocessor <span class="cite">L01 p.32</span>.

Q: [hard] How much more memory bandwidth does the B300 have than the Xeon 6990E+?
- About ten times more
- About twice as much
- About a hundred times
A: 1
Why: 8.2 TB/s ÷ 768 GB/s ≈ 10.7 <span class="cite">L01 p.31</span>.
```

## 3 · Counting cores honestly

```keywords
notgpu | MPP ≠ GPU |  | <ul class="kwb"><li>GPUs are the most important massively parallel processors because they are everywhere.</li><li>Others exist: Intel Xeon Phi (discontinued), PEZY-SCx, Sunway SW26010P, Cerebras WSE-3. <span class="cite">L01 p.33</span></li></ul> | Exam question: Are all massively parallel processors GPUs? — no.
sm | SM vs CUDA core | SM ≈ CPU core | <ul class="kwb"><li>A CUDA core is roughly one FP32/INT32 arithmetic unit.</li><li>The streaming multiprocessor (SM) is the real compute engine: Blackwell Ultra has 160 SMs with 128 CUDA cores each. <span class="cite">L01 p.34</span></li></ul> | 18,944 CUDA cores and 288 CPU cores are not comparable. Compare SMs with CPU cores.
special | specialisation, not convergence |  | Are CPUs and GPUs converging? Currently, no. Power limits apply to GPUs as well, so latency and throughput designs stay specialised — and chips get more heterogeneous. <span class="cite">L01 p.35</span> | Programming massively parallel processors will remain relevant for the foreseeable future.
```

```mcq
Q: [easy] Which part of a GPU is the closest match to a CPU core?
- A streaming multiprocessor
- A single CUDA core
- A single thread
A: 1
Why: SM ≈ CPU core <span class="cite">L01 p.34</span>.

Q: [hard] Why do CPUs and GPUs not simply converge into one design?
- GPUs cannot run C++ code
- Power limits force specialisation
- CPUs cannot have many cores
A: 2
Why: Latency vs throughput specialisation is necessary under power limits <span class="cite">L01 p.35</span>.
```

## 4 · C++ habits the course expects

```keywords
raii | RAII | resource acquisition is initialization | <ul class="kwb"><li>Tie each resource to an object: acquire it in the constructor, release it in the destructor.</li><li>Avoid paired functions such as <code>new/delete</code>, <code>malloc/free</code>, <code>lock/unlock</code>. <span class="cite">L01 p.20</span></li></ul> | No leaks on early returns or exceptions. The exercise's <code>cuda&#95;ptr</code> is exactly this: a <code>std::unique&#95;ptr</code> whose deleter calls <code>cudaFree</code>.
rule5 | rule of zero / rule of five |  | <ul class="kwb"><li>If you write one of destructor, copy/move constructor or copy/move assignment, write (or delete) all five.</li><li>Better: write none and compose standard types.</li><li>One resource per class;</li><li>avoid <code>std::shared&#95;ptr</code>. <span class="cite">L01 p.20</span></li></ul> | A class that copies a raw GPU pointer by accident frees it twice.
```

```mcq
Q: [easy] What does RAII replace?
- Paired calls like malloc/free
- Templates and lambdas
- Exceptions and errors
A: 1
Why: Constructors and destructors manage the resource instead <span class="cite">L01 p.20</span>.

Q: [hard] A buffer class has a destructor that calls <code>cudaFree</code> but default copy operations. What goes wrong?
- Copies allocate twice
- Copies free the buffer twice
- Copies never free it
A: 2
Why: Both objects hold the same pointer, both destructors free it → rule of five <span class="cite">L01 p.20</span>.
```

<h2 id="more-mcq">5 · More multiple choice</h2>

<p>Click an option. Ten extra questions across the whole lecture.</p>

```mcq
Q: [easy] Around which year did CPU clock rates stop growing exponentially?
- About 2003
- About 1993
- About 2013
A: 1
Why: Power limits ended clock scaling <span class="cite">L01 p.22</span>.

Q: [easy] Which feature do GPUs have <em>little or none</em> of, compared with CPUs?
- Out-of-order execution
- Many floating-point units
- Wide memory buses
A: 1
Why: Limited or no branch prediction, no OoO execution <span class="cite">L01 p.32</span>.

Q: [easy] What does one CUDA core roughly correspond to?
- One FP32/INT32 arithmetic unit
- One full CPU core
- One whole SM
A: 1
Why: The SM is the real compute engine <span class="cite">L01 p.34</span>.

Q: [easy] Which ranking orders HPC systems by energy efficiency?
- Green500
- Top500
- MLPerf
A: 1
Why: In June 2025 all top-10 Green500 systems use GPUs <span class="cite">L01 p.25</span>.

Q: [easy] Which board is the lecture's embedded GPU example?
- Jetson Nano
- Xeon Phi KNL
- Cerebras WSE-3
A: 1
Why: Quad-core ARM, 4 GiB RAM, embedded Linux <span class="cite">L01 p.26</span>.

Q: [hard] What does <code>P ~ C·V²·f</code> predict if <code>V</code> doubles and <code>f</code> halves?
- Power doubles
- Power halves
- Power quadruples
A: 1
Why: <code>V² = 4×</code>, <code>f = 0.5×</code>, so <code>2×</code> <span class="cite">L01 p.23</span>.

Q: [hard] Moore's law still holds, yet one thread is not faster. Where do the extra transistors go?
- Into more cores and wider units
- Into higher clock rates
- Into larger branch predictors only
A: 1
Why: Power limits stopped the clock, not the transistor count <span class="cite">L01 p.22</span>.

Q: [hard] Which comparison between a GPU and a CPU is meaningful?
- SMs against CPU cores
- CUDA cores against CPU cores
- GPU clock against CPU clock
A: 1
Why: A CUDA core is only one arithmetic unit; an SM is the independent engine <span class="cite">L01 p.34</span>.

Q: [hard] Which statement matches the rule of zero?
- Write none of the five special members; compose standard types
- Write all five special members in every class
- Write only the destructor, never copy or move
A: 1
Why: Better than writing all five <span class="cite">L01 p.20</span>.

Q: [hard] What lets a throughput-oriented core tolerate slow memory?
- Many threads in flight to hide waiting
- A large out-of-order window
- A very high clock rate
A: 1
Why: GPUs hide latency with threads instead of speculation <span class="cite">L01 pp.31–32</span>.
```

<h2 id="recall">6 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
Moore's law | Transistor count doubles about every 2 years; still going.
end of clock scaling | Clocks stalled ~2003 because of power → parallelism.
dynamic power | Higher f needs higher V, V is squared → power grows faster than f.
Amdahl's law | Serial fraction caps speedup at 1/(1−p).
p grows with problem size | Bigger problems → larger p → better scaling.
Green500 | HPC ranked by flop/s per W; top 10 all use GPUs.
HPC to embedded | GPUs everywhere: HPC, consoles, phones, Jetson.
latency-oriented design | Make one thread fast: big caches, complex control.
branch prediction · superscalar · out-of-order | CPU tricks for one thread; GPUs drop them.
SIMD · SMT · multicore | CPUs: multicore + SIMD + SMT.
throughput-oriented design | Maximise total work: many units, wide buses, programmable on-chip memory.
memory bandwidth | GPU ~8.2 TB/s vs CPU 768 GB/s.
coprocessor | GPU needs a CPU for OS and I/O.
manycore processor | Many simpler, slower-clocked cores.
MPP ≠ GPU | Not all MPPs are GPUs: Xeon Phi, PEZY, Sunway, Cerebras.
SM vs CUDA core | CUDA core ≈ one ALU; SM ≈ CPU core.
specialisation, not convergence | Power limits keep CPUs and GPUs specialised.
RAII | Constructor acquires, destructor releases; no paired calls.
rule of zero / rule of five | All five special functions or none; one resource per class.
```

<h2 id="tf">7 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
F | [easy] Moore's law is a physical law of nature. | False. The slide calls it an observation (and goal), not a law <span class="cite">L01 p.22</span>.
T | [easy] A GPU is usually a coprocessor that needs a CPU for the OS and I/O. | True. Exception: Xeon Phi KNL <span class="cite">L01 p.32</span>.
F | [easy] All massively parallel processors are GPUs. | False. Cerebras, PEZY, Sunway and Xeon Phi are not <span class="cite">L01 p.33</span>.
T | [easy] GPUs usually run at lower clock frequencies than CPUs. | True. ~1.2 GHz base vs ~2.5 GHz <span class="cite">L01 pp.30, 32</span>.
F | [easy] Data-center GPUs always have display connectors. | False. They typically have none and focus on compute <span class="cite">L01 p.33</span>.
F | [easy] Moore's law says that the clock speed doubles about every two years. | False. It is about the number of <em>transistors</em> <span class="cite">L01 p.22</span>.
T | [easy] Dynamic power grows with the square of the voltage. | True. <code>P ~ C·V²·f</code> <span class="cite">L01 p.23</span>.
T | [easy] In Amdahl's law, <code>p</code> is the fraction of the work that can run in parallel. | True. The serial part <code>1 − p</code> never shrinks <span class="cite">L01 p.24</span>.
T | [easy] The Jetson Nano is an example of a programmable GPU in an embedded system. | True. Programmable GPUs range from HPC to embedded <span class="cite">L01 p.26</span>.
F | [easy] The Green500 ranks systems by raw speed. | False. It ranks by energy efficiency <span class="cite">L01 p.25</span>.
T | [hard] By Amdahl's law, no number of cores can push the speedup above 1/(1 − p). | True. As N grows, p/N goes to 0 <span class="cite">L01 p.24</span>.
F | [hard] A CUDA core is an independent processor with its own instruction stream, like a CPU core. | False. It is about one arithmetic unit inside an SM <span class="cite">L01 p.34</span>.
T | [hard] In many real problems the parallel fraction p grows with the problem size. | True. Which is why large problems scale well <span class="cite">L01 p.25</span>.
F | [hard] Modern CPUs have no parallel features; parallelism is unique to GPUs. | False. Multicore, SIMD and SMT <span class="cite">L01 p.30</span>.
F | [hard] Throughput-oriented processors spend more chip area on control logic than CPUs. | False. The opposite: simpler control, area goes to arithmetic units <span class="cite">L01 pp.29, 32</span>.
T | [hard] More cores at the same clock raise power only linearly. | True. No higher voltage is needed <span class="cite">L01 p.24</span>.
F | [hard] Out-of-order execution is a main feature of GPU cores. | False. GPUs have no OoO execution <span class="cite">L01 p.32</span>.
T | [hard] If you write a destructor for a resource class, you should also handle copy and move. | True. Rule of five <span class="cite">L01 p.20</span>.
F | [hard] Throughput-oriented processors use large last-level caches to hide latency. | False. They use fewer cache levels plus programmable on-chip memory and hide latency with threads <span class="cite">L01 p.31</span>.
T | [hard] If <code>p</code> grows with the problem size, larger inputs can use more cores efficiently. | True. That is why big problems scale despite Amdahl's limit <span class="cite">L01 p.25</span>.
```

<h2 id="whatis">8 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] Moore's law, and is it still valid? | The transistor count per chip doubles about every two years. Yes, it is still valid; what ended around 2003 was the growth in clock rate <span class="cite">L01 p.22</span>.
[easy] a latency-oriented processor? | A processor built to make one thread fast: low-latency ALUs/FPUs, large last-level caches, branch prediction, superscalar and out-of-order execution. A typical CPU <span class="cite">L01 p.29</span>.
[easy] a throughput-oriented processor? | A processor built for total work per second: many FP units, wide memory buses, programmable on-chip memory, wide SIMD/SIMT, simple control. A typical GPU <span class="cite">L01 p.31</span>.
[easy] a coprocessor? | A processor that needs a host CPU for the OS and I/O, and is given work by it. GPUs usually are <span class="cite">L01 p.32</span>.
[easy] RAII? | Resource Acquisition Is Initialization: a resource is acquired in a constructor and released in the destructor, so its lifetime follows the object <span class="cite">L01 p.20</span>.
[easy] branch prediction? | Guessing which way a branch goes so the pipeline keeps running. A latency-oriented CPU feature; GPUs have limited or none <span class="cite">L01 pp.29, 32</span>.
[easy] SIMD? | One instruction applied to several values at once (vector extensions). CPUs have it too <span class="cite">L01 p.30</span>.
[easy] SMT (simultaneous multithreading)? | Several hardware threads per core to hide latency <span class="cite">L01 p.30</span>.
[easy] a manycore processor? | Another name for a massively parallel processor: simpler control, lower clocks, many cores <span class="cite">L01 p.32</span>.
[easy] the serial fraction in Amdahl's law? | <code>1 − p</code>: the part that cannot be parallelised and never shrinks <span class="cite">L01 p.24</span>.
[hard] the reason power grows super-linearly with frequency? | <code>P ~ C·V²·f</code>. A higher frequency needs a higher voltage so gates switch in time, and the voltage enters squared <span class="cite">L01 p.23</span>.
[hard] the upper bound on speedup from Amdahl's law, and its consequence for MPPs? | <code>1/(1 − p)</code>, reached only with infinitely many cores. MPPs need massively parallel algorithms with a tiny serial fraction <span class="cite">L01 p.24</span>.
[hard] a streaming multiprocessor, compared to a CUDA core? | The SM is a self-contained compute engine (≈ a CPU core) containing many CUDA cores; a CUDA core is roughly one FP32/INT32 unit <span class="cite">L01 p.34</span>.
[hard] simultaneous multithreading, and how does it relate to GPUs? | Several hardware threads share one core to hide latency. GPUs take the same idea to the extreme: thousands of threads in flight hide memory latency <span class="cite">L01 p.30</span>.
[hard] the rule of five, and why does it matter for GPU buffers? | If you define one of destructor, copy/move constructor, copy/move assignment, define or delete all five. Otherwise copying a buffer object duplicates the raw pointer and both copies free it <span class="cite">L01 p.20</span>.
[hard] the difference between superscalar and out-of-order execution? | Superscalar issues several instructions per cycle. Out-of-order runs instructions in a different order than written when inputs are ready. Both are CPU latency tools <span class="cite">L01 p.29</span>.
[hard] the reason the voltage appears squared in dynamic power? | Switching faster needs the gate to reach its threshold sooner, so the voltage must rise; power scales with <code>V²</code> <span class="cite">L01 p.23</span>.
[hard] the list of massively parallel processors that are not GPUs? | Intel Xeon Phi (discontinued), PEZY-SCx, Sunway SW26010P, Cerebras WSE-3 <span class="cite">L01 p.33</span>.
[hard] a heterogeneous chip, and why are chips becoming more so? | Power limits keep latency and throughput designs specialised, so one chip combines different kinds of cores <span class="cite">L01 p.35</span>.
[hard] the way <code>cuda&#95;ptr</code> implements RAII? | A <code>std::unique&#95;ptr</code> whose deleter calls <code>cudaFree</code>: acquired on creation, released on destruction <span class="cite">L01 p.20</span>.
```

<h2 id="calc">9 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] Amdahl: <code>p = 0.75</code>, <code>N = 4</code>. Speedup?
S: <code>1 / (0.25 + 0.75/4) = 1 / 0.4375 ≈ 2.29</code> <span class="cite">L01 p.24</span>.

Q: [easy] <code>p = 0.95</code>. Maximum speedup with infinitely many cores?
S: <code>1 / 0.05 = 20</code> <span class="cite">L01 p.24</span>.

Q: [easy] Blackwell Ultra: 160 SMs × 128 CUDA cores. How many CUDA cores?
S: <code>160 × 128 = 20,480</code> <span class="cite">L01 p.34</span>.

Q: [easy] GPU 8.2 TB/s vs CPU 768 GB/s. Ratio?
S: <code>8200 / 768 ≈ 10.7</code> <span class="cite">L01 p.31</span>.

Q: [easy] B300 has 18,944 CUDA cores at 128 per SM. How many SMs are enabled?
S: <code>18,944 / 128 = 148</code> (the full chip has 160) <span class="cite">L01 p.34</span>.

Q: [easy] Amdahl: <code>p = 0.5</code>, <code>N = 2</code>. Speedup?
S: <code>1 / (0.5 + 0.25) = 4/3 ≈ 1.33</code> <span class="cite">L01 p.24</span>.

Q: [easy] <code>p = 0.9</code>. Maximum speedup with infinitely many cores?
S: <code>1 / (1 − p) = 10</code> <span class="cite">L01 p.24</span>.

Q: [easy] <code>P ~ C·V²·f</code>. The voltage doubles at a fixed clock. Power?
S: <code>2² = 4×</code> <span class="cite">L01 p.23</span>.

Q: [easy] Moore's law: transistors double every two years. Growth over ten years?
S: <code>2⁵ = 32×</code> <span class="cite">L01 p.22</span>.

Q: [easy] B300 bus 2 × 4096 bit, Xeon bus 768 bit. Ratio of bus widths?
S: <code>8192 / 768 ≈ 10.7</code>, close to the bandwidth ratio 8.2 TB/s : 768 GB/s <span class="cite">L01 p.31</span>.

Q: [hard] Which parallel fraction <code>p</code> gives a speedup of 50 on 100 cores?
S: <code>(1 − p) + p/100 = 0.02</code> → <code>1 − 0.99p = 0.02</code> → <code>p ≈ 0.9899</code>. Even 1 % serial work halves the efficiency <span class="cite">L01 p.24</span>.

Q: [hard] <code>P ~ C·V²·f</code>. Raising <code>f</code> by 1.5× needs 1.2× higher <code>V</code>. How much does power grow?
S: <code>1.2² × 1.5 = 2.16×</code>: 50 % more speed for 116 % more power <span class="cite">L01 p.23</span>.

Q: [hard] Replace one core at <code>f</code> by two cores at <code>0.5 f</code>, each at <code>0.7 V</code>. Total power compared to before?
S: Per core <code>0.49 × 0.5 = 0.245</code>; two cores <code>0.49</code>. Same throughput for perfectly parallel code at half the power — the case for parallelism <span class="cite">L01 pp.23–24</span>.

Q: [hard] <code>p = 0.9</code>. How many cores do you need for a speedup of 8?
S: <code>0.1 + 0.9/N = 0.125</code> → <code>N = 36</code>. For a speedup of 9 you would already need 81 <span class="cite">L01 p.24</span>.

Q: [hard] <code>p = 0.99</code>. Speedup on 1,000 cores, and how close is it to the limit?
S: <code>1 / (0.01 + 0.00099) ≈ 91</code>, versus the limit 100 — 91 % of the maximum <span class="cite">L01 p.24</span>.

Q: [hard] <code>p = 0.8</code>, <code>N = 4</code>. Speedup, and the limit?
S: <code>1 / (0.2 + 0.2) = 2.5</code>; limit <code>1 / 0.2 = 5</code> <span class="cite">L01 p.24</span>.

Q: [hard] <code>p = 0.8</code>. How many cores give a speedup of 4?
S: <code>0.2 + 0.8/N = 0.25 ⇒ N = 16</code> <span class="cite">L01 p.24</span>.

Q: [hard] <code>p = 0.999</code>, <code>N = 1000</code>. Speedup?
S: <code>1 / (0.001 + 0.000999) ≈ 500</code>: only half of the 1000 cores' worth <span class="cite">L01 p.24</span>.

Q: [hard] A program takes 20 ms serial work + 80 ms parallel work on one core. Time on 16 cores, speedup, limit?
S: <code>20 + 80/16 = 25 ms</code>; speedup <code>100/25 = 4</code>; limit <code>100/20 = 5</code> <span class="cite">L01 p.24</span>.

Q: [hard] <code>p = 0.9</code>, <code>N = 100</code>. Speedup and parallel efficiency <code>S/N</code>?
S: <code>S = 1/(0.1 + 0.009) ≈ 9.17</code>; efficiency <code>≈ 9.2 %</code> <span class="cite">L01 p.24</span>.
```

<h2 id="exam">10 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Compare.</strong> Name three features of a latency-oriented CPU and three of a throughput-oriented GPU <span class="cite">L01 pp.29–32</span>.
[easy] <strong>True/False + justify.</strong> All massively parallel processors are GPUs. Give two counterexamples <span class="cite">L01 p.33</span>.
[easy] <strong>Explain.</strong> Why do all Green500 top-10 systems use GPUs <span class="cite">L01 p.25</span>?
[easy] <strong>Explain.</strong> What is RAII? Name three CUDA resources you would manage with it <span class="cite">L01 p.20</span>.
[easy] <strong>Explain.</strong> Why is memory bandwidth often more important for GPU performance than the number of arithmetic units <span class="cite">L01 p.31</span>?
[easy] <strong>Explain.</strong> How do modern CPUs already use parallelism (SIMD, SMT, multicore)? Why does this not make them massively parallel processors <span class="cite">L01 p.30</span>?
[easy] <strong>Compare.</strong> What does a latency-oriented core spend chip area on, and what does a GPU spend it on instead <span class="cite">L01 pp.29–32</span>?
[easy] <strong>Explain.</strong> Name three domains where programmable GPUs are used, from HPC to embedded. Why does the course apply to all of them <span class="cite">L01 p.26</span>?
[easy] <strong>Explain.</strong> What is a coprocessor? What does that imply for the structure of every CUDA program <span class="cite">L01 p.32</span>?
[easy] <strong>Explain.</strong> The slide calls Moore's law an observation (and goal). What exactly is observed, and what is not covered by it <span class="cite">L01 p.22</span>?
[hard] <strong>Explain.</strong> Moore's law still holds, yet single-thread speed stalled around 2003. Explain with <code>P ~ C·V²·f</code> and say what designers did instead <span class="cite">L01 pp.22–24</span>.
[hard] <strong>Compute and conclude.</strong> A program is 95 % parallel. Speedup on 1,000 cores, and the limit? What does that mean for algorithm design <span class="cite">L01 p.24</span>?
[hard] <strong>Argue.</strong> A GPU is sold with 18,944 cores, a CPU has 288. Are these numbers comparable? What is the right comparison <span class="cite">L01 p.34</span>?
[hard] <strong>Argue.</strong> Why does the lecturer expect CPUs and GPUs to stay distinct <span class="cite">L01 p.35</span>?
[hard] <strong>Design.</strong> With a fixed power budget, argue for many slow cores vs one fast core using both <code>P ~ C·V²·f</code> and Amdahl's law. When does the fast core win?
[hard] <strong>Derive.</strong> State Amdahl's law, derive the limit <code>1/(1 − p)</code>, and apply it to <code>p = 0.9</code>, <code>N = 8</code> <span class="cite">L01 p.24</span>.
[hard] <strong>Argue.</strong> Use <code>P ~ C·V²·f</code> to show that two cores at half the clock can beat one core at full clock in work per joule <span class="cite">L01 pp.23–24</span>.
[hard] <strong>Argue.</strong> Massively parallel processors require massively parallel algorithms. What does this say about programs with a small <code>p</code>, and when does <code>p</code> grow <span class="cite">L01 pp.24–25</span>?
[hard] <strong>Design.</strong> A class wraps a <code>cudaMalloc</code> buffer. Which special member functions does it need, which would you delete, and why <span class="cite">L01 p.20</span>?
[hard] <strong>Evaluate.</strong> The GPU has 18,944 cores and the CPU has 288, so the GPU is 65× more parallel. Where is this wrong, and what would you compare instead <span class="cite">L01 p.34</span>?
```

## Read next

<p>Primary source: Hwu, Kirk &amp; El Hajj, <em>Programming Massively Parallel Processors</em>, chapter 1 (recommended on <span class="cite">L03 p.6</span>). The worked numbers are also in the <a href="../lectures/01-introduction.html">lecture 01 hub</a>. Then review with the <a href="../reference/l01-introduction.html">L01 cheat sheet</a>.</p>
