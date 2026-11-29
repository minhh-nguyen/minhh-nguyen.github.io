---
kind: page
section: Practice lessons
course: HCSD
lecture: 05
topic: GAN and diffusion math
title: GAN and diffusion math by hand
subtitle: One win: compute the key numbers of GANs and diffusion — the optimal discriminator, the value at equilibrium, noise schedules, the closed-form forward step and guidance.
win: You can evaluate D*, the GAN value at the optimum, ᾱ_t of a schedule, the signal and noise in x_t, a guided noise prediction and the sampling cost.
out: lessons/0009-gan-diffusion-math.html
---

## 1. GAN: optimal discriminator and value

```math
D*(x) = p_data(x) / (p_data(x) + p_g(x))        V(D*, G) = −log 4 + 2·JSD(p_data ‖ p_g)
```

[[L05 p.12]]

```steps
Step 1: At some x, p_data = 0.3 and p_g = 0.1. D*(x)? | 0.3 / 0.4 = 0.75 [[L05 p.12]].
Step 2: Where p_data = p_g? | D* = ½ [[L05 p.12]].
Step 3: Value when p_g = p_data? | JSD = 0, so V = −log 4 ≈ −1.386 [[L05 p.12]].
Key: Disjoint supports give JSD = log 2 however far apart — the gradient saturates [[L05 p.30]].
```

The generator is trained with the non-saturating loss L_G = −E_z[log D(G(z))] [[L05 p.16]].

## 2. Diffusion: the noise schedule

```math
α_t = 1 − β_t        ᾱ_t = α₁ ⋯ α_t        x_t = √ᾱ_t · x₀ + √(1 − ᾱ_t) · ε
```

[[L06 pp.15–16]]

```steps
Step 1: β₁ = 0.1, β₂ = 0.2. ᾱ₂? | 0.9 · 0.8 = 0.72 [[L06 p.15]].
Step 2: Image weight and noise variance at t = 2? | √0.72 ≈ 0.85; 1 − 0.72 = 0.28 [[L06 p.15]].
Step 3: DDPM at t = 300: mixer? | 0.63·x₀ + 0.78·ε [[L06 pp.16, 21]].
Key: The variance stays 1: (1 − β_t)·1 + β_t·1 = 1 [[L06 p.13]].
```

| t (DDPM) | signal √ᾱ_t | pixel x₀ = 0.8: mean / spread |
| --- | --- | --- |
| 100 | 0.947 | 0.76 / 0.32 |
| 300 | 0.630 | 0.50 / 0.78 |
| 500 | 0.280 | 0.22 / 0.96 |
| 1000 | 0.006 | 0.00 / 1.00 |

[[L06 p.14]]

## 3. Guidance and cost

```math
ε̃ = ε_θ(x_t, t, ∅) + w · (ε_θ(x_t, t, c) − ε_θ(x_t, t, ∅))
```

[[L06 p.29]]

```steps
Step 1: Unconditional prediction 0.2, conditional 0.5, w = 3? | 0.2 + 3·0.3 = 1.1 [[L06 p.29]].
Step 2: Network passes for 50 guided steps? | 2 per step → 100 [[L06 pp.29, 40]].
Step 3: Latent of a 512² × 3 image with f = 8? | 64² × 4, ≈48x fewer values [[L06 pp.38, 40]].
Key: cost = steps × cost per step; DDIM/ODE solvers cut 1000 steps to 20–50 [[L06 p.40]].
```

## 4. Exercises

```calc
Q: D*(x) where p_data = 0.2 and p_g = 0.6?
S: 0.2 / 0.8 = **0.25** [[L05 p.12]].
N: 0.25 | 0

Q: Upper bound of JSD (natural log)?
S: log 2 ≈ **0.693** [[L05 p.12]].
N: 0.693 | 0.001

Q: ᾱ₃ for β = 0.1, 0.2, 0.5?
S: 0.9 · 0.8 · 0.5 = **0.36** [[L06 p.15]].
N: 0.36 | 0

Q: With ᾱ_t = 0.36, the image weight √ᾱ_t?
S: **0.6** [[L06 p.16]].
N: 0.6 | 0

Q: With ᾱ_t = 0.36, the noise weight √(1 − ᾱ_t)?
S: √0.64 = **0.8** [[L06 p.16]].
N: 0.8 | 0

Q: x₀ = 0.5, ᾱ_t = 0.36, ε = 1: x_t?
S: 0.6·0.5 + 0.8·1 = **1.1** [[L06 p.16]].
N: 1.1 | 0

Q: Clean-image guess from x_t = 1.1, ᾱ_t = 0.36, ε̂ = 1.
S: (1.1 − 0.8) / 0.6 = **0.5** [[L06 p.24]].
N: 0.5 | 0

Q: Guided prediction: unconditional 0.1, conditional 0.4, w = 7.5?
S: 0.1 + 7.5·0.3 = **2.35** [[L06 p.29]].
N: 2.35 | 0.01

Q: Network passes for a DDPM image with T = 1000, no guidance?
S: **1000**; a GAN needs 1 [[L06 p.22]].
N: 1000 | 0

Q: Resolution growth from 48² (2014) to 1024² (ProGAN): factor in pixels?
S: 1024² / 48² ≈ **455** ("over 400x") [[L05 p.20]].
N: 455 | 1
```

## 5. Quick check

```mcq
Q: What does the diffusion network predict in the simple loss?
- The noise ε that was added
- The clean image directly
- The time step t
A: 1
Why: L_simple = E‖ε − ε_θ(x_t, t)‖² [[L06 p.20]].

Q: Which GAN penalty does StyleGAN use on real images?
- R1 with γ = 10
- A KL term
- Dropout
A: 1
Why: R1 = (γ/2)E‖∇_x D(x)‖² on real images, γ = 10 [[L05 p.31]].
```

Next: practice lesson 0010 · Lectures 05 and 06 notes · lessons 0005 and 0006.
