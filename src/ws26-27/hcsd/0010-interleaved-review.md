---
kind: page
section: Practice lessons
course: HCSD
lecture: 01–06
topic: Interleaved review
title: Interleaved review, lectures 01–06
subtitle: One win: retrieve each lecture's core idea when the questions arrive mixed. Answer before you look.
win: You can answer mixed questions from all six lectures without knowing which lecture they come from.
out: lessons/0010-interleaved-review.html
---

## 1. Mixed questions

```mcq
Q: A dataset edits real people's age and pose. Where is it on the spectrum?
- Edited: semi-synthetic, still tied to real people
- Fully synthetic
- Real
A: 1
Why: Real · Augmented · Edited · Conditioned · Fully synthetic [[L01 p.11]].

Q: Which model family has no density, but fast sampling?
- GAN
- VAE
- Diffusion
A: 1
Why: VAE: bound / fast; GAN: none / fast; diffusion: bound or exact / slow [[L01 p.16]].

Q: Why divide QKᵀ by √d_k?
- Unscaled scores make softmax too sharp
- To make the rows sum to 1
- To remove the value matrix
A: 1
Why: Without scaling the "cat" row is (0.04, 0.71, 0.26) instead of (0.07, 0.62, 0.31) [[L03a p.30]].

Q: Which margin loss adds m to the angle?
- ArcFace
- CosFace
- Softmax
A: 1
Why: ArcFace s·cos(θ + m); CosFace s·(cos θ − m) [[L03b p.7]].

Q: What makes the VAE sample differentiable?
- z = μ + σ ⊙ ε with ε ~ N(0, I)
- A discriminator
- A fixed z for each image
A: 1
Why: The reparameterisation trick [[L04 p.36]].

Q: At the GAN equilibrium, what does D output?
- ½ everywhere
- 1 on real images
- 0 on fakes
A: 1
Why: p_g = p_data and D(x) = ½ [[L05 p.10]].

Q: What does classifier-free guidance cost at sampling time?
- Two network evaluations per step
- A separate classifier network
- Retraining for every prompt
A: 1
Why: One conditional and one unconditional pass per step [[L06 p.29]].

Q: A synthetic face set reproduces near-copies of training faces. Which risk is this?
- Memorisation
- Domain gap
- Model collapse
A: 1
Why: The generator outputs near-copies of training data [[L01 p.33]].

Q: Train RMSE 0.00, test RMSE 0.57 for a degree-9 polynomial. What happened?
- Overfitting
- Underfitting
- A good fit
A: 1
Why: r = 9 fits the training data exactly but generalises worse than r = 3 [[L02 p.58]].

Q: In StyleGAN, which layers control coarse styles such as pose?
- The 4²–8² resolutions
- The 64²–1024² resolutions
- The mapping network only
A: 1
Why: Coarse 4²–8², middle 16²–32², fine 64²–1024² [[L05 p.25]].
```

## 2. Mixed calculations

```calc
Q: Conv output: W = 28, K = 3, P = 1, S = 1?
S: (28 − 3 + 2)/1 + 1 = **28** [[L02 p.44]].
N: 28 | 0

Q: Softmax CE when the true class has probability 0.659?
S: −ln 0.659 ≈ **0.417** [[L02 p.18]].
N: 0.417 | 0.001

Q: D_KL(N(1, 1) ‖ N(0, 1))?
S: ½(1 + 1 − 0 − 1) = **0.5** [[L04 p.22]].
N: 0.5 | 0

Q: D*(x) with p_data = 0.5, p_g = 0.5?
S: **0.5** [[L05 p.12]].
N: 0.5 | 0

Q: ᾱ₂ with β₁ = 0.1, β₂ = 0.2?
S: 0.9 · 0.8 = **0.72** [[L06 p.15]].
N: 0.72 | 0

Q: Tokens of a 224² image with P = 16?
S: **196** [[L03a p.18]].
N: 196 | 0
```

## 3. Explain in one minute

```exam
Explain | Why is synthetic data not automatically private [[L01 p.33]]?
Explain | What the KL term does to the VAE's latent space [[L04 p.43]].
Explain | Why GANs can collapse onto one mode [[L05 p.17]].
Explain | Why diffusion sampling is slow, and two ways to speed it up [[L06 pp.22, 40]].
```

Back to the HCSD course page for the lessons, lectures and references.
