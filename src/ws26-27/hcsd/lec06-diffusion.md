---
kind: page
section: Lectures
course: HCSD
lecture: 06
topic: Diffusion models I: idea and applications
title: Lecture 06 — Diffusion models I: idea and applications
subtitle: The deck in slide order: every keyword where the slides introduce it, with its page.
win: You can explain the 27 keywords, write the forward closed form and the noise-prediction loss, run one sampling step and one classifier-free-guidance mix by hand, and say why latent diffusion and identity conditioning matter for synthetic face data.
out: lectures/06-diffusion.html
---

## 1. The idea and the forward process

### 1.1 Diffusion models: the big picture (L06 p.7)

**diffusion model** (destroy, repair, generate, control): “A diffusion model learns to turn random noise into an image by removing noise in many small steps.” Four ideas: <strong>1 Destroy</strong> a real image with Gaussian noise step by step (fixed, nothing learned). <strong>2 Learn to repair</strong>: one network sees a noisy image and its noise level and predicts the noise that was added. <strong>3 Generate</strong>: start from pure noise and apply the network again and again. <strong>4 Control</strong>: give the network an extra input such as a text prompt, a class or an FR embedding. <span class="cite">L06 pp.7–8</span>

*Why it matters:* Formally a latent-variable model <code>x<sub>T</sub> → x<sub>T−1</sub> → … → x₀</code> whose latents are noisy versions of the image. The third family after VAE and GAN.

### 1.2 Three ways to turn noise into data (L06 p.8)

**VAE vs GAN vs diffusion** (trade-offs): VAE: decode <code>z</code> in one step, trained with the ELBO, stable, diverse, often blurry, fast. GAN: <code>G(z)</code> in one step, trained against a discriminator (a game), sharp, mode collapse, fast. Diffusion: <code>T</code> small denoising steps, trained by predicting the added noise (regression), sharp, good diversity, <strong>slow: many steps</strong>. <span class="cite">L06 p.8</span>

*Why it matters:* Today’s promise: “stable like a VAE, sharp like a GAN” <span class="cite">p.3</span>. The price is sampling speed.

### 1.3 The idea: destroy, then learn to repair (L06 p.9)

**ᾱ<sub>t</sub> (alpha-bar)** (signal kept): <code>ᾱ<sub>t</sub> = α₁ α₂ ⋯ α<sub>t</sub></code> with <code>α<sub>t</sub> = 1 − β<sub>t</sub></code>: “the share of the original image that survives t steps”: 1 at <code>t = 0</code>, ≈ 0 at <code>t = T</code>. Slide values: <code>ᾱ<sub>t</sub> = 0.97</code> at <code>t = 50</code>. Signal kept <code>√ᾱ<sub>t</sub></code>: 0.947 (t = 100), 0.630 (300), 0.280 (500), 0.006 (1000). <span class="cite">L06 pp.9, 14–15</span>

*Why it matters:* <code>ᾱ<sub>t</sub></code> is the one number that controls the closed form, the loss and the sampling step.

### 1.4 The forward process, defined (L06 p.10)

```figure
Forward (fixed) and reverse (learned) processes [[pp.10, 17]]
flowchart LR
  X0["x₀: real face"] -->|"q: add noise"| X1["x₁"] -->|q| XD["…"] -->|q| XT["x_T ≈ N(0, I)"]
  XT -.->|"p_θ: remove noise"| XD2["…"] -.->|p_θ| X0b["x₀"]
```

**forward process q (noising)** (diffusion process): Take a real image <code>x₀ ~ q(x)</code> and add a small amount of Gaussian noise <code>T</code> times: <code>x₀ → x₁ → … → x<sub>T</sub></code>. One step: <code>q(x<sub>t</sub> &#124; x<sub>t−1</sub>) = N(√(1 − β<sub>t</sub>) x<sub>t−1</sub>, β<sub>t</sub> I)</code>. DDPM: <code>T = 1000</code>. “The process is fixed: nothing is learned.” For <code>T → ∞</code>, <code>x<sub>T</sub></code> becomes isotropic Gaussian noise <code>N(0, I)</code>. <span class="cite">L06 pp.10, 12</span>

*Why it matters:* Also called the noising process. It is used for training: it makes noisy examples with known noise <span class="cite">p.18</span>.

**variance (noise) schedule** (β<sub>t</sub>): The fixed sequence <code>β₁ &lt; β₂ &lt; … &lt; β<sub>T</sub></code>, each <code>β<sub>t</sub> ∈ (0, 1)</code>: how much noise each step adds. DDPM uses a <strong>linear</strong> schedule from <code>10⁻⁴</code> to <code>0.02</code> with <code>T = 1000</code>. Small steps keep each reverse step close to Gaussian and easy to learn. <span class="cite">L06 pp.10, 12–13</span>

*Why it matters:* The schedule is chosen by us, not learned. <code>α<sub>t</sub> = 1 − β<sub>t</sub></code> is the signal kept by step <code>t</code> <span class="cite">p.5</span>.

### 1.5 The diffusion process is a markov chain (L06 p.11)

**Markov chain**: A sequence of random states in which each state depends only on the one before it: <code>q(x<sub>t</sub> &#124; x<sub>t−1</sub>, …, x₀) = q(x<sub>t</sub> &#124; x<sub>t−1</sub>)</code>. The whole chain is a product of steps: <code>q(x<sub>1:T</sub> &#124; x₀) = Π<sub>t</sub> q(x<sub>t</sub> &#124; x<sub>t−1</sub>)</code>. Denoising is also a chain: one network pass per step. <span class="cite">L06 p.11</span>

*Why it matters:* “Like the next position of a random walk.” Both the forward and the reverse process run over <code>t = 0 … T</code> as Markov chains <span class="cite">p.5</span>.

### 1.6 Why scale, then add noise? (L06 p.13)

**why scale, then add noise** (variance preserved): <code>x<sub>t</sub> = √(1 − β<sub>t</sub>) x<sub>t−1</sub> + √β<sub>t</sub> ε<sub>t</sub></code>, <code>ε<sub>t</sub> ~ N(0, I)</code>. Three reasons: <strong>① variance stays 1</strong>: <code>(1 − β<sub>t</sub>)·1 + β<sub>t</sub>·1 = 1</code>. <strong>② the image is forgotten</strong>: <code>x<sub>T</sub> ≈ N(0, I)</code> for any <code>x₀</code>, so sampling can start from pure noise. <strong>③ independent noise</strong>: Gaussian variances add, giving a closed form. Contrast: only adding noise gives variance <code>1 + Σβ<sub>t</sub> ≈ 11</code> and <code>N(x₀, 11 I)</code>, which still depends on the image. <span class="cite">L06 p.13</span>

*Why it matters:* After <code>T = 1000</code> steps scaling-then-adding leaves <code>√ᾱ<sub>T</sub> · x₀ ≈ 0.006 · x₀</code>.

### 1.7 From many steps to one: two steps (L06 p.15)

```figure
Jump to any step in one go [[p.15]]
flowchart LR
  X0["x₀"] --> M["x_t = √ᾱ_t · x₀ + √(1 − ᾱ_t) · ε"]
  E["ε ~ N(0, I)"] --> M
```

**closed form (jump to any step)** (q(x<sub>t</sub> &#124; x₀)): Two steps equal one bigger step: scales multiply and independent Gaussian noises add their variances. Example <code>β₁ = 0.1, β₂ = 0.2</code>: <code>ᾱ₂ = 0.9·0.8 = 0.72</code>, image weight <code>√0.72 ≈ 0.85</code>, noise variance <code>0.8·0.1 + 0.2 = 0.28 = 1 − 0.72</code>. For any <code>t</code>: <code>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε</code>, i.e. <code>q(x<sub>t</sub> &#124; x₀) = N(√ᾱ<sub>t</sub> x₀, (1 − ᾱ<sub>t</sub>) I)</code>. Like a mixer with an image slider and a noise slider; at <code>t = 300</code>: <code>0.63·x₀ + 0.78·ε</code>. <span class="cite">L06 pp.15–16, 25</span>

*Why it matters:* <strong>Why it matters for training</strong>: a noisy example at any <code>t</code> instantly, and we drew <code>ε</code> ourselves, so we know it: it is the training label <span class="cite">p.16</span>. Highest exam value.

## 2. Reverse process, denoiser, training and sampling

### 2.1 Diffusion models: the big picture (L06 p.7)

**simple loss L<sub>simple</sub>** (noise prediction): <code>L<sub>simple</sub>(θ) = E<sub>x₀,t,ε</sub> ‖ε − ε<sub>θ</sub>(√ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε, t)‖²</code>: the mean squared error between the true noise and the predicted noise, averaged over <code>t</code>. The answer is known, so training is a simple, stable regression. “No discriminator, no sampling during training.” No full chain: the closed form gives <code>x<sub>t</sub></code> directly. <span class="cite">L06 pp.7, 20</span>

*Why it matters:* Because <code>t</code> is drawn at random, one network learns to denoise at all noise levels. Contrast: GAN needs a discriminator <span class="cite">p.8</span>.

### 2.2 Reverse process: learn to remove noise (L06 p.17)

**reverse process p<sub>θ</sub> (denoising)** (learned): To generate we run the chain backwards, <code>x<sub>t</sub></code> to a slightly cleaner <code>x<sub>t−1</sub></code>. One learned step: <code>p<sub>θ</sub>(x<sub>t−1</sub> &#124; x<sub>t</sub>) = N(μ<sub>θ</sub>(x<sub>t</sub>, t), σ<sub>t</sub>² I)</code>, starting from <code>x<sub>T</sub> ~ N(0, I)</code>. It depends on what all faces look like, so we cannot compute it: a network learns it. The network predicts the noise <code>ε<sub>θ</sub>(x<sub>t</sub>, t)</code>; <code>μ<sub>θ</sub></code> follows from that prediction, <code>σ<sub>t</sub></code> is fixed. Each step removes only a little noise, so a Gaussian step is a good approximation. <span class="cite">L06 p.17</span>

*Why it matters:* Slide: the derivation comes in Lecture 7. Here we only need the recipe.

### 2.3 Noising and denoising, side by side (L06 p.18)

**noising vs denoising** (q vs p<sub>θ</sub>): Diffusion (noising) <code>q</code>: <code>x₀ → x<sub>T</sub></code>, image to noise, defined by us through the schedule <code>β<sub>t</sub></code>, used in training to make noisy examples with known noise. Denoising <code>p<sub>θ</sub></code>: <code>x<sub>T</sub> → x₀</code>, noise to a new image, defined by the network <code>ε<sub>θ</sub></code> learned from data, used in sampling to generate. <span class="cite">L06 p.18</span>

*Why it matters:* “Noising is fixed and used for training; denoising is learned and used for generation.”

### 2.4 The denoiser: a U-NET that predicts noise (L06 p.19)

```figure
The denoiser: a U-Net that predicts the noise [[p.19]]
flowchart LR
  XT["noisy image x_t"] --> U["U-Net: ResNet blocks, self-attention, skip connections"]
  T["step t → time embedding"] --> U
  U --> E["ε̂: image-sized noise prediction"]
```

**denoiser: a U-Net that predicts noise** (time embedding): The network <code>ε<sub>θ</sub></code> gets the noisy image <code>x<sub>t</sub></code> and the step number <code>t</code> and outputs an image-sized prediction <code>ε̂</code> of the noise. It is the U-Net of Lecture 2 plus attention layers: ResNet blocks, self-attention, skip connections. <code>t</code> enters as a <strong>time embedding</strong> (sinusoidal features, as Transformer positions) added in every residual block, so <strong>one network handles all <code>t = 1 … T</code></strong>. <span class="cite">L06 p.19</span>

*Why it matters:* Reuses the U-Net, skip connections and ResNet blocks from lecture 2.

### 2.5 Training: predict the noise (L06 p.20)

```figure
One training step: the label ε is generated during training [[p.20]]
flowchart LR
  A["1: real image x₀"] --> B["2: t ~ U{1..T}, ε ~ N(0, I)"] --> C["3: x_t = √ᾱ_t x₀ + √(1 − ᾱ_t) ε"] --> D["4: gradient step on ‖ε − ε_θ(x_t, t)‖²"]
```

**one training step** (4 steps): <strong>1</strong> take a real image <code>x₀</code>. <strong>2</strong> pick <code>t ~ U{1, …, T}</code> and <code>ε ~ N(0, I)</code>. <strong>3</strong> build <code>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε</code>. <strong>4</strong> gradient step on <code>‖ε − ε<sub>θ</sub>(x<sub>t</sub>, t)‖²</code>. No annotation: “the label ε is generated during training”; one image, one random <code>t</code> and one <code>ε</code> give one training example. <span class="cite">L06 pp.20–21</span>

*Why it matters:* Why it teaches denoising: to tell noise from face in <code>x<sub>t</sub></code> the network must learn what faces look like <span class="cite">p.21</span>.

### 2.6 Sampling: from noise to a face (L06 p.22)

**sampling (ancestral sampling)** (reverse chain): Draw <code>x<sub>T</sub> ~ N(0, I)</code>, then <code>x<sub>t−1</sub> ~ p<sub>θ</sub>(x<sub>t−1</sub> &#124; x<sub>t</sub>)</code> for <code>t = T, …, 1</code>. One step: <code>x<sub>t−1</sub> = (x<sub>t</sub> − β<sub>t</sub>/√(1 − ᾱ<sub>t</sub>) · ε<sub>θ</sub>(x<sub>t</sub>, t)) / √α<sub>t</sub> + σ<sub>t</sub> z</code>, <code>z ~ N(0, I)</code>: predict the noise, remove a scaled part, rescale by <code>1/√α<sub>t</sub></code>, add a little fresh noise (not in the last step). <code>σ<sub>t</sub>² = β<sub>t</sub></code> in DDPM. Cost: <strong>T = 1000 network passes per image; a GAN needs 1</strong>. <span class="cite">L06 p.22</span>

*Why it matters:* The cost of diffusion is sampling: it is the reason for latent diffusion, DDIM and distillation <span class="cite">p.40</span>.

### 2.7 Sampling: coarse to fine (L06 p.23)

**denoising step by step, coarse to fine** (x̂₀ guess): Five actions: ① input <code>x<sub>t</sub>, t</code>; ② predict <code>ε̂ = ε<sub>θ</sub>(x<sub>t</sub>, t)</code>; ③ guess the clean image <code>x̂₀ = (x<sub>t</sub> − √(1 − ᾱ<sub>t</sub>) ε̂)/√ᾱ<sub>t</sub></code>; ④ move part of the way: <code>μ = (x<sub>t</sub> − β<sub>t</sub>/√(1 − ᾱ<sub>t</sub>) · ε̂)/√α<sub>t</sub></code>; ⑤ add fresh noise <code>x<sub>t−1</sub> = μ + σ<sub>t</sub> z</code>. The guess <code>x̂₀</code> is blurry early and sharp late: “early steps decide the layout, late steps add the details.” In the 2-D swiss-roll example structure is lost early in the forward process and returns late in the reverse process. <span class="cite">L06 pp.23–25</span>

*Why it matters:* <code>x̂₀</code> is just the closed form solved for <code>x₀</code> with the predicted noise.

## 3. Conditioning and classifier-free guidance

### 3.1 Conditioning the denoiser (L06 p.28)

**conditional denoiser** (ε<sub>θ</sub>(x<sub>t</sub>, t, c)): The same denoiser with one more input <code>c</code>, trained with the same noise-prediction loss <code>L = E ‖ε − ε<sub>θ</sub>(x<sub>t</sub>, t, c)‖²</code>; it learns <code>p<sub>θ</sub>(x₀ &#124; c)</code>. The condition <code>c</code>: a class label, a text prompt, an identity embedding or a spatial map such as a pose skeleton. <strong>Three ways to feed <code>c</code></strong>: add it (class, identity vector); cross-attention (text or identity tokens); feature maps (pose, edges, ControlNet). <span class="cite">L06 p.28</span>

*Why it matters:* Control = idea 4 of the big picture <span class="cite">p.7</span>. Text says what appears; next, ControlNet says where <span class="cite">p.35</span>.

### 3.2 Classifier-free guidance (L06 p.29)

```figure
Classifier-free guidance: two predictions per step [[p.29]]
flowchart LR
  XT["x_t, t"] --> U1["ε_θ(x_t, t, ∅)"]
  XT --> U2["ε_θ(x_t, t, c)"]
  U1 --> G["ε̃ = ε_∅ + w · (ε_c − ε_∅), Stable Diffusion w ≈ 7.5"]
  U2 --> G
```

**classifier-free guidance (CFG)** (scale w): <code>ε̃ = ε<sub>θ</sub>(x<sub>t</sub>, t, ∅) + w · (ε<sub>θ</sub>(x<sub>t</sub>, t, c) − ε<sub>θ</sub>(x<sub>t</sub>, t, ∅))</code>. Compute both predictions and move further in the direction from “without c” to “with c”, by the factor <code>w</code>. <strong><code>w = 1</code> is ordinary conditioning (no guidance)</strong>; larger <code>w</code> follows <code>c</code> more strongly. Stable Diffusion: <code>w ≈ 7.5</code>. Paper notation (Ho &amp; Salimans): <code>ε̃ = (1 + w′) ε<sub>θ</sub>(x<sub>t</sub>, c) − w′ ε<sub>θ</sub>(x<sub>t</sub>, ∅)</code>, the same with <code>w = 1 + w′</code>. <span class="cite">L06 p.29</span>

*Why it matters:* “CFG gives the same trade-off as classifier guidance, without a classifier” <span class="cite">p.30</span>. Highest exam value.

**condition dropout** (null token ∅): One network learns both <code>p(x)</code> and <code>p(x &#124; c)</code> by replacing <code>c</code> with a null token <code>∅</code> at random during training: <strong>drop <code>c</code> for 10–20 % of examples</strong>. Sampling needs <strong>two denoiser evaluations per step</strong> (with <code>c</code> and with <code>∅</code>), usually batched in one forward pass; guidance doubles the passes per step. <span class="cite">L06 pp.29, 40</span>

*Why it matters:* No separate classifier is needed. <code>w</code> only changes sampling, so there is no retraining and no speed-up <span class="cite">p.36</span>.

### 3.3 Classifier-free guidance: the malamute example (L06 p.30)

**guidance trades diversity for fidelity** (precision vs recall): Guidance concentrates samples on the most typical images for <code>c</code>. More guidance: samples match <code>c</code> better, higher precision. But less diversity, lower recall, and over-saturated images at very high <code>w</code>. For synthetic training data, a moderate <code>w</code> keeps variation. Malamute example: dogs become more typical and more alike as guidance grows. <span class="cite">L06 pp.30–31</span>

*Why it matters:* The same quality–diversity trade-off as StyleGAN’s truncation trick (lecture 5) <span class="cite">p.31</span>. Precision and recall return in Lecture 12.

## 4. Text conditioning with cross-attention

### 4.1 Cross-attention: the idea (L06 p.32)

**self-attention vs cross-attention** (Q, K, V): Self-attention (lecture 3): <code>Q, K, V</code> come from the same sequence, image positions look at image positions. <strong>Cross-attention</strong>: <code>Q</code> comes from the image, <code>K</code> and <code>V</code> from another sequence: the text tokens. Question and answer picture: query (image position) “what should I show here?”; key (word) “what I am about”; value (word) “what I contribute”. Similar query and key ⇒ large weight ⇒ that word’s value goes into this position. <span class="cite">L06 p.32</span>

*Why it matters:* “Cross-attention lets the image listen to the text.” Queries are compared with keys, and the values are mixed with the resulting weights.

### 4.2 Text conditioning: cross- attention (L06 p.33)

```figure
Text conditioning with cross-attention [[p.33]]
flowchart LR
  P["prompt"] --> TE["text encoder (CLIP)"] --> TAU["token embeddings τ"]
  TAU --> KV["K = W_K τ, V = W_V τ (M tokens)"]
  F["U-Net features φ(x_t)"] --> Q["Q = W_Q φ(x_t) (N positions)"]
  Q --> A["softmax(QKᵀ / √d_k) V: N × d"]
  KV --> A
```

**cross-attention in the U-Net** (text encoder (CLIP)): A text encoder (CLIP) turns the prompt into token embeddings <code>τ</code>; <code>K = W<sub>K</sub> τ</code>, <code>V = W<sub>V</sub> τ</code>, and <code>Q = W<sub>Q</sub> φ(x<sub>t</sub>)</code> from the U-Net features. <code>Attention(Q, K, V) = softmax(QKᵀ / √d<sub>k</sub>) V</code>. Shapes: <code>Q</code>: <code>N</code> image positions × <code>d<sub>k</sub></code>; <code>K, V</code>: <code>M</code> text tokens × <code>d<sub>k</sub></code>; <code>QKᵀ</code>: <code>N × M</code>; output <code>N × d</code>: the image positions are kept, now with text information. CLIP: a Transformer trained contrastively on image–text pairs. <span class="cite">L06 p.33</span>

*Why it matters:* Layers sit at several U-Net resolutions and run at every denoising step <span class="cite">p.34</span>.

### 4.3 Cross-attention step by step (L06 p.34)

**cross-attention step by step** (attention weight a<sub>ij</sub>): Four actions: ① encode the prompt: <code>K = W<sub>K</sub> τ</code>, <code>V = W<sub>V</sub> τ</code>. ② each image position <code>i</code>: query <code>q<sub>i</sub> = W<sub>Q</sub> φ<sub>i</sub>(x<sub>t</sub>)</code>. ③ weights <code>a<sub>ij</sub> = softmax<sub>j</sub>(q<sub>i</sub> · k<sub>j</sub> / √d<sub>k</sub>)</code>. ④ <code>Output<sub>i</sub> = Σ<sub>j</sub> a<sub>ij</sub> v<sub>j</sub></code>, added to position <code>i</code>. <code>a<sub>ij</sub></code>: how much image position <code>i</code> listens to word <code>j</code>; each row sums to 1. <span class="cite">L06 p.34</span>

*Why it matters:* Slide example: prompt “a smiling woman with glasses”; the weights shown are illustrative, not measured values.

## 5. Latent diffusion and identity for face recognition

### 5.1 Latent diffusion: diffuse in a compressed latent (L06 p.38)

**latent diffusion model** (Stable Diffusion): An autoencoder first compresses the image into a small latent, about 48× fewer numbers. <strong>Encode</strong>: <code>z₀ = ℰ(x₀)</code>, <code>512² × 3 → 64² × 4</code> (downsampling factor <code>f = 8</code>). <strong>Diffuse in <code>z</code></strong>: the same DDPM loss with conditioning, <code>L = E ‖ε − ε<sub>θ</sub>(z<sub>t</sub>, t, τ<sub>θ</sub>(y))‖²</code>. <strong>Decode once</strong>: <code>x̃ = 𝒟(z̃₀)</code>. The autoencoder is not a plain VAE: trained with reconstruction + perceptual + adversarial losses, with light latent regularisation (small KL or vector quantisation). <span class="cite">L06 pp.38–39</span>

*Why it matters:* “Encode once, diffuse in the latent, decode once.” Stable Diffusion = autoencoder + diffusion in its latent space + cross-attention.

### 5.2 Why latent: perceptual vs. semantic compression (L06 p.40)

**sampling cost: steps × cost per step** (DDIM, distillation): Cost per image = steps × cost per step. <strong>Cheaper step</strong>: diffuse in a latent (≈ 48× fewer values). <strong>Fewer steps</strong>: DDIM and ODE solvers, 1000 → 20–50 steps. <strong>Distillation</strong>: a student model reproduces the teacher’s samples in 1–4 steps (e.g. SD-Turbo). <strong>Guidance doubles the passes per step.</strong> <span class="cite">L06 p.40</span>

*Why it matters:* This is the answer to “diffusion is slow” <span class="cite">p.8</span>. The DDIM details come in Lecture 7 <span class="cite">p.50</span>.

**perceptual vs semantic compression** (why latent): The autoencoder compresses the image while preserving perceptually important information (it removes barely visible detail); the diffusion model then learns the distribution of these compressed representations (the content). The slide calls it “an explanatory picture from the LDM paper, not a strict split”. <span class="cite">L06 p.40</span>

*Why it matters:* Guiding question of part 3: why run diffusion on millions of pixels if most carry no meaning <span class="cite">p.37</span>?

### 5.3 Why text is not enough for identity (L06 p.42)

**identity embedding as condition** (text says what, FR says who): A prompt describes attributes, not who someone is. Use an FR embedding <code>c<sub>id</sub> = f(x) / ‖f(x)‖</code> from a face-recognition network, e.g. ArcFace, as the condition: <code>ε<sub>θ</sub>(x<sub>t</sub>, t, c<sub>id</sub>, c<sub>text</sub>)</code>. Uses: personalisation and synthetic FR training data. <strong>Not a guarantee</strong>: the identity may not be kept; measure it with an independent FR model, not the one used as condition. <span class="cite">L06 p.42</span>

*Why it matters:* Connects lecture 3 (ArcFace embeddings) with generation. Text cannot describe who a specific person is <span class="cite">p.45</span>.

### 5.4 Idiff-face: synthetic identities for fr (L06 p.43)

**IDiff-Face and contextual partial dropout (CPD)** (synthetic identities): A latent diffusion model conditioned on an FR embedding (identity context via cross-attention) creates training data for face recognition. <strong>CPD</strong>: randomly zero a share of the identity-context dimensions during training. Without it the model copies the identity rigidly and all images of an identity look alike; with it you get more <strong>intra-class variation</strong> (pose, light, expression). New identities come from synthetic contexts. “The dropout rate trades identity consistency for variation.” <span class="cite">L06 pp.43–44</span>

*Why it matters:* Intra-class variation is needed to train FR. More dropout, more variation within an identity <span class="cite">p.44</span>.

## 6. Numbers to memorise

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>Forward step (distribution)</td><td>q(x<sub>t</sub> | x<sub>t−1</sub>) = N(√(1 − β<sub>t</sub>) x<sub>t−1</sub>, β<sub>t</sub> I)</td><td>10, 12</td></tr>
<tr><td>Forward step (sample)</td><td>x<sub>t</sub> = √(1 − β<sub>t</sub>) x<sub>t−1</sub> + √β<sub>t</sub> ε<sub>t</sub>, ε<sub>t</sub> ~ N(0, I)</td><td>13</td></tr>
<tr><td>Whole forward chain</td><td>q(x<sub>1:T</sub> | x<sub>0</sub>) = Π<sub>t=1..T</sub> q(x<sub>t</sub> | x<sub>t−1</sub>)</td><td>10–11</td></tr>
<tr><td>DDPM schedule</td><td>T = 1000; β<sub>t</sub> linear from 10⁻⁴ to 0.02</td><td>9, 10, 12</td></tr>
<tr><td>α and ᾱ</td><td>α<sub>t</sub> = 1 − β<sub>t</sub>; ᾱ<sub>t</sub> = α₁ ⋯ α<sub>t</sub></td><td>5, 15</td></tr>
<tr><td>ᾱ<sub>t</sub> at t = 50 / 1000</td><td>0.97 at t = 50; ≈ 0 at t = 1000 (√ᾱ<sub>T</sub> ≈ 0.006)</td><td>9, 13</td></tr>
<tr><td>Variance stays 1</td><td>(1 − β<sub>t</sub>)·1 + β<sub>t</sub>·1 = 1</td><td>13</td></tr>
<tr><td>Only add noise (no scaling), t = T</td><td>variance ≈ 1 + Σβ<sub>t</sub> ≈ 11; x<sub>T</sub> ~ N(x₀, 11 I), image-dependent</td><td>13</td></tr>
<tr><td>Two steps</td><td>β₁ = 0.1, β₂ = 0.2 ⇒ ᾱ₂ = 0.72, image weight √0.72 ≈ 0.85, noise variance 0.28</td><td>15</td></tr>
<tr><td>Closed form (any t)</td><td>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε; q(x<sub>t</sub> | x₀) = N(√ᾱ<sub>t</sub> x₀, (1 − ᾱ<sub>t</sub>) I)</td><td>16, 25</td></tr>
<tr><td>Signal kept √ᾱ<sub>t</sub> (DDPM)</td><td>t = 100: 0.947 · 300: 0.630 · 500: 0.280 · 1000: 0.006</td><td>14</td></tr>
<tr><td>Pixel x₀ = 0.8: mean / spread of x<sub>t</sub></td><td>t = 100: 0.76 / 0.32 · 300: 0.50 / 0.78 · 500: 0.22 / 0.96 · 1000: 0.00 / 1.00</td><td>14</td></tr>
<tr><td>Mixer at t = 300</td><td>0.63·x₀ + 0.78·ε</td><td>16, 21</td></tr>
<tr><td>Reverse step</td><td>p<sub>θ</sub>(x<sub>t−1</sub> | x<sub>t</sub>) = N(μ<sub>θ</sub>(x<sub>t</sub>, t), σ<sub>t</sub>² I); start x<sub>T</sub> ~ N(0, I)</td><td>17</td></tr>
<tr><td>Denoiser</td><td>ε<sub>θ</sub>(x<sub>t</sub>, t): U-Net, output same size as x<sub>t</sub>; one network for all t</td><td>19</td></tr>
<tr><td>Simple loss</td><td>L<sub>simple</sub> = E ‖ε − ε<sub>θ</sub>(√ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε, t)‖²</td><td>20</td></tr>
<tr><td>Training step</td><td>x₀; t ~ U{1..T}, ε ~ N(0, I); build x<sub>t</sub>; gradient step on ‖ε − ε<sub>θ</sub>(x<sub>t</sub>, t)‖²</td><td>20</td></tr>
<tr><td>Sampling step</td><td>x<sub>t−1</sub> = (x<sub>t</sub> − β<sub>t</sub>/√(1 − ᾱ<sub>t</sub>) · ε<sub>θ</sub>(x<sub>t</sub>, t)) / √α<sub>t</sub> + σ<sub>t</sub> z; σ<sub>t</sub>² = β<sub>t</sub> in DDPM</td><td>22</td></tr>
<tr><td>Clean-image guess</td><td>x̂₀ = (x<sub>t</sub> − √(1 − ᾱ<sub>t</sub>) ε̂) / √ᾱ<sub>t</sub></td><td>24</td></tr>
<tr><td>Sampling cost</td><td>T = 1000 network passes per image; a GAN needs 1</td><td>22</td></tr>
<tr><td>Conditional denoiser</td><td>ε<sub>θ</sub>(x<sub>t</sub>, t, c); same loss; three ways to feed c: add, cross-attention, feature maps</td><td>28</td></tr>
<tr><td>Classifier-free guidance</td><td>ε̃ = ε<sub>θ</sub>(x<sub>t</sub>, t, ∅) + w·(ε<sub>θ</sub>(x<sub>t</sub>, t, c) − ε<sub>θ</sub>(x<sub>t</sub>, t, ∅)); w = 1: no guidance</td><td>29</td></tr>
<tr><td>CFG recipe</td><td>train: drop c for 10–20 % of examples; sample: two evaluations per step; Stable Diffusion w ≈ 7.5</td><td>29</td></tr>
<tr><td>CFG, paper notation</td><td>ε̃ = (1 + w′) ε<sub>θ</sub>(x<sub>t</sub>, c) − w′ ε<sub>θ</sub>(x<sub>t</sub>, ∅), with w = 1 + w′</td><td>29</td></tr>
<tr><td>Cross-attention</td><td>Attention(Q, K, V) = softmax(QKᵀ / √d<sub>k</sub>) V; Q from image, K, V from text tokens</td><td>33</td></tr>
<tr><td>Cross-attention shapes</td><td>Q: N × d<sub>k</sub>; K, V: M × d<sub>k</sub>; QKᵀ: N × M; output N × d</td><td>33</td></tr>
<tr><td>Latent diffusion</td><td>z₀ = ℰ(x₀): 512² × 3 → 64² × 4 (f = 8) ≈ 48× fewer values; decode once x̃ = 𝒟(z̃₀)</td><td>38, 40</td></tr>
<tr><td>Latent loss</td><td>L = E ‖ε − ε<sub>θ</sub>(z<sub>t</sub>, t, τ<sub>θ</sub>(y))‖²</td><td>38</td></tr>
<tr><td>Sampling cost, in general</td><td>cost = steps × cost per step; DDIM / ODE solvers: 1000 → 20–50 steps; distillation: 1–4 steps; guidance doubles passes per step</td><td>40</td></tr>
<tr><td>Identity condition</td><td>c<sub>id</sub> = f(x) / ‖f(x)‖ from an FR network (e.g. ArcFace); ε<sub>θ</sub>(x<sub>t</sub>, t, c<sub>id</sub>, c<sub>text</sub>)</td><td>42</td></tr>
<tr><td>IDiff-Face</td><td>identity context via cross-attention; contextual partial dropout (CPD) trades identity consistency for variation</td><td>43</td></tr>
</table></div>

## 7. Exercises

Answer before you open the lesson; bring your answers to the chat.

```exam
[easy] <strong>Describe.</strong> The four ideas of diffusion models (destroy, learn to repair, generate, control) and which part is fixed and which is learned <span class="cite">L06 pp.7, 18</span>.
[easy] <strong>Compare.</strong> VAE, GAN and diffusion: generation, training signal, stability, sample quality, diversity and sampling speed <span class="cite">L06 p.8</span>.
[hard] <strong>Analyse.</strong> Sampling cost = steps × cost per step: name every measure that lowers it, say which factor each changes, and what guidance does to the cost <span class="cite">L06 pp.22, 40</span>.
[hard] <strong>Predict.</strong> In IDiff-Face the contextual-partial-dropout rate is set to zero, or to a very high value. What happens to identity consistency and intra-class variation, and why does face-recognition training need that variation <span class="cite">L06 pp.43–44</span>?
```

## 8. Quick check

```mcq
Q: [easy] Which statement about the forward process q is correct?
- A U-Net learns it to remove noise step by step
- It is fixed: the schedule β<sub>t</sub> is set in advance, nothing is learned
- It is trained against a discriminator, like a GAN
A: 2
Why: The forward chain has no parameters; only the reverse process is learned <span class="cite">L06 pp.12, 18</span>.

Q: [easy] What does the Markov property say about the forward (noising) chain?
- x<sub>t</sub> depends on the whole history x₀, …, x<sub>t−1</sub>, weighted by the schedule
- x<sub>t</sub> depends only on x₀ and never on the previous image x<sub>t−1</sub>
- x<sub>t</sub> is made from x<sub>t−1</sub> alone and not from the older images
A: 3
Why: A Markov chain: the next state depends only on the current one, like the next position of a random walk <span class="cite">L06 p.11</span>.

Q: [hard] Why does each forward step shrink the image by √(1 − β<sub>t</sub>) before adding noise?
- To make the image sharper before the noise covers it
- To make the added noise independent of the previous step
- To keep the variance at 1 so the image fades into N(0, I)
A: 3
Why: Variance stays <code>(1 − β<sub>t</sub>)·1 + β<sub>t</sub>·1 = 1</code> and every chain ends in the same <code>N(0, I)</code> <span class="cite">L06 p.13</span>.
```

## 9. Further reading

Slides: lecture 06. Lesson <a href="../lessons/0006-l06-diffusion-keywords.html">0006</a> · cheat sheet <a href="../cheat-sheets/l06-diffusion.html">L06</a>.
