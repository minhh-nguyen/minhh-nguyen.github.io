---
kind: page
section: Practice lessons
course: HCSD
lecture: 02
topic: Network math by hand
title: Network math by hand
subtitle: One win: compute what a network does — parameters, output sizes, softmax, cross-entropy, one backprop step, attention — without a framework.
win: You can count parameters and feature-map sizes, run softmax and cross-entropy, do one gradient step by hand, and compute one row of self-attention.
out: lessons/0007-network-math.html
---

## 1. Counting parameters

A dense net with layer sizes n₀ … n_L has n₀n₁ + … + n_{L−1}n_L weights plus n₁ + … + n_L biases [[L02 p.13]].

```steps
Step 1: 784–256–10: weights? | 784·256 + 256·10 = 200 704 + 2 560 = 203 264 [[L02 p.13]].
Step 2: Biases? | 256 + 10 = 266 [[L02 p.13]].
Step 3: Total? | 203 530 parameters, as on the slide [[L02 p.13]].
Key: Weights between consecutive layers, one bias per non-input neuron.
```

A convolution shares weights: 64 filters of 3×3×3 have 1 728 weights, while a dense layer from a 224×224×3 image to 1 000 neurons has ≈150 M [[L03a pp.6–7]].

## 2. Output sizes

```math
conv:            (W − K + 2P) / S + 1
transposed conv: (n − 1)·s − 2p + m
```

[[L02 pp.44, 53]]

```steps
Step 1: 7×7 input, 3×3 kernel, stride 2, no padding? | (7 − 3)/2 + 1 = 3 → 3×3 [[L03a p.8]].
Step 2: ViT patches of a 224² image with P = 16? | N = 224²/16² = 196 tokens of 16·16·3 = 768 numbers [[L03a p.18]].
Step 3: Transposed conv, n = 2, s = 2, p = 0, m = 2? | (2 − 1)·2 + 2 = 4 [[L03a p.36]].
Key: Sizes first, then parameters; most exam slips are off-by-one in the size formula.
```

## 3. Softmax and cross-entropy

```math
ŷ_k = exp(z_k) / Σ_j exp(z_j)        L = −log ŷ_c        ∂L/∂z = ŷ − y
```

[[L02 pp.16–18]]

```steps
Step 1: z = (2.0, 1.0, 0.1): probabilities? | (0.659, 0.242, 0.099) [[L02 p.18]].
Step 2: Loss if the true class is 1? | −log 0.659 = 0.417 [[L02 p.18]].
Step 3: Loss if the true class is 3? | −log 0.099 = 2.317 [[L02 p.18]].
Key: Confident and wrong is expensive.
```

## 4. One backprop step

The slide's neuron: x = 2, w = 0.5, b = −1, target y = 1 [[L02 p.23]].

```steps
Step 1: Forward: a? | a = 0.5, loss L = 0.125 [[L02 p.23]].
Step 2: Gradients? | ∂L/∂w = −0.25, ∂L/∂b = −0.125 [[L02 p.23]].
Step 3: Update with η = 0.1? | w = 0.5 + 0.025 = 0.525; b = −1 + 0.0125 = −0.9875 [[L02 p.23]].
Key: w ← w − η·∂L/∂w; a negative gradient raises the weight.
```

## 5. One row of attention

```math
Attention(Q, K, V) = softmax(QKᵀ / √d_k) V
```

[[L03a p.21]]

```steps
Step 1: Scores of "cat" (0, 3, 2), d_k = 2: scale? | ÷ √2 → (0, 2.12, 1.41) [[L03a pp.29–30]].
Step 2: Softmax? | (0.07, 0.62, 0.31) [[L03a p.30]].
Step 3: Without the scaling? | (0.04, 0.71, 0.26): sharper, which is why √d_k is used [[L03a p.30]].
Key: Rows of the attention matrix sum to 1 [[L03a p.23]].
```

## 6. Exercises

```calc
Q: Parameters of a 3–5–5–5–1 dense net?
S: Weights 15 + 25 + 25 + 5 = 70; biases 5 + 5 + 5 + 1 = 16; total **86** [[L02 p.13]].
N: 86 | 0

Q: Conv output width: W = 32, K = 5, P = 2, S = 1?
S: (32 − 5 + 4)/1 + 1 = **32** [[L02 p.44]].
N: 32 | 0

Q: Conv output width: W = 64, K = 4, P = 1, S = 2?
S: (64 − 4 + 2)/2 + 1 = 31 + 1 = **32** [[L02 p.44]].
N: 32 | 0

Q: Weights of 128 filters of 3×3×64?
S: 128 × 576 = **73 728** [[L03a pp.6–7]].
N: 73728 | 0

Q: Tokens of a 112² image with P = 8?
S: 112²/8² = **196** [[L03a p.18]].
N: 196 | 0

Q: Tokens entering a ViT-Base/16 block for a 224² image?
S: 196 patches + 1 class token = **197** [[L03a p.19]].
N: 197 | 0

Q: Epoch of N = 500 000 images with batch B = 512: updates?
S: 500 000 / 512 ≈ **977** [[L02 p.28]].
N: 977 | 1

Q: Largest value of the sigmoid derivative?
S: σ(0)(1 − σ(0)) = **0.25** [[L02 p.22]].
N: 0.25 | 0

Q: Cosine of a = (0.6, 0.8) and b = (0.8, 0.6)?
S: 0.48 + 0.48 = **0.96** [[L03b p.3]].
N: 0.96 | 0

Q: Triplet loss with d(a,p)² = 0.5, d(a,n)² = 0.6, α = 0.2?
S: max(0, 0.5 − 0.6 + 0.2) = **0.1** [[L03b p.6]].
N: 0.1 | 0
```

## 7. Quick check

```mcq
Q: Why does a ResNet train deeper than a plain net?
- The skip adds 1 to ∂y/∂x, so gradients do not vanish
- It has fewer parameters
- It uses sigmoid activations
A: 1
Why: y = F(x) + x gives ∂y/∂x = ∂F/∂x + 1 [[L02 pp.49, 55]].

Q: Which initialisation suits ReLU?
- He, Var(w) = 2/n_in
- Xavier, Var(w) = 2/(n_in + n_out)
- All zeros
A: 1
Why: Xavier is for tanh, He for ReLU [[L02 p.64]].
```

Next: practice lesson 0008 · Lecture 02 and 03 notes · lessons 0002 and 0003.
