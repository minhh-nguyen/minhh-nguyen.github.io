---
kind: page
section: Lectures
course: HCSD
lecture: 05
topic: Generative adversarial networks
title: Lecture 05 — Generative adversarial networks
subtitle: The deck in slide order: every keyword where the slides introduce it, with its page.
win: You can explain the 40 keywords, write the minimax objective and derive the optimal discriminator and the JSD result, say why the non-saturating loss is used and what mode collapse is, describe StyleGAN's latent spaces, and walk through inversion plus latent editing of a real face.
out: lectures/05-gans.html
---

## 1. The adversarial game

### 1.1 Recap of lecture 4 (L05 p.3)

**GAN** (generative adversarial network): “A GAN replaces the hand-written likelihood with a learned critic: D tells G what ‘realistic’ means.” The VAE loss is a fixed formula (reconstruction and KL). A GAN has a <strong>generator</strong> <code>G<sub>θ</sub>: ℝ<sup>J</sup> → 𝒳</code>, <code>z ↦ x̃</code>, which maps noise <code>z ~ N(0, I)</code> to images, and a <strong>discriminator</strong> <code>D<sub>φ</sub>: 𝒳 → &#91;0, 1&#93;</code>, a binary classifier that outputs the probability that its input is a real image. The gradient of D’s verdict trains G. <span class="cite">L05 pp.3, 7</span>

*Why it matters:* Recap: VAE samples are often blurry. Today “drop the likelihood”: sharp, photorealistic faces <span class="cite">p.3</span>. Notation: θ belongs to G, φ to D <span class="cite">p.5</span>.

### 1.2 The GAN at a glance (L05 p.8)

```figure
The GAN at a glance: D learns on both paths, G only on the generated one [[p.8]]
flowchart LR
  Z["z ~ N(0, I)"] --> G["generator G"] --> F["generated face G(z)"] --> D["discriminator D"]
  R["real face x ~ p_data"] --> D
  D --> O["real or fake?"]
  O -.->|"gradient flows back through D into G"| G
```

**two players, two paths** (differentiable players): G and D are neural networks, so the gradient of D’s output flows back through D into G. <strong>D is trained on both paths</strong> (real and generated); <strong>G only on the generated path</strong>. D update: maximise the probability of correctly classifying real and fake images. G update: maximise the probability that generated images are classified as real. D is not updated with G’s objective, and G is not updated with real-image samples directly. <span class="cite">L05 pp.8–9</span>

*Why it matters:* Memory line: “G generates, D judges.” G never sees a real image; it learns only through D’s gradient <span class="cite">p.11</span>.

### 1.3 The counterfeiter and the police (L05 p.10)

**adversarial training and equilibrium** (counterfeiter and police): G (counterfeiter) turns noise into images that look real; D (police) sees real and fake images and tries to tell them apart. <strong>Adversarial training</strong>: two networks with opposite objectives on the same data. <strong>Equilibrium</strong>: neither player can improve alone; for GANs <code>p<sub>g</sub> = p<sub>data</sub></code> and <code>D(x) = ½</code> everywhere. At the end D can, theoretically, only guess. <span class="cite">L05 p.10</span>

*Why it matters:* On the slide figure, p<sub>g</sub> moves onto p<sub>data</sub> and D becomes flat at ½ <span class="cite">p.10</span>.

### 1.4 The minimax objective (L05 p.11)

**minimax objective** (value function V(D, G)): <code>min<sub>G</sub> max<sub>D</sub> V(D, G) = E<sub>x</sub>&#91;log D(x)&#93; + E<sub>z</sub>&#91;log(1 − D(G(z)))&#93;</code>, with <code>x ~ p<sub>data</sub></code>, <code>z ~ N(0, I)</code>. <strong>D maximises V</strong>: <code>D → 1</code> on real faces, <code>D → 0</code> on generated faces; this is binary cross-entropy with labels real = 1, fake = 0. <strong>G minimises V</strong>: G appears only in the second term and wants <code>D(G(z)) → 1</code>. <span class="cite">L05 p.11</span>

*Why it matters:* “One objective, two players.” Highest-value formula of the lecture: know both terms and who does what.

### 1.5 What the game optimises (L05 p.12)

**optimal discriminator** (D&#42;): For a fixed G and sufficient capacity: <code>D&#42;(x) = p<sub>data</sub>(x) / (p<sub>data</sub>(x) + p<sub>g</sub>(x))</code>. Reason: maximise <code>p<sub>data</sub> log D + p<sub>g</sub> log(1 − D)</code> at every <code>x</code>; <code>a log y + b log(1 − y)</code> peaks at <code>y = a/(a + b)</code>. <code>D&#42; = ½</code> where the two densities are equal. <span class="cite">L05 p.12</span>

*Why it matters:* It is not necessarily ½ everywhere unless the distributions match <span class="cite">p.12</span>.

**JSD result** (V(D&#42;, G) = −log 4 + 2·JSD): Plug D&#42; back in; with the mixture <code>m = ½(p<sub>data</sub> + p<sub>g</sub>)</code> each log splits off <code>−log 2</code>, giving <code>−log 4</code>; two KL terms remain: <code>V(D&#42;, G) = −log 4 + D<sub>KL</sub>(p<sub>data</sub> ‖ m) + D<sub>KL</sub>(p<sub>g</sub> ‖ m) = −log 4 + 2·JSD(p<sub>data</sub> ‖ p<sub>g</sub>)</code>. <code>JSD(p ‖ q) = ½ D<sub>KL</sub>(p ‖ m) + ½ D<sub>KL</sub>(q ‖ m)</code>: symmetric, <code>0 ≤ JSD ≤ log 2</code>. JSD ≥ 0 and = 0 only if <code>p<sub>g</sub> = p<sub>data</sub></code> ⇒ <code>min<sub>G</sub> V = −log 4</code>. <span class="cite">L05 p.12</span>

*Why it matters:* “The result describes the theoretical global optimum, not a guarantee of convergence during practical training.” Takeaway 1 <span class="cite">p.62</span>: with an optimal D, G minimises the JSD to the data.

### 1.6 Training: alternate two updates (L05 p.13)

```figure
One training iteration: alternate the two updates [[p.13]]
flowchart LR
  S["1: sample M real faces and M codes"] --> UD["2: update D, k steps (often k = 1), gradient ascent"] --> S2["3: sample new codes"] --> UG["4: update G with D frozen"] --> R["5: repeat"]
  R --> S
```

**alternating updates** (one training iteration): 1 sample <code>M</code> real faces and <code>M</code> codes <code>z ~ N(0, I)</code> · 2 update D (<code>k</code> steps, often <code>k = 1</code>): gradient <em>ascent</em> on <code>(1/M) Σ &#91;log D(x<sub>i</sub>) + log(1 − D(G(z<sub>i</sub>)))&#93;</code> · 3 sample new codes · 4 update G with D frozen: descent on <code>(1/M) Σ log(1 − D(G(z<sub>i</sub>)))</code>; in practice the non-saturating variant · 5 repeat. <code>φ ← φ + η∇<sub>φ</sub>V</code>, then <code>θ ← θ − η∇<sub>θ</sub>V</code>, each with the other network fixed. Two optimisers (often Adam), learning rates tuned separately. <span class="cite">L05 p.13</span>

*Why it matters:* “No loss that simply goes down: monitor samples and FID.” FID = Fréchet Inception Distance, lower is better <span class="cite">p.13</span> (Lecture 12).

### 1.7 VAE vs. GAN (L05 p.59)

**implicit vs explicit generative model** (VAE vs GAN): <strong>Implicit</strong>: you can sample <code>x ~ p<sub>g</sub></code> but cannot evaluate <code>p<sub>g</sub>(x)</code>, as the GAN. <strong>Explicit</strong>: defines <code>p<sub>θ</sub>(x)</code> or a bound on it, as the VAE. Slide table. Training signal: ELBO vs a learned discriminator. Encoder: yes vs none (needs inversion). Samples: often blurry vs sharp, photorealistic. Mode coverage: good vs risk of mode collapse. Training: stable, one loss vs a game that needs tricks. <span class="cite">L05 p.59</span>

*Why it matters:* “VAE: stable and covering, but blurry. GAN: sharp, but unstable. Diffusion (Lecture 6) tries to get both.”

## 2. Losses, instability and stabilising tricks

### 2.1 Watching a GAN learn: a 1-d example (L05 p.14)

**1-D example** (watching a GAN learn): Own run: GAN with 2-layer MLPs on 1-D data <code>N(1.5, 0.5²)</code>, non-saturating loss, Adam. Four stages: start (G far off, D leans towards the data); G moves to where D says “real”; overshoot (the game oscillates); equilibrium <code>p<sub>g</sub> ≈ p<sub>data</sub></code>, <code>D ≈ ½</code>. <code>p<sub>g</sub></code> is estimated from 5,000 samples. <span class="cite">L05 pp.14–15</span>

*Why it matters:* The slide warns: “an illustrative successful training trajectory. Practical GANs do not necessarily achieve the same convergence.”

### 2.2 The non-saturating generator loss (L05 p.16)

**saturation and the non-saturating loss** (−log D(G(z))): Early in training the fakes are poor, so <code>D(G(z)) ≈ 0</code>, and the original loss <code>log(1 − D(G(z)))</code> is flat there: almost no gradient for G. <strong>Saturation</strong>: the gradient of a loss vanishes in the region where the model currently is. <strong>Fix</strong>: G maximises <code>log D(G(z))</code>, i.e. minimises <code>L<sub>G</sub> = −E<sub>z</sub>&#91;log D(G(z))&#93;</code>. Same fixed point, strong gradients while G is poor. Standard in practice. <span class="cite">L05 p.16</span>

*Why it matters:* Quiz answer: D rejects every fake with high confidence → G gets almost no gradient; the non-saturating loss fixes this <span class="cite">p.18</span>.

### 2.3 Training dynamics: mode collapse and instability (L05 p.17)

**mode collapse**: G produces only a few kinds of faces (one pose, one identity), not the full diversity: <code>p<sub>g</sub></code> concentrates on a few modes of <code>p<sub>data</sub></code>; samples look good but lack diversity. “Mode collapse is not simply the generator producing one image or one identity. It refers to <em>insufficient coverage</em> of the modes of the target distribution.” Toy: target of 8 Gaussian modes; the GAN samples visit one mode at a time. <span class="cite">L05 p.17</span>

*Why it matters:* A minibatch-std layer in D counters it <span class="cite">p.22</span>. VAE side of the table: mode coverage is good <span class="cite">p.59</span>.

**instability** (non-convergence): Losses oscillate and may never converge. D too strong → vanishing gradients for G. Simultaneous gradient steps in a two-player game can cycle around the equilibrium instead of reaching it. “GAN training is a game, not a minimisation.” Three causes (p.30): disjoint supports; vanishing or noisy gradients; a game, not a descent. <span class="cite">L05 pp.17, 30</span>

*Why it matters:* This is why the lecture adds a toolbox of tricks. Takeaway 2: “expect mode collapse and oscillation” <span class="cite">p.62</span>.

### 2.4 Why GAN training is unstable (L05 p.30)

**disjoint supports** (JSD saturation): Real and fake images lie near low-dimensional manifolds that almost never overlap: a perfect D exists. <strong>Support</strong>: the region where a distribution has non-zero density. <strong>JSD saturation</strong>: if p and q have disjoint supports, <code>JSD(p ‖ q) = log 2</code> however far apart they are: no signal about the distance. Original loss: vanishing gradient (<code>JSD → log 2</code>); non-saturating <code>−log D</code>: the gradient survives but is unstable. <span class="cite">L05 p.30</span>

*Why it matters:* Link to p.12: <code>V(D&#42;, G) = −log 4 + 2 log 2 = 0</code> in this case (computed in the calculations below).

### 2.5 The practitioner's toolbox (L05 p.31)

**practitioner’s toolbox** (three concepts): (1) <strong>Improve G’s gradients</strong>: non-saturating loss (DCGAN, StyleGAN). (2) <strong>Regularise D / critic</strong>: instance noise (noise on D’s inputs, annealed to 0); R1 penalty (<code>‖∇<sub>x</sub>D(x)‖²</code> on real images); spectral normalisation (divide each W by its largest singular value; SNGAN, BigGAN). (3) <strong>Training dynamics</strong>: progressive growing (ProGAN, StyleGAN); minibatch standard deviation (D sees how varied the batch is); adaptive augmentation (augment every image D sees, adaptively; StyleGAN2-ADA). <strong>TTUR</strong>: D and G use different learning rates. <span class="cite">L05 p.31</span>

*Why it matters:* Heusel et al. prove convergence to a local equilibrium under assumptions <span class="cite">p.31</span>. The slide’s references include WGAN and WGAN-GP (Arjovsky 2017, Gulrajani 2017); the slides give no WGAN-GP formula.

**R1 penalty** (gradient penalty): <code>(γ/2) E<sub>x~data</sub>&#91;‖∇<sub>x</sub>D(x)‖²&#93;</code>: penalises a steep D, on <strong>real images only</strong>; <code>γ</code> is a weight (StyleGAN: <code>γ = 10</code>). “Local regularization around real data.” <span class="cite">L05 p.31</span>

*Why it matters:* Used in StyleGAN 1–3. The key-concepts slide calls it the “gradient penalty (R1)” <span class="cite">p.61</span>.

### 2.6 Putting it all together (L05 p.60)

**Lipschitz discriminator** (keep D smooth): “How do we keep it stable? <code>‖D‖<sub>Lip</sub> ≤ 1</code>: gradient penalty, spectral normalisation.” Key concept: keep D smooth so that G gets useful gradients (gradient penalty (R1), spectral normalisation). Takeaway 4: training tricks, gradient penalties and spectral normalisation give G useful gradients. <span class="cite">L05 pp.60–62</span>

*Why it matters:* Pairs with the unstable-training causes on p.30: D must not be able to separate real from fake with a steep, perfect decision.

## 3. GAN architectures: DCGAN to StyleGAN2

### 3.1 From 2014 to 2021: GAN faces at a glance (L05 p.20)

**from 2014 to StyleGAN2** (faces at a glance): 2014 GAN: 48 × 48 grey faces, MLPs and the adversarial game. 2015 DCGAN: 64 × 64, all-convolutional G and D. 2017 ProGAN: 1024 × 1024, grow the resolution during training. 2018 StyleGAN: 1024 × 1024, mapping network and a style per layer. 2019 StyleGAN2: weight demodulation, no droplets. “Seven years, over 400× more pixels: better architectures and training tricks, the same adversarial game.” <span class="cite">L05 p.20</span>

*Why it matters:* Check: 1024² / 48² ≈ 455, so “over 400×” (computed below).

### 3.2 Dcgan: convolutional GANS that train (L05 p.21)

**DCGAN** (convolutional GANs): Guidelines: strided convolutions instead of pooling (D); transposed convolutions to up-sample (G); batch normalisation in G and D; no fully connected hidden layers; ReLU in G (tanh output), LeakyReLU in D. The 100-d <code>z</code> is projected and up-sampled to 64 × 64 × 3. <code>LeakyReLU = max(x, 0.2x)</code>: keeps a small gradient for negative inputs. A transposed convolution with stride <code>s</code> enlarges the feature map by a factor <code>s</code>. <span class="cite">L05 p.21</span>

*Why it matters:* “DCGAN = the CNN recipe of Lecture 2 for GANs: the first stable, convolutional baseline.”

### 3.3 Progressive GAN: grow the resolution (L05 p.22)

**progressive growing** (ProGAN): Train at 4 × 4, then repeatedly double the resolution by adding layers to both G and D; new layers fade in smoothly. Learn the coarse structure first (face shape, pose), then details (hair, skin). First 1024 × 1024 faces (CelebA-HQ). A minibatch std layer in D counters mode collapse. <span class="cite">L05 p.22</span>

*Why it matters:* “Coarse to fine: growing both networks makes high-resolution faces trainable.”

### 3.4 STYLEGAN: a style-based generator (L05 p.23)

```figure
StyleGAN: a style-based generator [[p.23]]
flowchart LR
  Z["z ∈ Z, 512-d"] --> M["mapping network f: 8 MLP layers"] --> W["w ∈ W, 512-d"]
  W --> A["A: per-channel scale and bias"] --> AD["AdaIN in each synthesis layer"]
  C["learned constant input"] --> SY["synthesis network"]
  AD --> SY
  B["B: per-pixel noise, stochastic detail"] --> SY
  SY --> I["image"]
```

**StyleGAN** (style-based generator): Three changes. <strong>Mapping network</strong> <code>f</code>: 8 MLP layers map <code>z ∈ 𝒵</code> to <code>w ∈ 𝒲</code> (512-d); it learns a more suitable, less entangled intermediate latent. <strong>Styles</strong>: <code>A</code> turns <code>w</code> into a per-channel scale and bias; AdaIN applies them. <strong>Noise inputs</strong> <code>B</code>: per-pixel noise for stochastic details (hair strands, freckles). The synthesis network starts from a <strong>learned constant 4 × 4 × 512</strong>, not from <code>z</code>. <span class="cite">L05 p.23</span>

*Why it matters:* “StyleGAN controls each layer with a style derived from w, instead of feeding z only at the input.”

**AdaIN** (adaptive instance normalisation): <code>AdaIN(x<sub>i</sub>, w) = y<sub>s,i</sub> (x<sub>i</sub> − μ(x<sub>i</sub>)) / σ(x<sub>i</sub>) + y<sub>b,i</sub></code>, with <code>(y<sub>s</sub>, y<sub>b</sub>) = A<sub>ℓ</sub>(w) = M<sub>ℓ</sub>w + c<sub>ℓ</sub></code>. Two steps: 1 normalise each feature map (mean 0, std 1); 2 multiply by <code>y<sub>s,i</sub></code>, add <code>y<sub>b,i</sub></code>. The learned affine map <code>A</code> is one fully connected layer without activation per AdaIN layer, <code>M<sub>ℓ</sub> ∈ ℝ<sup>2C×512</sup></code>: <code>2C</code> numbers, a scale and a bias per channel. 18 maps at 1024², all reading the same <code>w</code>, trained with G by the GAN loss. <span class="cite">L05 pp.23–24</span>

*Why it matters:* Instance normalisation: each channel of each image with its own mean and standard deviation. It is the source of StyleGAN2’s droplets (below).

### 3.5 Style mixing: coarse, middle and fine styles (L05 p.25)

**style mixing** (coarse, middle, fine): Generate with <code>w<sub>1</sub></code> for some layers and <code>w<sub>2</sub></code> for the rest. Coarse styles (4²–8²): pose, face shape, eyeglasses. Middle (16²–32²): facial features, hair style, eyes open or closed. Fine (64²–1024²): colour scheme, micro-structure, skin tone. Caution: the style parameters are not directly semantic labels; semantic attributes emerge from the learned representation and can be manipulated through latent directions. <span class="cite">L05 p.25</span>

*Why it matters:* “Different layers, different attributes”: the basis of W+ and face editing.

### 3.6 The latent spaces z, w and w+ (L05 p.27)

**latent spaces Z, W and W+** (entanglement): <strong>𝒵</strong>: <code>z ~ N(0, I)</code>, 512-d, fixed shape, so G must warp it around missing combinations: attributes get entangled. <strong>𝒲</strong>: <code>w = f(z)</code>, 512-d, learned, so W can follow the data: smoother interpolation, more linearly separable attributes. <strong>𝒲+</strong>: <code>(w<sub>1</sub>, …, w<sub>18</sub>) ∈ ℝ<sup>18×512</sup></code>, one <code>w</code> per layer; 𝒲 is the special case <code>w<sub>1</sub> = … = w<sub>18</sub></code>. 𝒲+ is more expressive and used for inversion, but it can reduce editability and may give codes outside the usual latent distribution. <strong>Entanglement</strong>: moving along one direction changes several attributes (hair length and gender). <span class="cite">L05 p.27</span>

*Why it matters:* “Z is fixed and must warp, W is learned and flatter, W+ gives each layer its own w: more expressive, less constrained.”

### 3.7 Stylegan2: removing the artifacts (L05 p.28)

**StyleGAN2** (weight demodulation): Cause of droplet artefacts: AdaIN normalises each feature map separately and G learns to sneak signal strength past it with a strong local spike, which shows up as a droplet. Fixes: <strong>weight demodulation</strong> replaces AdaIN (<code>w′<sub>ijk</sub> = s<sub>i</sub> w<sub>ijk</sub></code>, then <code>w″<sub>ijk</sub> = w′<sub>ijk</sub> / √(Σ<sub>i,k</sub> w′<sub>ijk</sub>² + ε)</code>): adjust the convolution weights instead of normalising feature maps; <strong>no progressive growing</strong> (skip and residual connections); <strong>path length regularisation</strong>: a fixed-size step in 𝒲 causes a fixed-size change in the image, smoother 𝒲. <span class="cite">L05 p.28</span>

*Why it matters:* “StyleGAN2 removes the droplets with weight demodulation and makes W smoother.” StyleGAN2-ADA appears again in SFace and IDnet <span class="cite">pp.38–39</span>.

## 4. GANs for human data

### 4.1 High-fidelity face generation (L05 p.33)

**FFHQ and high-fidelity faces** (uncurated samples): FFHQ (Flickr-Faces-HQ): 70,000 aligned face images at 1024 × 1024, varied in age, ethnicity and accessories, released with StyleGAN. Architecture: StyleGAN, StyleGAN2. Quality: FID ≈ 2.8 on FFHQ (StyleGAN2). Uses: face data sets of non-existing people, augmentation and demographic balancing, test data for face recognition and detection. But identities are not controlled and FFHQ biases are inherited. <strong>Uncurated samples</strong>: random samples shown without selection, the honest way to show quality. <span class="cite">L05 p.33</span>

*Why it matters:* “Good data + StyleGAN = photorealistic faces; identity control and bias need extra work.”

### 4.2 Example: discofacegan: faces guided by a 3D model (L05 p.34)

**controllable faces** (DiscoFaceGAN · GAN-Control): <strong>DiscoFaceGAN</strong>: separate latents for identity, expression, illumination, pose, learned by imitating a 3D face model (3DMM coefficients) plus contrastive pairs; losses: adversarial, imitative and contrastive. <strong>GAN-Control</strong>: one latent sub-vector per attribute, disentangled by contrastive losses; attribute encoders map values such as “40 years” or “20° yaw” to latents. <strong>Disentangled control</strong>: each latent part changes one attribute while the identity stays fixed. <span class="cite">L05 pp.34–35</span>

*Why it matters:* “A 3D face model teaches the GAN which latent controls what”: the hybrid route of Lecture 1.

### 4.3 Example: synthetic faces for face recognition (L05 p.36)

**what face recognition needs** (identity label): Large FR datasets (MS-Celeb-1M, VGGFace2) were retracted over privacy and consent concerns. An FR dataset needs: many identities that are clearly different (<strong>inter-class separability</strong>); many images per identity with realistic variation (pose, age, expression, light; <strong>intra-class variation</strong>); weak identity leakage from the GAN’s training data. The catch: an unconditional GAN gives random faces <strong>without identity labels</strong>, which classification losses such as ArcFace (Lecture 3) need. <span class="cite">L05 p.36</span>

*Why it matters:* “FR needs identities, not just faces.” Privacy motivation links to Lecture 1.

### 4.4 Example: learning from GAN faces: synface and usynthface (L05 p.37)

**SynFace and USynthFace** (labels or no labels): <strong>SynFace</strong> (labels): identity latent = label; <strong>identity mixup</strong> interpolates the identity latents (and labels) of two synthetic identities to enrich intra-class variation; domain mixup adds a few real images; margin loss. <strong>USynthFace</strong> (no labels): contrastive learning between two augmented views of the same synthetic instance (MoCo-style), GAN-based plus RandAugment. <span class="cite">L05 p.37</span>

*Why it matters:* “With or without labels: GAN faces can train FR by classification or contrastive learning.”

### 4.5 SFACE: a class- conditional GAN (L05 p.38)

**SFace** (class-conditional GAN): <strong>Class-conditional GAN</strong>: <code>G(z, c)</code> and <code>D(x, c)</code> receive the class label <code>c</code>, here one identity. SFace trains StyleGAN2-ADA on the identity labels of CASIA-WebFace (10,575 identities); one class = one synthetic identity: 634K images, 60 per class. Privacy: identity leakage and memorisation were evaluated empirically. FR training: classification, knowledge transfer from a pretrained FR model, or both. LFW: 91.87 % (classification), 99.13 % (combined). <span class="cite">L05 p.38</span>

*Why it matters:* “Labelled data for face recognition without real faces.” 10,575 × 60 = 634,500 ≈ 634K.

### 4.6 Idnet: a third player for identity (L05 p.39)

```figure
IDnet: a third player for identity [[p.39]]
flowchart LR
  G["G: conditional generator"] --> F["generated face"]
  F --> D["D: real or fake?"]
  F --> ID["ID-3: which identity? (FR net, margin loss)"]
```

**IDnet** (third player for identity): Conditional GAN as in SFace plus a <strong>third player ID-3</strong>: an FR network with a margin-based loss (angular margin such as ArcFace or CosFace). G, D (real or fake?) and ID-3 (which identity?) are trained together. G must make faces that ID-3 assigns to the right identity. Result: more separable identities, realistic variation, very low similarity to training identities. <span class="cite">L05 p.39</span>

*Why it matters:* “IDnet adds an identity judge to the game: the generator learns identity-separable faces.”

### 4.7 Gan-based synthetic face data at a glance (L05 p.40)

**synthetic FR methods at a glance** (table): DiscoFaceGAN (2020): StyleGAN + 3D face model, separate identity latent. GAN-Control (2021): StyleGAN + contrastive learning, identity sub-vector + attribute encoders. SynFace (2021): DiscoFaceGAN, identity latent + identity mixup. SFace (2022): class-conditional StyleGAN2-ADA, one class = one identity. USynthFace (2023): DiscoFaceGAN, each instance + augmentations. IDnet (2023): StyleGAN2-ADA + ID-3, identity player in the game. <strong>Synthetic-based FR</strong>: face recognition trained fully or mainly on generated images. Check: verify that synthetic identities cannot be linked to the GAN’s training identities. <span class="cite">L05 p.40</span>

*Why it matters:* “GANs became sources of labelled, privacy-friendlier face recognition data.”

### 4.8 GAN humans: opportunities and risks (L05 p.41)

**opportunities and risks** (memorisation): Opportunities: unlimited, label-free face and body images; privacy (non-existing people, if nothing is memorised); controlled variation (pose, age, expression via latent editing); balancing under-represented groups. Risks and limits: <strong>identity</strong> (hard to make many images of the same synthetic person); <strong>memorisation</strong> (the generator reproduces near-copies of training images; samples can resemble training identities); <strong>bias</strong> (inherits the demographics of FFHQ or CelebA); <strong>misuse</strong> (realistic fakes and deepfakes, Lecture 9). <span class="cite">L05 p.41</span>

*Why it matters:* “GAN faces are realistic, but not automatically private or fair: check identity leakage and bias.”

## 5. Latent editing and inversion

### 5.1 The latent spaces z, w and w+ (L05 p.27)

**invert–move–check pipeline** (distortion vs editability): 1 <strong>Invert</strong> with an encoder (e4e) or optimisation; choose 𝒲 or 𝒲+ by the <strong>distortion–editability trade-off</strong>. 2 <strong>Move</strong> along a direction <code>n</code> (e.g. from InterFaceGAN) with step <code>α</code>. 3 <strong>Check</strong>: same person? Compare face embeddings of <code>x</code> and <code>x′</code> (Lecture 3); attribute changed? Use a classifier. Identity preservation: <code>cos(e(x), e(x′))</code> above a verification threshold, with <code>e</code> an FR embedding. <span class="cite">L05 pp.27, 47</span>

*Why it matters:* Takeaway 5: invert into 𝒲 / 𝒲+, move along n, check that the identity is kept <span class="cite">p.62</span>.

### 5.2 Latent arithmetic: a first hint (L05 p.43)

**latent direction** (latent arithmetic): Attributes correspond to directions in the latent space; adding a direction adds the attribute. <strong>Latent direction</strong>: a vector <code>n</code> with <code>‖n‖ = 1</code>; the edit <code>z′ = z + α n</code> changes one attribute. Vector arithmetic: the mean code of smiling women − neutral women + neutral men decodes to a smiling man (Radford et al., DCGAN). Open questions: how to find directions, and how to edit a real photo. <span class="cite">L05 p.43</span>

*Why it matters:* “Directions in latent space are attributes: the basis of all GAN editing.”

### 5.3 Editing a real image in three steps (L05 p.44)

```figure
Editing a real image in three steps [[p.44]]
flowchart LR
  X["real image x"] -->|"1: invert: optimise w* or encoder E (pSp, e4e)"| W["code w*"] -->|"2: edit: move along a direction"| W2["w* + αn"] -->|"3: generate"| Y["edited image G(w* + αn)"]
```

**GAN inversion** (find the code of a real face): Finding a latent code <code>w&#42;</code> with <code>G(w&#42;) ≈ x</code> for a given real image <code>x</code>. Why: G maps codes to images only; a real photo has no code yet. <strong>Optimisation</strong>: <code>w&#42; = argmin<sub>w</sub> ‖x − G(w)‖² + λ·LPIPS(x, G(w))</code>, gradient descent on <code>w</code> per image: accurate, but slow (minutes). <strong>Encoder</strong> <code>E: x ↦ w</code> (pSp, e4e): trained once, one forward pass, fast, less exact. <strong>Hybrid</strong>: encoder plus a few optimisation steps. LPIPS: a perceptual distance, the difference of deep-network features. <span class="cite">L05 pp.44–45</span>

*Why it matters:* The VAE has an encoder for free; a GAN needs inversion <span class="cite">p.59</span>.

**editing a real image in three steps** (invert, manipulate, generate): ① <strong>Invert</strong>: find <code>w&#42; ∈ 𝒲</code> with <code>G(w&#42;) ≈ x</code>. ② <strong>Manipulate</strong>: <code>w′ = w&#42; + α n</code>. ③ <strong>Generate</strong>: <code>x′ = G(w′)</code>. Why edit in 𝒲: an attribute change is a simple move of <code>w</code>. <strong>Edit strength α</strong>: the scalar step along <code>n</code>; too large a step causes artefacts or changes the identity. <span class="cite">L05 pp.44, 47</span>

*Why it matters:* “Edit a real face in three steps: invert it to w, move w, generate the new image.”

### 5.4 Semantic editing directions: interfacegan (L05 p.46)

**InterFaceGAN** (attribute = hyperplane): Find <code>n</code> (supervised): label generated faces with an attribute classifier, train a <strong>linear SVM in 𝒲</strong>; <code>n</code> = the normal of its hyperplane. Edit: <code>w′ = w + α n</code>. <strong>Linear separability</strong>: an attribute can be predicted by a hyperplane <code>nᵀw + b = 0</code> in the latent space. Edits shown: age, eyeglasses, gender, pose, smile. <span class="cite">L05 p.46</span>

*Why it matters:* “Attribute = hyperplane, edit = move along its normal.”

**conditional editing** (project out correlated attributes): Age and glasses are correlated. To edit attribute 1 and leave attribute 2 unchanged, remove the component of <code>n<sub>1</sub></code> along <code>n<sub>2</sub></code>: edit with <code>n<sub>1</sub> − (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub></code>. Conditional editing removes side effects. <span class="cite">L05 p.46</span>

*Why it matters:* It is a projection, the same idea as removing one component from a vector.

### 5.5 Exfacegan: identity directions in a GAN (L05 p.48)

**ExFaceGAN** (identity directions): InterFaceGAN for identity. Works with any pretrained GAN (StyleGAN2-ADA, StyleGAN3, GAN-Control): label sampled codes by FR similarity to a reference, train an SVM to get an <strong>identity boundary</strong>: a hyperplane between codes whose faces match or do not match the reference identity. Positive side = new images of the same person; negative side = other people. <span class="cite">L05 p.48</span>

*Why it matters:* “Many images of one synthetic person from any pretrained GAN”: answers the identity-consistency limit of p.41.

### 5.6 Putting it all together (L05 p.60)

**the whole GAN recipe** (putting it together): How is a face made? <code>x̃ = G<sub>θ</sub>(z)</code>, <code>z ~ N(0, I)</code> (generator). How is it judged? <code>D<sub>φ</sub>(x) ∈ &#91;0, 1&#93;</code> (discriminator). How do we train? <code>min<sub>G</sub> max<sub>D</sub> E<sub>x</sub>&#91;log D(x)&#93; + E<sub>z</sub>&#91;log(1 − D(G(z)))&#93;</code> (both, alternating). How do we keep it stable? <code>‖D‖<sub>Lip</sub> ≤ 1</code>: gradient penalty, spectral normalisation. How do we edit a real face? <code>w&#42; = argmin<sub>w</sub> ‖x − G(w)‖</code>, <code>x′ = G(w&#42; + α n)</code> (encoder + generator). <span class="cite">L05 p.60</span>

*Why it matters:* “A GAN is a generator trained by a learned critic; StyleGAN adds a controllable latent space for editing.” Next: diffusion <span class="cite">p.64</span>.

## 6. Numbers to memorise

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>VAE vs GAN training signal</td><td>VAE: fixed formula (reconstruction + KL) · GAN: a learned critic D</td><td>7</td></tr>
<tr><td>Generator / discriminator</td><td>G<sub>θ</sub>: ℝ<sup>J</sup> → 𝒳, z ~ N(0, I) · D<sub>φ</sub>: 𝒳 → [0, 1] (probability “real”)</td><td>7</td></tr>
<tr><td>Value function</td><td>min<sub>G</sub> max<sub>D</sub> V(D, G) = E<sub>x</sub>[log D(x)] + E<sub>z</sub>[log(1 − D(G(z)))]</td><td>11</td></tr>
<tr><td>D as a classifier</td><td>binary cross-entropy with labels real = 1, fake = 0</td><td>11</td></tr>
<tr><td>Optimal discriminator (G fixed)</td><td>D*(x) = p<sub>data</sub>(x) / (p<sub>data</sub>(x) + p<sub>g</sub>(x)); = ½ where the densities are equal</td><td>12</td></tr>
<tr><td>Value at the optimal D</td><td>V(D*, G) = −log 4 + 2·JSD(p<sub>data</sub> ‖ p<sub>g</sub>); minimum −log 4 ≈ −1.386 at p<sub>g</sub> = p<sub>data</sub></td><td>12</td></tr>
<tr><td>Jensen–Shannon divergence</td><td>JSD(p ‖ q) = ½ D<sub>KL</sub>(p ‖ m) + ½ D<sub>KL</sub>(q ‖ m), m = ½(p + q); 0 ≤ JSD ≤ log 2</td><td>12</td></tr>
<tr><td>Equilibrium</td><td>p<sub>g</sub> = p<sub>data</sub> and D(x) = ½</td><td>10</td></tr>
<tr><td>One training iteration</td><td>M real faces + M codes · update D (k steps, often k = 1) · new codes · update G with D frozen · repeat</td><td>13</td></tr>
<tr><td>Updates</td><td>φ ← φ + η ∇<sub>φ</sub>V, then θ ← θ − η ∇<sub>θ</sub>V; two optimisers (often Adam)</td><td>13</td></tr>
<tr><td>Non-saturating generator loss</td><td>L<sub>G</sub> = −E<sub>z</sub>[log D(G(z))]</td><td>16</td></tr>
<tr><td>1-D example</td><td>data N(1.5, 0.5²), 2-layer MLPs, 5,000 samples for p<sub>g</sub>; equilibrium p<sub>g</sub> ≈ p<sub>data</sub>, D ≈ ½</td><td>14–15</td></tr>
<tr><td>Mode-collapse toy</td><td>target: 8 Gaussian modes; GAN visits one mode at a time</td><td>17</td></tr>
<tr><td>Resolution timeline</td><td>48 × 48 (2014) → 64 × 64 (DCGAN 2015) → 1024 × 1024 (ProGAN 2017); “over 400× more pixels” (1024²/48² ≈ 455)</td><td>20</td></tr>
<tr><td>DCGAN</td><td>100-d z → 64 × 64 × 3; LeakyReLU(x) = max(x, 0.2x); ReLU in G with tanh output</td><td>21</td></tr>
<tr><td>ProGAN</td><td>start at 4 × 4, add layers to G and D up to 1024 × 1024 (CelebA-HQ)</td><td>22</td></tr>
<tr><td>StyleGAN mapping network</td><td>f: 8 MLP layers, z ∈ 𝒵 → w ∈ 𝒲 (512-d); synthesis starts from a learned constant 4 × 4 × 512</td><td>23</td></tr>
<tr><td>AdaIN</td><td>AdaIN(x<sub>i</sub>, y) = y<sub>s,i</sub> (x<sub>i</sub> − μ(x<sub>i</sub>)) / σ(x<sub>i</sub>) + y<sub>b,i</sub>; (y<sub>s</sub>, y<sub>b</sub>) = A<sub>ℓ</sub>(w) = M<sub>ℓ</sub>w + c<sub>ℓ</sub></td><td>24</td></tr>
<tr><td>Affine map A</td><td>M<sub>ℓ</sub> ∈ ℝ<sup>2C×512</sup>; 2C outputs; 18 maps at 1024², all reading the same w</td><td>24</td></tr>
<tr><td>Style mixing scales</td><td>coarse 4²–8² · middle 16²–32² · fine 64²–1024²</td><td>25</td></tr>
<tr><td>W+</td><td>(w<sub>1</sub>, …, w<sub>18</sub>) ∈ ℝ<sup>18×512</sup>; 𝒲 is the case w<sub>1</sub> = … = w<sub>18</sub></td><td>27</td></tr>
<tr><td>Weight demodulation</td><td>w′<sub>ijk</sub> = s<sub>i</sub> w<sub>ijk</sub>; w″<sub>ijk</sub> = w′<sub>ijk</sub> / √(Σ<sub>i,k</sub> w′<sub>ijk</sub>² + ε)</td><td>28</td></tr>
<tr><td>JSD saturation</td><td>disjoint supports → JSD(p ‖ q) = log 2, however far apart</td><td>30</td></tr>
<tr><td>R1 penalty</td><td>(γ/2) E<sub>x~data</sub>[‖∇<sub>x</sub>D(x)‖²] on real images only; StyleGAN: γ = 10</td><td>31</td></tr>
<tr><td>Lipschitz discriminator</td><td>‖D‖<sub>Lip</sub> ≤ 1: gradient penalty, spectral normalisation</td><td>60</td></tr>
<tr><td>FFHQ</td><td>70,000 aligned faces at 1024²; FID ≈ 2.8 (StyleGAN2)</td><td>33</td></tr>
<tr><td>SFace</td><td>CASIA-WebFace, 10,575 identities; 634K images, 60 per class; LFW 91.87 % (classification), 99.13 % (combined)</td><td>38</td></tr>
<tr><td>Inversion objective</td><td>w* = argmin<sub>w</sub> ‖x − G(w)‖² + λ·LPIPS(x, G(w))</td><td>45</td></tr>
<tr><td>Latent edit</td><td>w′ = w* + α n, x′ = G(w′), ‖n‖ = 1; conditional: n<sub>1</sub> − (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub></td><td>44, 46</td></tr>
<tr><td>Identity preservation</td><td>cos(e(x), e(x′)) above a verification threshold</td><td>47</td></tr>
</table></div>

## 7. Exercises

Answer before you open the lesson; bring your answers to the chat.

```exam
[easy] <strong>Explain.</strong> The GAN game: roles of G and D, what each maximises or minimises in <code>V(D, G)</code>, and what the equilibrium looks like <span class="cite">L05 pp.10–11</span>.
[easy] <strong>Describe.</strong> One GAN training iteration (alternating updates, k steps, frozen network) and what you monitor since there is no loss that simply goes down <span class="cite">L05 p.13</span>.
[hard] <strong>Evaluate.</strong> “The 1-D GAN example converges, so practical GANs converge.” Describe the four stages of the example, what the optimal-discriminator result does and does not guarantee, and how you monitor a real GAN <span class="cite">L05 pp.12–15</span>.
[hard] <strong>Discuss.</strong> Opportunities and risks of GAN-generated human data for privacy and fairness: retracted real data sets, non-existing people, memorisation, bias, misuse, and the checks that you run <span class="cite">L05 pp.36, 38, 40–41</span>.
```

## 8. Quick check

```mcq
Q: [easy] What does the discriminator D<sub>φ</sub> output?
- A class label for the identity of the face
- The probability that its input is a real image
- A reconstruction of the input image
A: 2
Why: D is a binary classifier <code>𝒳 → &#91;0, 1&#93;</code>: the probability that the input is real <span class="cite">L05 p.7</span>.

Q: [hard] For a fixed generator, what is the optimal discriminator?
- D&#42;(x) = p<sub>g</sub>(x) / (p<sub>data</sub>(x) + p<sub>g</sub>(x))
- D&#42;(x) = p<sub>data</sub>(x) · p<sub>g</sub>(x)
- D&#42;(x) = p<sub>data</sub>(x) / (p<sub>data</sub>(x) + p<sub>g</sub>(x))
A: 3
Why: <code>a log y + b log(1 − y)</code> peaks at <code>y = a/(a + b)</code> with <code>a = p<sub>data</sub></code>, <code>b = p<sub>g</sub></code>; it is ½ where the densities are equal <span class="cite">L05 p.12</span>.

Q: [easy] Which statement about the two paths into the discriminator is correct?
- D is trained on generated images only; G is trained on real images
- Both D and G are trained on real and generated images alike
- D is trained on both paths; G is trained only on the generated path
A: 3
Why: Two paths into one judge: real and generated faces both go through D; only the generated path trains G <span class="cite">L05 p.8</span>.
```

## 9. Further reading

Slides: lecture 05. Lesson <a href="../lessons/0005-l05-gans-keywords.html">0005</a> · cheat sheet <a href="../cheat-sheets/l05-gans.html">L05</a>.
