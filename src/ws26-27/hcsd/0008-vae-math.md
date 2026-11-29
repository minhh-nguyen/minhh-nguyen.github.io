---
kind: page
section: Practice lessons
course: HCSD
lecture: 04
topic: VAE math by hand
title: VAE math by hand
subtitle: One win: compute the numbers behind a VAE — likelihood, Bayes, KL, the ELBO's two terms and a reparameterised sample.
win: You can compute a likelihood and a posterior on a small example, a Gaussian KL in one and in J dimensions, a reparameterised sample, and an interpolation in latent space.
out: lessons/0008-vae-math.html
---

## 1. Likelihood and Bayes

```math
L(θ) = p_θ(x₁) · … · p_θ(x_N)        p(z | x) = p(x | z) p(z) / p(x)
```

[[L04 pp.11, 13]]

```steps
Step 1: 3 of 5 faces smile, θ = probability of a smile. L(0.6)? | 0.6³·0.4² ≈ 0.035, the largest [[L04 p.13]].
Step 2: Best θ? | θ* = 3/5 = 0.6 [[L04 p.13]].
Step 3: Tree: p(up) = 0.3·0.9 + 0.7·0.2? | 0.27 + 0.14 = 0.41 [[L04 p.15]].
Step 4: Posterior p(smile \| up)? | 0.27 / 0.41 = 0.66 [[L04 p.17]].
Key: Posterior = likelihood × prior / evidence; for faces the evidence is an intractable integral [[L04 p.16]].
```

## 2. KL divergence

```math
D_KL(q ‖ p) = E_q[log q − log p] ≥ 0        D_KL(N(μ, σ²) ‖ N(0,1)) = ½(μ² + σ² − log σ² − 1)
```

[[L04 pp.22–23, 38]]

```steps
Step 1: q = N(1, 1)? | ½(1 + 1 − 0 − 1) = 0.50 [[L04 p.22]].
Step 2: q = N(0, 0.5²)? | ½(0 + 0.25 − log 0.25 − 1) ≈ 0.32 [[L04 p.22]].
Step 3: J = 2, μ = (0.5, −1), σ = (1, 0.5)? | 0.125 + 0.818 = 0.943 [[L04 p.38]].
Key: KL is not symmetric: q = (0.5, 0.5), p = (0.9, 0.1) gives 0.51 one way and 0.37 the other [[L04 p.23]].
```

## 3. The ELBO and the loss

```math
ℒ = E_q[log p_θ(x | z)] − D_KL(q_φ(z | x) ‖ p(z)) ≤ log p_θ(x)        L_VAE = −ℒ
```

[[L04 pp.31–32]]

The gap between log p_θ(x) and ℒ is D_KL(q_φ(z | x) ‖ p_θ(z | x)) ≥ 0 [[L04 p.33]].
Weighting the KL by β trades reconstruction against a regular latent space; β = 1 is the ELBO [[L04 p.45]].

## 4. Reparameterisation and interpolation

```math
z = μ + σ ⊙ ε,  ε ~ N(0, I)        z(α) = (1 − α) μ_A + α μ_B
```

[[L04 pp.36, 49]]

```steps
Step 1: μ = 0.5, σ = 1, ε = 0.3? | z = 0.8 [[L04 p.36]].
Step 2: μ moves to 0.6, same ε? | z = 0.9: z follows μ with ∂z/∂μ = 1 [[L04 p.36]].
Step 3: Encoder outputs log σ² = 0. σ? | σ = exp(½·0) = 1 [[L04 p.40]].
Key: The randomness sits in ε, so gradients flow through μ and σ.
```

## 5. Exercises

```calc
Q: L(0.5) for 3 smiles out of 5 faces?
S: 0.5⁵ ≈ **0.031** [[L04 p.13]].
N: 0.031 | 0.001

Q: D_KL(N(2, 0.5²) ‖ N(0, 1))?
S: ½(4 + 0.25 + 1.386 − 1) ≈ **2.32** [[L04 p.22]].
N: 2.32 | 0.01

Q: D_KL(N(0, 1) ‖ N(0, 1))?
S: ½(0 + 1 − 0 − 1) = **0** [[L04 pp.22–23]].
N: 0 | 0

Q: D_KL(N(0.5, 1) ‖ N(0, 1))?
S: ½(0.25 + 1 − 0 − 1) = **0.125** [[L04 p.38]].
N: 0.125 | 0

Q: μ = −0.2, σ = 0.5, ε = 0.4: z?
S: −0.2 + 0.2 = **0** [[L04 p.36]].
N: 0 | 0

Q: Encoder outputs log σ² = −2 ln 2 (σ² = 0.25). σ?
S: exp(½ · ln 0.25) = **0.5** [[L04 p.40]].
N: 0.5 | 0

Q: Interpolate μ_A = 0, μ_B = 2 at α = 0.25.
S: 0.75·0 + 0.25·2 = **0.5** [[L04 p.49]].
N: 0.5 | 0

Q: How many pixel values does a 64×64×3 face have?
S: **12 288** [[L04 p.6]].
N: 12288 | 0

Q: A latent of J = 128 for that face is how many times smaller?
S: 12 288 / 128 = **96** [[L04 pp.6–7]].
N: 96 | 0

Q: Stable Diffusion's autoencoder maps 512×512×3 to 64×64×4. How many values in the latent?
S: 64·64·4 = **16 384** [[L04 p.50]].
N: 16384 | 0
```

## 6. Quick check

```mcq
Q: Why can a plain autoencoder not generate new faces?
- Its latent space has no prior to sample from
- It has no decoder
- Its loss is a KL
A: 1
Why: A VAE adds the prior p(z) = N(0, I) and a distribution per input [[L04 pp.9, 11]].

Q: What does maximising the ELBO also do?
- Shrinks D_KL(q_φ(z | x) ‖ p_θ(z | x)), the gap to log p_θ(x)
- Makes the prior wider
- Removes the decoder's noise
A: 1
Why: log p_θ(x) − ℒ = D_KL(q ‖ posterior) [[L04 p.33]].
```

Next: practice lesson 0009 · Lecture 04 notes · lesson 0004.
