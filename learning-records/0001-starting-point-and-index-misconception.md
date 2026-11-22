# Learning record 0001 — Starting point and a misconception about indices

**Date:** 2026-11-20
**Context:** First working session on Exercise 1 (grayscale, convolution, histogram).

## What was demonstrated

- Implemented host/device allocation (1.1a) and host↔device copies (1.1b) without help beyond the concept of the memory spaces. Recognised that `cpu_matrix::data` and `gpu_matrix::data` have different pointer types and therefore need different allocators.
- Wrote the grayscale kernel (1.2) correctly: one thread per pixel, 2D launch, bounds check on both axes, channel unpacking, and the `l | (l<<8) | (l<<16)` repacking. This matched the CPU reference on the first try after the bounds fix.
- Wrote the convolution index arithmetic (1.3) with `int64_t` throughout, correct clamp on both axes, correct tap order `i + j*fw`, and the `+0.5f` rounding.

## Misconceptions corrected

- **Believed a kernel could derive image dimensions on its own.** Added `numRows`/`numCols` that were never parameters. Corrected: sizes must come in as kernel arguments; a kernel sees only what the launch passes.
- **Confused "one dimension of the launch" with "one index".** For the histogram, the 1D launch (`compute_dim(img.width, ...)`, 63×64 threads) was read as if `blockIdx.y` still varied. Result: `y` was always 0 and only the first row was processed — 4032 of 12,192,768 pixels. Corrected: with a 1D launch there is one parallel index (the column) and the row becomes a sequential loop inside the thread.
- **Treated `+=` on a shared counter as safe.** The histogram posts were flat because read-modify-write across 4032 threads lost most increments. Corrected: increments on a contended address must be atomic.
- **Unsigned underflow at the border.** Computed `x - x_offset` in an unsigned type, so `0 - 1` wrapped to 2⁶⁴−1 and `std::max(0, ...)` silently did nothing. Corrected: do index arithmetic in a signed type, cast to unsigned only when forming the final address.
- **`std::min`/`std::max` in device code.** Compile error: `constexpr __host__` functions cannot be called from `__global__` without `--expt-relaxed-constexpr`. Recognised the build flag mentioned on slide 04 as the relevant knob.

## Implications for teaching

- Ready for: shared memory and tile/halo reasoning, atomic contention and privatisation, warp/coalescing reasoning with concrete addresses.
- Still needs practice: reading a launch configuration and predicting *which* mapping it implies; distinguishing "wrong result" bug classes (missing work vs. lost updates vs. wrong formula).
- Works well with concrete numeric examples and with being asked "what is the total?" as a self-check.

## Next zone of proximal development

1. Design a shared-memory histogram (privatisation) and justify the two barriers.
2. Reason about the cost difference between 12.2M global atomics and 63·32 global atomics.
3. Connect the convolution kernel to the tile + halo pattern, including bank conflicts with stride 34.
