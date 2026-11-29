---
kind: page
section: Lectures
course: HCSD
lecture: 04
topic: Probabilistic models and VAEs
title: Lecture 04 — Probabilistic models and VAEs
subtitle: The deck in slide order: every keyword where the slides introduce it, with its page.
win: You can explain the 31 keywords, derive the ELBO from the KL to the true posterior, compute the Gaussian KL and a reparameterised sample by hand, and say why a plain autoencoder cannot generate and a VAE can.
out: lectures/04-vaes.html
---

## 1. Autoencoders, and why they cannot generate

### 1.1 Notation (L04 p.6)

**notation: φ, θ, z, x′** (encoder / decoder symbols): <code>𝒟 = {x₁, …, x<sub>N</sub>}</code> is the dataset of <code>N</code> faces; one face <code>x ∈ ℝ<sup>D</sup></code> has <code>D = 64·64·3 = 12,288</code> pixel values. <code>z ∈ ℝ<sup>J</sup></code> is the latent code in the bottleneck, <code>J ≪ D</code>. Encoder <code>g<sub>φ</sub></code>, decoder <code>f<sub>θ</sub></code>. <code>p(z) = N(0, I)</code> is the prior; <code>p<sub>θ</sub>(x &#124; z)</code> is the likelihood (probabilistic decoder); <code>q<sub>φ</sub>(z &#124; x)</code> is the estimated posterior (probabilistic encoder). “φ always belongs to the encoder, θ to the decoder; q is the guess, p is the model.” <span class="cite">L04 p.6</span>

*Why it matters:* Read every formula in the lecture through this table: φ = encoder, θ = decoder, q = guess, p = model.

### 1.2 The autoencoder (L04 p.7)

```figure
Autoencoder: a bottleneck code z, trained to reconstruct x [[p.7]]
flowchart LR
  X["x, e.g. D = 12,288"] --> E["encoder g_φ"] --> Z["z, e.g. J = 128"] --> Dd["decoder f_θ"] --> XP["x′"]
  XP -.->|"loss ‖x − x′‖²"| X
```

**autoencoder** (bottleneck): <code>z = g<sub>φ</sub>(x)</code>, <code>x′ = f<sub>θ</sub>(z)</code>, loss <code>L<sub>AE</sub> = (1/N) Σ<sub>i</sub> ‖x<sub>i</sub> − f<sub>θ</sub>(g<sub>φ</sub>(x<sub>i</sub>))‖²</code>. Bottleneck: <code>z</code> is much smaller than <code>x</code>, e.g. <code>D = 12,288 → J = 128</code> for a face. Encoder and decoder are trained jointly to reconstruct the input. Use: compression, features, denoising. “Autoencoder = compress, then reconstruct: the bottleneck keeps only what is needed to rebuild the image.” <span class="cite">L04 p.7</span>

*Why it matters:* It is term 1 of the VAE loss later: the ELBO's reconstruction term is the autoencoder loss <span class="cite">p.32</span>.

### 1.3 Denoising autoencoder (L04 p.8)

**denoising autoencoder** (Vincent et al., 2008): Corrupt the input, <code>x̃ ~ M<sub>D</sub>(x̃ &#124; x)</code> (mask a fraction of the inputs to zero, or add Gaussian noise), and reconstruct the <strong>clean</strong> <code>x</code>: <code>L<sub>DAE</sub> = (1/N) Σ<sub>i</sub> ‖x<sub>i</sub> − f<sub>θ</sub>(g<sub>φ</sub>(x̃<sub>i</sub>))‖²</code>. Copying the input is no longer possible. Result: robust features that capture the structure of the data, less overfitting. <span class="cite">L04 p.8</span>

*Why it matters:* It is a better feature learner, but still no generator: takeaway 1 says “neither is trained for reliable sampling from a prior” <span class="cite">p.53</span>.

### 1.4 Why an autoencoder cannot generate (L04 p.9)

**why an autoencoder cannot generate** (prior · points with gaps): Codes of training images are isolated points; “the space in between was never trained, and there is no prior to sample from.” A random <code>z</code> decodes to garbage. Code set: the AE maps the data to the finite set <code>{g<sub>φ</sub>(x₁), …, g<sub>φ</sub>(x<sub>N</sub>)}</code>; <code>f<sub>θ</sub></code> is only trained on these points. <strong>Prior</strong>: a distribution <code>p(z)</code> over the latent space from which codes are sampled; in a VAE <code>p(z) = N(0, I)</code>. VAE: each image becomes a distribution <code>q<sub>φ</sub>(z &#124; x)</code>, pulled towards the prior, so neighbouring codes overlap. <span class="cite">L04 p.9</span>

*Why it matters:* This is the quiz answer B <span class="cite">p.46</span>. The whole VAE construction below exists to close these gaps.

## 2. The VAE idea: latent variables, likelihood, posterior

### 2.1 From a fixed code to a distribution: bayes' rule (L04 p.11)

**prior, likelihood, posterior, evidence** (Bayes' rule): Four distributions. Prior <code>p(z) = N(0, I)</code>: codes before seeing any face. Likelihood <code>p<sub>θ</sub>(x &#124; z)</code>: how a code becomes a face, the <strong>decoder</strong>. Posterior <code>p<sub>θ</sub>(z &#124; x)</code>: which codes explain a face, the <strong>encoder</strong>. Evidence <code>p<sub>θ</sub>(x)</code> (marginal likelihood): how probable is the observed image overall. “Posterior = likelihood × prior / evidence”: <code>p<sub>θ</sub>(z &#124; x) = p<sub>θ</sub>(x &#124; z) p(z) / p<sub>θ</sub>(x)</code>. The AE maps <code>x</code> to one code; the VAE maps <code>x</code> to a distribution over codes. <span class="cite">L04 p.11</span>

*Why it matters:* Memorise the pairing: likelihood ↔ decoder, posterior ↔ encoder. It is the key to reading the network off the maths.

### 2.2 How the model generates data (L04 p.12)

```figure
How the latent variable model generates data (ancestral sampling) [[p.12]]
flowchart LR
  P["prior p(z)"] -->|"1: z_i ~ p(z)"| Z["code z_i"] -->|"2: x_i ~ p_θ*(x | z = z_i)"| X["image x_i"]
```

**latent variable model and generation** (ancestral sampling): Two steps, with the true parameters <code>θ&#42;</code>: 1 <code>z<sub>i</sub> ~ p(z)</code>, 2 <code>x<sub>i</sub> ~ p<sub>θ&#42;</sub>(x &#124; z = z<sub>i</sub>)</code>. Latent variable: an unobserved <code>z</code> with a simple prior. Latent variable model: <code>p<sub>θ</sub>(x, z) = p<sub>θ</sub>(x &#124; z) p(z)</code>, “first the code, then the image”. Why it helps: few factors (pose, identity, expression, light) give a short code; a Gaussian <code>z</code> through a deep decoder gives a complex <code>p<sub>θ</sub>(x)</code>; generating is easy: sample <code>z</code>, decode. <span class="cite">L04 p.12</span>

*Why it matters:* Generation needs only the decoder and the prior <span class="cite">p.42</span>.

### 2.3 Likelihood: how well does θ explain the data? (L04 p.13)

**likelihood and maximum likelihood** (L(θ) = Π p(x<sub>i</sub>)): <code>L(θ) = p<sub>θ</sub>(x₁) · p<sub>θ</sub>(x₂) · … · p<sub>θ</sub>(x<sub>N</sub>)</code>: how probable are our training images under <code>θ</code>. Maximum likelihood: <code>θ&#42; = argmax<sub>θ</sub> L(θ)</code>. Example: 5 faces, 3 smile, model “smiles with probability θ”: <code>L(θ) = θ³(1−θ)²</code>; <code>L(0.5) = 0.031</code>, <code>L(0.6) = 0.035</code> (largest), <code>L(0.9) = 0.007</code>; <code>θ&#42; = 0.6 = 3/5</code>, the fraction of smiling faces. <span class="cite">L04 p.13</span>

*Why it matters:* A VAE is trained to be “approximately maximum likelihood” <span class="cite">p.19</span>.

### 2.4 From product to sum: maximum log-likelihood (L04 p.14)

**log-likelihood and NLL** (product → sum): <code>log(a·b) = log a + log b</code>, so <code>argmax Π<sub>i</sub> p<sub>θ</sub>(x<sub>i</sub>) = argmax Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>)</code>. Why take the log: 1 same answer (log only grows); 2 works on a computer (a product of 1,000 small numbers becomes 0, a sum of logs does not); 3 a loss to minimise: <code>L<sub>NLL</sub>(θ) = −Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>)</code>. Smile example: <code>log L = 3 log θ + 2 log(1−θ)</code>, same peak <code>θ&#42; = 0.6</code>. <span class="cite">L04 p.14</span>

*Why it matters:* “Max likelihood = max log-likelihood = min NLL: same θ&#42;, but a sum instead of a product.”

### 2.5 Product rule and sum rule (L04 p.15)

**product rule and sum rule** (generate vs score): Product rule <code>p(z, x) = p(x &#124; z) p(z)</code> = <strong>generate</strong>: follow one path and multiply (<code>0.3 · 0.9 = 0.27</code>). Sum rule <code>p(x) = Σ<sub>z</sub> p(x &#124; z) p(z)</code> = <strong>score an image</strong>: <code>z</code> is unknown, so add all paths that end in <code>x</code> (<code>0.27 + 0.14 = 0.41</code>). For continuous <code>z</code> the sum is an integral. In the VAE: generating is the product rule, the likelihood <code>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz</code> is the sum rule. <span class="cite">L04 p.15</span>

*Why it matters:* Explains why generating is easy but evaluating the likelihood is hard.

### 2.6 The likelihood of a face is an integral (L04 p.16)

**marginal likelihood is intractable** (evidence p<sub>θ</sub>(x)): <code>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz</code>, the probability of <code>x</code> averaged over all codes. “No formula: the decoder is a deep network.” Sampling <code>z</code> from the prior fails: almost every random <code>z</code> explains this face badly, so naive Monte Carlo needs far too many samples. “We cannot even evaluate the likelihood we want to maximise.” <span class="cite">L04 p.16</span>

*Why it matters:* This is the problem the ELBO solves.

### 2.7 Which codes explain this face? the posterior (L04 p.17)

**the posterior and Bayes' rule** (p(z &#124; x)): <code>p<sub>θ</sub>(z &#124; x) = p<sub>θ</sub>(x &#124; z) p(z) / p<sub>θ</sub>(x)</code>: the distribution of the code after seeing the image. Evidence = normalising constant. Small example, corners up, smiling? Prior <code>p(smile) = 0.3</code>, <code>p(up &#124; smile) = 0.9</code>, <code>p(up &#124; no) = 0.2</code>, evidence <code>p(up) = 0.27 + 0.14 = 0.41</code>, posterior <code>p(smile &#124; up) = 0.27/0.41 = 0.66</code>. “The posterior points to the right codes, but it needs p<sub>θ</sub>(x) too: still intractable.” <span class="cite">L04 p.17</span>

*Why it matters:* The true posterior needs the evidence, so we cannot use it directly: next keyword.

### 2.8 The way out: an encoder guesses the posterior (L04 p.18)

**variational inference and amortised inference** (the encoder guesses the posterior): <code>q<sub>φ</sub>(z &#124; x) = N(μ<sub>φ</sub>(x), diag σ<sub>φ</sub>²(x)) ≈ p<sub>θ</sub>(z &#124; x)</code>. Variational inference: approximate an intractable posterior by the closest member of a simple family. The encoder outputs a distribution (<code>μ</code> and <code>σ</code> per latent dimension) instead of one code. Amortised inference: one encoder <code>x ↦ (μ<sub>φ</sub>(x), σ<sub>φ</sub>(x))</code> for all images, instead of separate parameters per image: one forward pass, no per-image optimisation. <span class="cite">L04 p.18</span>

*Why it matters:* “The autoencoder returns, now probabilistic.”

### 2.9 The VAE as a graphical model (L04 p.19)

```figure
The VAE as a graphical model: solid = generative model, dashed = inference model [[p.19]]
flowchart LR
  Z(("z")) -->|"p_θ(x | z): decoder"| X(("x"))
  X -.->|"q_φ(z | x): encoder"| Z
```

**the VAE as a graphical model** (auto-encoding variational Bayes): Solid arrows: the generative model <code>p(z) p<sub>θ</sub>(x &#124; z)</code> (parameters θ, decoder). Dashed arrows: the inference model <code>q<sub>φ</sub>(z &#124; x)</code> (parameters φ, encoder) approximating the intractable posterior. The objective is a lower bound of <code>log p<sub>θ</sub>(x)</code>, optimised jointly w.r.t. φ and θ: approximately maximum likelihood. Simple SGD on mini-batches with samples from the approximate posterior. Bonus: it minimises <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>, cheap approximate inference for new data. Plate: variables in the box repeat for <code>N</code> i.i.d. data points. <span class="cite">L04 p.19</span>

*Why it matters:* Two networks, one objective, trained together.

## 3. The ELBO: KL divergence and the derivation

### 3.1 How the pieces connect (L04 p.21)

**how the pieces connect** (goal → problem → need → guess → measure → result): 1 Goal: maximise <code>log p<sub>θ</sub>(x)</code>. 2 Problem: <code>p<sub>θ</sub>(x)</code> is an integral with no formula. 3 Need: the posterior needs <code>p<sub>θ</sub>(x)</code> too. 4 Guess: encoder <code>q<sub>φ</sub>(z &#124; x) ≈ p<sub>θ</sub>(z &#124; x)</code>. 5 Measure: <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>. 6 Result: <code>log p<sub>θ</sub>(x) = ELBO + KL ≥ ELBO</code>. Therefore: maximise the ELBO over θ (decoder) and φ (encoder) = train a VAE. “Each step is forced by the previous one.” <span class="cite">L04 p.21</span>

*Why it matters:* A story you can retell in the exam in six lines.

### 3.2 Kullback-leibler (KL) divergence: how far is a guess from the truth? (L04 p.22)

**KL divergence** (Kullback–Leibler): <code>D<sub>KL</sub>(q ‖ p) = ∫ q(z) log &#91;q(z)/p(z)&#93; dz = E<sub>q</sub>&#91;log q(z) − log p(z)&#93;</code>; discrete: <code>Σ<sub>z</sub> q(z) log &#91;q(z)/p(z)&#93;</code>. <strong>≥ 0, and = 0 only if q = p</strong> (Gibbs' inequality). Not symmetric: <code>q = (0.5, 0.5)</code>, <code>p = (0.9, 0.1)</code> gives <code>D<sub>KL</sub>(q‖p) = 0.51</code>, <code>D<sub>KL</sub>(p‖q) = 0.37</code>. “Asymmetric divergence (not a distance).” In the VAE the term <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ N(0, I))</code> pulls every code distribution towards the prior: centred (<code>μ → 0</code>), not a point (<code>σ → 1</code>). <span class="cite">L04 pp.22–23, 52</span>

*Why it matters:* Used twice: KL to the true posterior (the gap) and KL to the prior (the regulariser).

### 3.3 Deriving the ELBO, step by step (L04 p.24)

**deriving the ELBO** (step by step): Start from <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x)) = ∫ q log &#91;q / p<sub>θ</sub>(z &#124; x)&#93; dz</code>. Insert <code>p(z &#124; x) = p(z, x)/p(x)</code>: <code>= ∫ q log &#91;q p<sub>θ</sub>(x) / p<sub>θ</sub>(z, x)&#93; dz</code>. Split the log; because <code>∫ q dz = 1</code> the <code>log p<sub>θ</sub>(x)</code> term comes out: <code>= log p<sub>θ</sub>(x) + ∫ q log &#91;q / p<sub>θ</sub>(z, x)&#93; dz</code>. Insert <code>p(z, x) = p(x &#124; z) p(z)</code> and split the log: <code>= log p<sub>θ</sub>(x) + D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z)) − E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93;</code>. “Everything on the right is computable, except log p<sub>θ</sub>(x).” <span class="cite">L04 pp.24–30</span>

*Why it matters:* Highest exam value of the lecture. Learn the five moves: posterior = joint / evidence, ∫ q = 1, joint = likelihood × prior, split the log, KL definition.

### 3.4 The VAE loss and the lower bound (L04 p.31)

**ELBO and the VAE loss** (evidence lower bound): Rearrange: <code>log p<sub>θ</sub>(x) − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x)) = E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. Left = what we want (<code>log p<sub>θ</sub>(x)</code> up, KL to the posterior down); right = what we can compute (reconstruction, and a KL that is closed form for Gaussians). <code>ℒ(θ, φ; x) = −L<sub>VAE</sub> ≤ log p<sub>θ</sub>(x)</code>, with <code>L<sub>VAE</sub>(θ, φ) = −E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; + D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. Training: <code>θ&#42;, φ&#42; = argmin L<sub>VAE</sub></code>. <span class="cite">L04 p.31</span>

*Why it matters:* “Minimising the VAE loss maximises the ELBO, a lower bound on the log-likelihood of the data.”

### 3.5 From the ELBO to the VAE, term by term (L04 p.32)

**ELBO term by term** (reconstruction + KL regulariser): <code>ℒ = E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. Term 1: reconstruction; <code>log p<sub>θ</sub>(x &#124; z)</code> scores the decoding against the same <code>x</code> (auto-encoding). Term 2: KL regulariser, from <code>μ, σ</code> in closed form. The network is read off the ELBO: <code>q<sub>φ</sub>(z &#124; x)</code> → encoder, <code>p<sub>θ</sub>(x &#124; z)</code> → decoder, <code>p(z)</code> → prior. Max over φ trains the encoder, max over θ trains the decoder; one objective, SGD. “Term 1 = autoencoder loss of Part 1; term 2 fills its gaps.” <span class="cite">L04 p.32</span>

*Why it matters:* Term 2 is what turns an autoencoder into a generator.

### 3.6 Maximising the ELBO (L04 p.33)

**maximising the ELBO: the bound gap** (two effects at once): Decoder θ: <code>ELBO ≤ log p<sub>θ</sub>(x)</code>, so raising the ELBO raises the likelihood. Encoder φ: the gap <code>log p<sub>θ</sub>(x) − ℒ = D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x)) ≥ 0</code>; raising the ELBO closes it, a better guess. Price: we optimise a bound; its maximiser can differ from the true <code>θ&#42;</code>. Objective: maximise <code>Σ<sub>i</sub> ℒ(θ, φ; x<sub>i</sub>)</code> jointly. <span class="cite">L04 p.33</span>

*Why it matters:* Gap = 0 exactly when q equals the true posterior (KL = 0 only if q = p).

## 4. The reparameterisation trick and the Gaussian VAE

### 4.1 Kullback-leibler (KL) divergence: how far is a guess from the truth? (L04 p.22)

**closed-form KL for Gaussians** (no sampling needed): <code>D<sub>KL</sub>(N(μ, diag σ²) ‖ N(0, I)) = ½ Σ<sub>j</sub> (μ<sub>j</sub>² + σ<sub>j</sub>² − log σ<sub>j</sub>² − 1)</code>. <code>μ²</code>: codes with mean far from 0 cost, pulled to the centre. <code>σ² − log σ² − 1</code>: 0 at <code>σ = 1</code>, so codes may not become points. “No sampling needed: exact, from μ and σ.” Example <code>μ = (0.5, −1), σ = (1, 0.5)</code>: dim 1: <code>½(0.25 + 1 − 0 − 1) = 0.125</code>; dim 2: <code>½(1 + 0.25 + 1.386 − 1) = 0.818</code>; KL = 0.943. For diagonal q the KL is a sum over the J latent dimensions. In 1-D: <code>N(1,1)</code>: 0.50, <code>N(0, 0.5²)</code>: 0.32, <code>N(2, 0.5²)</code>: 2.32. <span class="cite">L04 pp.22, 38</span>

*Why it matters:* A guaranteed exam calculation: plug μ and σ into the formula and sum over dimensions.

### 4.2 Analysing the ELBO gradient (L04 p.35)

**gradient of the ELBO: decoder easy, encoder hard** (score-function estimator): Decoder θ: easy. <code>q<sub>φ</sub></code> does not depend on θ, so the gradient moves inside the expectation, <code>∇<sub>θ</sub> E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; = E<sub>q</sub>&#91;∇<sub>θ</sub> log p<sub>θ</sub>(x &#124; z)&#93;</code>: sample <code>z ~ q<sub>φ</sub>(z &#124; x)</code>, then ordinary backprop. Encoder φ: hard. The distribution we average over depends on φ: <code>∇<sub>φ</sub> E<sub>q</sub>&#91;f(z)&#93; ≠ E<sub>q</sub>&#91;∇<sub>φ</sub> f(z)&#93;</code>; a drawn sample is just a number, with no backprop path to φ. The score-function estimator works but is unbiased with high variance (very noisy). <span class="cite">L04 p.35</span>

*Why it matters:* This is why a trick is needed at all.

### 4.3 The reparameterization trick (L04 p.36)

**reparameterisation trick** (z = μ + σ ⊙ ε): Move the randomness out: draw <code>ε ~ N(0, I)</code> as an extra input, like the data (it does not depend on the encoder). Build <code>z</code> deterministically: <code>z = μ + σ ⊙ ε</code>, a shift and a scale, <code>∂z/∂μ = 1</code>, <code>∂z/∂σ = ε</code>, same distribution as before. Example: <code>μ = 0.5, σ = 1, ε = 0.3</code> → <code>z = 0.8</code>; same ε and <code>μ = 0.6</code> → <code>z = 0.9</code>: z follows μ smoothly. General form <code>z = 𝒯<sub>φ</sub>(x, ε)</code> with noise independent of φ; ⊙ is the element-wise product. <span class="cite">L04 p.36</span>

*Why it matters:* “Randomness becomes an input.” Quiz answer C <span class="cite">p.47</span>.

### 4.4 The VAE with a gaussian assumption (L04 p.37)

```figure
One forward pass of the Gaussian VAE with the reparameterisation trick [[pp.36–37]]
flowchart LR
  X["x"] --> ENC["encoder q_φ"] --> MU["μ, σ"]
  EPS["ε ~ N(0, I): an extra input"] --> REP
  MU --> REP["z = μ + σ ⊙ ε"] --> DEC["decoder f_θ"] --> XP["x′"]
  XP --> L["loss = reconstruction + KL(q_φ(z | x) ‖ N(0, I))"]
  MU --> L
```

**the Gaussian VAE** (diagonal Gaussian encoder): Encoder: <code>q<sub>φ</sub>(z &#124; x) = N(z; μ, σ²I)</code>, with <code>μ</code> and <code>σ</code> from a network. Sample: <code>z = μ + σ ⊙ ε</code>, <code>ε ~ N(0, I)</code>. Decoder: <code>p<sub>θ</sub>(x &#124; z)</code> with mean <code>f<sub>θ</sub>(z)</code> → <code>x′</code>. Loss: reconstruction of <code>x</code> + <code>D<sub>KL</sub></code> to <code>N(0, I)</code>. “Gaussian VAE: encode to (μ, σ), sample z = μ + σ ⊙ ε, decode; loss = reconstruction + KL.” <span class="cite">L04 p.37</span>

*Why it matters:* One forward pass: encode, sample, decode.

## 5. The VAE in practice: training, generation, balance, uses

### 5.1 VAE architecture (L04 p.40)

**VAE architecture** (μ and log σ² heads): Encoder <code>g<sub>φ</sub>(x)</code>: CNN → two heads <code>μ</code> and <code>log σ²</code>, <code>J</code> values each. Sampling <code>z = μ + σ ⊙ ε</code>. Decoder <code>f<sub>θ</sub>(z)</code>: parameters of <code>p<sub>θ</sub>(x &#124; z)</code>: means (Gaussian) or sigmoid probabilities (Bernoulli). Loss: reconstruction <code>−log p<sub>θ</sub>(x &#124; z)</code> + <code>D<sub>KL</sub></code> from <code>μ, σ</code> in closed form. <code>σ = exp(½ log σ²) &gt; 0</code>. <span class="cite">L04 p.40</span>

*Why it matters:* The encoder predicts log σ² so that σ = exp(½ log σ²) is always positive.

### 5.2 Training a VAE: the loop (L04 p.41)

```figure
Training a VAE: one mini-batch [[p.41]]
flowchart LR
  A["mu, logvar = encoder(x)"] --> B["eps = randn_like(mu)"] --> C["z = mu + exp(0.5·logvar)·eps"] --> D["x_hat = decoder(z)"] --> E["rec + β·kl, gradient step"]
```

**training loop (AEVB)** (mini-batch, one ε per image): Per mini-batch: <code>mu, logvar = encoder(x)</code>; <code>eps = torch.randn&#95;like(mu)</code>; <code>z = mu + torch.exp(0.5&#42;logvar)&#42;eps</code>; <code>x&#95;hat = decoder(z)</code>; <code>rec</code> = squared error summed over pixels, mean over the batch; <code>kl = 0.5&#42;(mu&#42;&#42;2 + logvar.exp() - logvar - 1).sum(1).mean()</code>; <code>loss = rec + beta&#42;kl</code>; <code>zero&#95;grad, backward, step</code>. AEVB: mini-batch of <code>M</code> images, e.g. <code>M = 100</code>; one sample ε per image (<code>L = 1</code>) is enough for large M. Doubly stochastic: random mini-batch and random ε, still unbiased. One objective, encoder and decoder trained jointly by SGD / Adam. <span class="cite">L04 p.41</span>

*Why it matters:* The slide code is exactly the maths: reparameterisation line, closed-form KL line, weighted loss. See the code questions below.

### 5.3 Generation after training (L04 p.42)

**generation after training** (ancestral sampling · temperature): <code>z ~ p(z) = N(0, I)</code> → decoder <code>f<sub>θ</sub>(z)</code> → new face. No input image, no encoder. Two uses of a trained VAE: reconstruct (encode a real face → z → decode) and generate (z from the prior → decode). “Works because the KL kept all training codes where N(0, I) samples.” Ancestral sampling: draw <code>z ~ p(z)</code>, then <code>x ~ p<sub>θ</sub>(x &#124; z)</code> (or take its mean). Sampling temperature: <code>z ~ N(0, τ²I)</code>; <code>τ &lt; 1</code> trades diversity for sample quality. <span class="cite">L04 p.42</span>

*Why it matters:* “The encoder is only needed for training and for editing real faces.”

### 5.4 What the KL does to the latent space (L04 p.43)

**what the KL does to the latent space** (overlap · holes closed): Codes of test digits fill the prior region N(0, 1), and points between codes decode to plausible images. “The KL term closes the gaps of Part 1: random and in-between codes decode to plausible images.” <span class="cite">L04 p.43</span>

*Why it matters:* This is the answer to the gaps problem of the autoencoder <span class="cite">p.9</span>.

### 5.5 Autoencoder vs. VAE (L04 p.44)

**autoencoder vs VAE** (comparison table): Encoder output: AE one latent point <code>z</code>; VAE distribution parameters <code>μ, σ</code>. Latent space: AE not necessarily structured; VAE regularised towards <code>N(0, I)</code>. Objective: AE reconstruction; VAE reconstruction + KL (= −ELBO). Generation by sampling: AE not reliable; VAE core capability. Interpolation: AE not guaranteed meaningful; VAE encouraged by the KL regularisation. <span class="cite">L04 p.44</span>

*Why it matters:* A classic table question: learn all five rows.

### 5.6 Balance of losses (L04 p.45)

**balance of losses: β and posterior collapse** (KL annealing · free bits): <code>L = −E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; + β · D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. KL too weak (<code>β → 0</code>): codes spread out like a plain AE; sharp reconstructions but holes in the latent space, bad samples. Balanced (<code>β = 1</code>): the ELBO itself; smooth latent space and reasonable reconstructions. KL too strong (<code>β ≫ 1</code>): <code>q<sub>φ</sub>(z &#124; x) ≈ p(z)</code> for every image, the code is ignored: <strong>posterior collapse</strong>, blurry, average faces (KL ≈ 0, decoder ignores z). Tips: KL annealing (β from 0 to 1 during training); free bits (no KL penalty below a minimum per dimension); learn σ² of the Gaussian decoder instead of tuning β. β (or the decoder σ²) sets the balance. <span class="cite">L04 p.45</span>

*Why it matters:* “Reconstruction pulls codes apart, KL pulls them together: too little KL = holes, too much = collapse.”

### 5.7 Latent space interpolation (L04 p.49)

**latent interpolation and morphing attacks** (z(α)): <code>z(α) = (1 − α) μ<sub>A</sub> + α μ<sub>B</sub></code>, <code>α ∈ &#91;0, 1&#93;</code>, with <code>μ<sub>A</sub> = μ<sub>φ</sub>(x<sub>A</sub>)</code>; decode each <code>z(α)</code>. Why it works: the KL makes neighbouring codes overlap, so every point on the line decodes to a plausible face. Why it matters: editing and data augmentation, but also <strong>morphing attacks</strong>: an image a face recogniser accepts as both identity A and identity B; a face at <code>α = 0.5</code> can match both (Exercise 4.4). <span class="cite">L04 p.49</span>

*Why it matters:* Links to the face-recognition lectures: a smooth latent space is also a risk for recognisers.

### 5.8 VAES today (L04 p.50)

**VAEs today** (latent diffusion · VQ-VAE): Stable Diffusion encodes 512 × 512 × 3 images into 64 × 64 × 4 latents with a VAE-style autoencoder (tiny KL weight); the diffusion model then works in that compressed latent space (Lecture 6). Latent diffusion: a diffusion model trained on the codes <code>z = g<sub>φ</sub>(x)</code> of a pretrained autoencoder. The discrete alternative is VQ-VAE. Putting it together: how is a face made? <code>p<sub>θ</sub>(x, z) = p(z) p<sub>θ</sub>(x &#124; z)</code> (decoder); which code explains a face? <code>q<sub>φ</sub>(z &#124; x)</code> (encoder); how do we train? <code>L = −E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; + D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code> with <code>z = μ + σ ⊙ ε</code>; how do we generate? <code>z ~ N(0, I), x = f<sub>θ</sub>(z)</code> (decoder only). <span class="cite">L04 pp.50–51</span>

*Why it matters:* Next lectures: GANs (lecture 5), diffusion in a VAE latent space (lecture 6) <span class="cite">p.51</span>.

## 6. Numbers to memorise

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>One face</td><td>x ∈ ℝ<sup>D</sup>, D = 64·64·3 = 12,288 pixel values</td><td>6</td></tr>
<tr><td>Latent code</td><td>z ∈ ℝ<sup>J</sup>, J ≪ D; example J = 128 for a face (96× smaller)</td><td>6–7</td></tr>
<tr><td>Autoencoder</td><td>z = g<sub>φ</sub>(x), x′ = f<sub>θ</sub>(z); L<sub>AE</sub> = (1/N) Σ<sub>i</sub> ‖x<sub>i</sub> − f<sub>θ</sub>(g<sub>φ</sub>(x<sub>i</sub>))‖²</td><td>7</td></tr>
<tr><td>Denoising autoencoder</td><td>x̃ ~ M<sub>D</sub>(x̃ | x); L<sub>DAE</sub> = (1/N) Σ<sub>i</sub> ‖x<sub>i</sub> − f<sub>θ</sub>(g<sub>φ</sub>(x̃<sub>i</sub>))‖²</td><td>8</td></tr>
<tr><td>Prior</td><td>p(z) = N(0, I)</td><td>6, 9, 11</td></tr>
<tr><td>Bayes' rule</td><td>p<sub>θ</sub>(z | x) = p<sub>θ</sub>(x | z) p(z) / p<sub>θ</sub>(x): posterior = likelihood × prior / evidence</td><td>11, 17</td></tr>
<tr><td>Generative process</td><td>1 z<sub>i</sub> ~ p(z)  2 x<sub>i</sub> ~ p<sub>θ*</sub>(x | z = z<sub>i</sub>); p<sub>θ</sub>(x, z) = p<sub>θ</sub>(x | z) p(z)</td><td>12</td></tr>
<tr><td>Likelihood</td><td>L(θ) = p<sub>θ</sub>(x<sub>1</sub>) · … · p<sub>θ</sub>(x<sub>N</sub>); θ* = argmax L(θ)</td><td>13</td></tr>
<tr><td>Smile example (3 of 5 faces smile)</td><td>L(0.5) = 0.031 · L(0.6) = 0.035 (largest) · L(0.9) = 0.007; θ* = 3/5 = 0.6</td><td>13</td></tr>
<tr><td>Log-likelihood and NLL</td><td>log L = Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>); L<sub>NLL</sub> = −Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>)</td><td>14</td></tr>
<tr><td>Product rule / sum rule</td><td>p(z, x) = p(x | z) p(z)  ·  p(x) = Σ<sub>z</sub> p(x | z) p(z)</td><td>15</td></tr>
<tr><td>Smile tree example</td><td>0.3·0.9 = 0.27; 0.7·0.2 = 0.14; p(up) = 0.41; p(smile | up) = 0.27/0.41 = 0.66</td><td>15, 17</td></tr>
<tr><td>Marginal likelihood (evidence)</td><td>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x | z) p(z) dz: intractable</td><td>16</td></tr>
<tr><td>Variational posterior</td><td>q<sub>φ</sub>(z | x) = N(μ<sub>φ</sub>(x), diag σ<sub>φ</sub>²(x)) ≈ p<sub>θ</sub>(z | x)</td><td>18</td></tr>
<tr><td>KL divergence</td><td>D<sub>KL</sub>(q ‖ p) = E<sub>q</sub>[log q(z) − log p(z)] ≥ 0, = 0 only if q = p; not symmetric</td><td>22–23</td></tr>
<tr><td>KL asymmetry example</td><td>q = (0.5, 0.5), p = (0.9, 0.1): D<sub>KL</sub>(q‖p) = 0.51, D<sub>KL</sub>(p‖q) = 0.37</td><td>23</td></tr>
<tr><td>Core identity (derivation)</td><td>D<sub>KL</sub>(q<sub>φ</sub>(z | x) ‖ p<sub>θ</sub>(z | x)) = log p<sub>θ</sub>(x) + D<sub>KL</sub>(q<sub>φ</sub>(z | x) ‖ p(z)) − E<sub>q</sub>[log p<sub>θ</sub>(x | z)]</td><td>24–30</td></tr>
<tr><td>ELBO</td><td>ℒ(θ, φ; x) = E<sub>q</sub>[log p<sub>θ</sub>(x | z)] − D<sub>KL</sub>(q<sub>φ</sub>(z | x) ‖ p(z)) = log p<sub>θ</sub>(x) − D<sub>KL</sub>(q<sub>φ</sub>(z | x) ‖ p<sub>θ</sub>(z | x)) ≤ log p<sub>θ</sub>(x)</td><td>31–32</td></tr>
<tr><td>VAE loss</td><td>L<sub>VAE</sub> = −ℒ = −E<sub>q</sub>[log p<sub>θ</sub>(x | z)] + D<sub>KL</sub>(q<sub>φ</sub>(z | x) ‖ p(z))</td><td>31</td></tr>
<tr><td>Bound gap</td><td>log p<sub>θ</sub>(x) − ℒ = D<sub>KL</sub>(q<sub>φ</sub>(z | x) ‖ p<sub>θ</sub>(z | x)) ≥ 0</td><td>33</td></tr>
<tr><td>Reparameterisation</td><td>z = μ + σ ⊙ ε, ε ~ N(0, I); ∂z/∂μ = 1, ∂z/∂σ = ε</td><td>36</td></tr>
<tr><td>Reparameterisation example</td><td>μ = 0.5, σ = 1, ε = 0.3 → z = 0.8; μ = 0.6 → z = 0.9</td><td>36</td></tr>
<tr><td>Gaussian KL (1-D)</td><td>D<sub>KL</sub>(N(μ, σ²) ‖ N(0, 1)) = ½(μ² + σ² − log σ² − 1)</td><td>22, 38</td></tr>
<tr><td>Gaussian KL (J dims)</td><td>½ Σ<sub>j</sub> (μ<sub>j</sub>² + σ<sub>j</sub>² − log σ<sub>j</sub>² − 1)</td><td>38</td></tr>
<tr><td>KL values for 1-D q</td><td>N(1, 1): 0.50 · N(0, 0.5²): 0.32 · N(2, 0.5²): 2.32</td><td>22</td></tr>
<tr><td>KL example</td><td>μ = (0.5, −1), σ = (1, 0.5): 0.125 + 0.818 = 0.943</td><td>38</td></tr>
<tr><td>Encoder heads</td><td>μ<sub>φ</sub>(x) ∈ ℝ<sup>J</sup> and log σ<sub>φ</sub>²(x) ∈ ℝ<sup>J</sup>; σ = exp(½ log σ²)</td><td>40</td></tr>
<tr><td>Mini-batch</td><td>e.g. M = 100 images, one sample ε per image (L = 1)</td><td>41</td></tr>
<tr><td>Weighted loss</td><td>L = −E<sub>q</sub>[log p<sub>θ</sub>(x | z)] + β · D<sub>KL</sub>; β = 1 is the ELBO</td><td>45</td></tr>
<tr><td>Interpolation</td><td>z(α) = (1 − α) μ<sub>A</sub> + α μ<sub>B</sub>, α = 0, 0.25, 0.5, 0.75, 1</td><td>49</td></tr>
<tr><td>Stable Diffusion autoencoder</td><td>512 × 512 × 3 image → 64 × 64 × 4 latent</td><td>50</td></tr>
</table></div>

## 7. Exercises

Answer before you open the lesson; bring your answers to the chat.

```exam
[easy] <strong>Explain.</strong> Why can a plain autoencoder not generate new faces, and how does a VAE fix this <span class="cite">L04 pp.7, 9, 43</span>?
[easy] <strong>Name.</strong> The four distributions of the VAE (prior, likelihood, posterior, evidence), say which network each corresponds to, and write Bayes' rule <span class="cite">L04 p.11</span>.
[hard] <strong>Analyse.</strong> The training loop line by line: where do the reparameterisation, the closed-form KL and the weight β appear, what do M and L mean, and what is “doubly stochastic” <span class="cite">L04 p.41</span>?
[hard] <strong>Calculate and discuss.</strong> Compute <code>D<sub>KL</sub>(q ‖ p)</code> and <code>D<sub>KL</sub>(p ‖ q)</code> for two discrete distributions of your choice. Why is the KL not a distance, and which direction appears in the VAE loss and in the bound gap <span class="cite">L04 pp.22–23, 31, 33</span>?
```

## 8. Quick check

```mcq
Q: [easy] Why does decoding a random code usually fail for a plain autoencoder?
- The decoder has too few layers to draw a face
- Training codes are isolated points and no prior exists to sample from
- The encoder is not trained together with the decoder
A: 2
Why: An autoencoder only learns isolated codes; the space in between was never trained <span class="cite">L04 pp.9, 46</span>.

Q: [hard] What does a denoising autoencoder change compared with a plain autoencoder, and what does it not fix?
- It reconstructs the corrupted input, so copying is still possible
- It adds a KL term that pulls the codes towards N(0, I)
- It rebuilds the clean x from a corrupted x̃, but gives no prior to sample from
A: 3
Why: Target = clean x, so copying is impossible and features are robust <span class="cite">L04 p.8</span>. It adds no prior, so sampling is still unreliable <span class="cite">p.53</span>.

Q: [easy] Which statement about the autoencoder's bottleneck matches the slides?
- z has more entries than x, so nothing can be lost
- z has the same size as x, so the decoder can copy it
- z is much smaller than x, e.g. 12,288 values down to 128 for a face
A: 3
Why: J ≪ D: a face has D = 64·64·3 = 12,288 values, the code J = 128 <span class="cite">L04 pp.6–7</span>.
```

## 9. Further reading

Slides: lecture 04. Lesson <a href="../lessons/0004-l04-vaes-keywords.html">0004</a> · cheat sheet <a href="../cheat-sheets/l04-vaes.html">L04</a>.
