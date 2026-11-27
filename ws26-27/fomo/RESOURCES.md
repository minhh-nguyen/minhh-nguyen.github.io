# Resources

## Primary (highest trust — the exam is built from these)
- **Course slides**, `../lectures/Lecture_0N_*.pdf` (WS 26/27) — cite as *deck p.N*.
- **Exercises / projects**, `../exercises/*.pdf`.
- **Previous year**, `../ws25⁄26/` — later lectures (GPUs, accelerators, networking, cloud, virtualization) and
  the Experiments lecture; may be revised this year.

## Books / chapters
- Arpaci-Dusseau & Arpaci-Dusseau, *Operating Systems: Three Easy Pieces* (free):
  - Ch. 37 Hard Disk Drives — https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf (seek, rotation, transfer; random vs sequential)
  - Ch. 44 Flash-based SSDs — https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf (FTL, GC, write amplification, wear leveling)
  - Ch. 40 File System Implementation — https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf (inodes, bitmaps, superblock)

## Papers cited in slides
- Didona et al., "Understanding Modern Storage APIs" (SYSTOR 2022) — https://atlarge-research.com/pdfs/2022-systor-apis.pdf
  (libaio vs io_uring vs SPDK; Storage p.32)

## Community
- Course Moodle forum (Kickoff p.13) and the Thursday Q&A exercise sessions (Kickoff p.12).
- Ulrich Drepper, "What Every Programmer Should Know About Memory" (2007) —
  https://people.freebsd.org/~lstewart/articles/cpumemory.pdf (DRAM §2, caches §3, TLB §4.3; lesson 0002)
- Intel Intrinsics Guide — https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html (Vectorization p.50; lesson 0005)
- Algorithmica, SIMD masking — https://en.algorithmica.org/hpc/simd/masking/ (Vectorization p.50; lesson 0005)
- Kersten et al., "Everything You Always Wanted to Know About Compiled and Vectorized Queries But Were Afraid to Ask" — https://db.in.tum.de/~kersten/vectorization_vs_compilation.pdf (Vectorization p.28)
- Franke, Russell, Kirkwood, "Fuss, Futexes and Furwocks" — https://cis.temple.edu/~giorgio/cis307/readings/futex.pdf (Concurrency p.31; lesson 0006)
- Eli Bendersky, "Basics of Futexes" — https://eli.thegreenplace.net/2018/basics-of-futexes/ (Concurrency p.31)
