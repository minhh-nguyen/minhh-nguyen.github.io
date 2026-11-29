---
kind: lesson
course: HCSD
lecture: 05
topic: Generative adversarial networks
deck: L05
lesson: 0005
title: Generative adversarial networks, in 40 keywords
page_title: 0005 · Generative adversarial networks in keywords
subtitle: Drop the likelihood: a second network judges whether an image looks real. This lecture is the game, its failure modes, StyleGAN, and editing real faces.
win: You can explain the 40 keywords, write the minimax objective and derive the optimal discriminator and the JSD result, say why the non-saturating loss is used and what mode collapse is, describe StyleGAN's latent spaces, and walk through inversion plus latent editing of a real face. About 60 minutes.
cheat: l05-gans.html
slides: ../../slides/HCSD_Lecture05_Generative_Adversarial_Networks.pdf
prev: 0004-l04-vaes-keywords.html
prev_title: 0004 · VAEs and ELBO
footer: <p>Something unclear? Ask me in chat. Say “I don't get X” and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0006-l06-diffusion-keywords.html">0006 · Diffusion I</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
progress: yes
bank: 20
---

## 1 · The adversarial game

```keywords
gan | GAN | generative adversarial network | “A GAN replaces the hand-written likelihood with a learned critic: D tells G what ‘realistic’ means.” The VAE loss is a fixed formula (reconstruction and KL). A GAN has a <strong>generator</strong> <code>G<sub>θ</sub>: ℝ<sup>J</sup> → 𝒳</code>, <code>z ↦ x̃</code>, which maps noise <code>z ~ N(0, I)</code> to images, and a <strong>discriminator</strong> <code>D<sub>φ</sub>: 𝒳 → &#91;0, 1&#93;</code>, a binary classifier that outputs the probability that its input is a real image. The gradient of D’s verdict trains G. <span class="cite">L05 pp.3, 7</span> | Recap: VAE samples are often blurry. Today “drop the likelihood”: sharp, photorealistic faces <span class="cite">p.3</span>. Notation: θ belongs to G, φ to D <span class="cite">p.5</span>.
players | two players, two paths | differentiable players | G and D are neural networks, so the gradient of D’s output flows back through D into G. <strong>D is trained on both paths</strong> (real and generated); <strong>G only on the generated path</strong>. D update: maximise the probability of correctly classifying real and fake images. G update: maximise the probability that generated images are classified as real. D is not updated with G’s objective, and G is not updated with real-image samples directly. <span class="cite">L05 pp.8–9</span> | Memory line: “G generates, D judges.” G never sees a real image; it learns only through D’s gradient <span class="cite">p.11</span>.
equil | adversarial training and equilibrium | counterfeiter and police | G (counterfeiter) turns noise into images that look real; D (police) sees real and fake images and tries to tell them apart. <strong>Adversarial training</strong>: two networks with opposite objectives on the same data. <strong>Equilibrium</strong>: neither player can improve alone; for GANs <code>p<sub>g</sub> = p<sub>data</sub></code> and <code>D(x) = ½</code> everywhere. At the end D can, theoretically, only guess. <span class="cite">L05 p.10</span> | On the slide figure, p<sub>g</sub> moves onto p<sub>data</sub> and D becomes flat at ½ <span class="cite">p.10</span>.
minimax | minimax objective | value function V(D, G) | <code>min<sub>G</sub> max<sub>D</sub> V(D, G) = E<sub>x</sub>&#91;log D(x)&#93; + E<sub>z</sub>&#91;log(1 − D(G(z)))&#93;</code>, with <code>x ~ p<sub>data</sub></code>, <code>z ~ N(0, I)</code>. <strong>D maximises V</strong>: <code>D → 1</code> on real faces, <code>D → 0</code> on generated faces; this is binary cross-entropy with labels real = 1, fake = 0. <strong>G minimises V</strong>: G appears only in the second term and wants <code>D(G(z)) → 1</code>. <span class="cite">L05 p.11</span> | “One objective, two players.” Highest-value formula of the lecture: know both terms and who does what.
optd | optimal discriminator | D&#42; | For a fixed G and sufficient capacity: <code>D&#42;(x) = p<sub>data</sub>(x) / (p<sub>data</sub>(x) + p<sub>g</sub>(x))</code>. Reason: maximise <code>p<sub>data</sub> log D + p<sub>g</sub> log(1 − D)</code> at every <code>x</code>; <code>a log y + b log(1 − y)</code> peaks at <code>y = a/(a + b)</code>. <code>D&#42; = ½</code> where the two densities are equal. <span class="cite">L05 p.12</span> | It is not necessarily ½ everywhere unless the distributions match <span class="cite">p.12</span>.
jsd | JSD result | V(D&#42;, G) = −log 4 + 2·JSD | Plug D&#42; back in; with the mixture <code>m = ½(p<sub>data</sub> + p<sub>g</sub>)</code> each log splits off <code>−log 2</code>, giving <code>−log 4</code>; two KL terms remain: <code>V(D&#42;, G) = −log 4 + D<sub>KL</sub>(p<sub>data</sub> ‖ m) + D<sub>KL</sub>(p<sub>g</sub> ‖ m) = −log 4 + 2·JSD(p<sub>data</sub> ‖ p<sub>g</sub>)</code>. <code>JSD(p ‖ q) = ½ D<sub>KL</sub>(p ‖ m) + ½ D<sub>KL</sub>(q ‖ m)</code>: symmetric, <code>0 ≤ JSD ≤ log 2</code>. JSD ≥ 0 and = 0 only if <code>p<sub>g</sub> = p<sub>data</sub></code> ⇒ <code>min<sub>G</sub> V = −log 4</code>. <span class="cite">L05 p.12</span> | “The result describes the theoretical global optimum, not a guarantee of convergence during practical training.” Takeaway 1 <span class="cite">p.62</span>: with an optimal D, G minimises the JSD to the data.
iter | alternating updates | one training iteration | 1 sample <code>M</code> real faces and <code>M</code> codes <code>z ~ N(0, I)</code> · 2 update D (<code>k</code> steps, often <code>k = 1</code>): gradient <em>ascent</em> on <code>(1/M) Σ &#91;log D(x<sub>i</sub>) + log(1 − D(G(z<sub>i</sub>)))&#93;</code> · 3 sample new codes · 4 update G with D frozen: descent on <code>(1/M) Σ log(1 − D(G(z<sub>i</sub>)))</code>; in practice the non-saturating variant · 5 repeat. <code>φ ← φ + η∇<sub>φ</sub>V</code>, then <code>θ ← θ − η∇<sub>θ</sub>V</code>, each with the other network fixed. Two optimisers (often Adam), learning rates tuned separately. <span class="cite">L05 p.13</span> | “No loss that simply goes down: monitor samples and FID.” FID = Fréchet Inception Distance, lower is better <span class="cite">p.13</span> (Lecture 12).
implicit | implicit vs explicit generative model | VAE vs GAN | <strong>Implicit</strong>: you can sample <code>x ~ p<sub>g</sub></code> but cannot evaluate <code>p<sub>g</sub>(x)</code>, as the GAN. <strong>Explicit</strong>: defines <code>p<sub>θ</sub>(x)</code> or a bound on it, as the VAE. Slide table. Training signal: ELBO vs a learned discriminator. Encoder: yes vs none (needs inversion). Samples: often blurry vs sharp, photorealistic. Mode coverage: good vs risk of mode collapse. Training: stable, one loss vs a game that needs tricks. <span class="cite">L05 p.59</span> | “VAE: stable and covering, but blurry. GAN: sharp, but unstable. Diffusion (Lecture 6) tries to get both.”
```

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

Q: [hard] In the step from V(D&#42;, G) to the JSD, where does the constant −log 4 come from?
- p<sub>data</sub> + p<sub>g</sub> = 2m, so each of the two logs splits off −log 2
- The optimal discriminator equals ¼, so log ¼ appears once in V
- Each of the two KL terms contributes −log 2 when the densities differ
A: 1
Why: Step ②: with the mixture <code>m = ½(p<sub>data</sub> + p<sub>g</sub>)</code>, <code>p<sub>data</sub> + p<sub>g</sub> = 2m</code>, so each log splits off −log 2 and −log 2 − log 2 = −log 4; the two KL terms that remain give the JSD <span class="cite">L05 p.12</span>.
```

## 2 · Losses, instability and stabilising tricks

```keywords
oned | 1-D example | watching a GAN learn | Own run: GAN with 2-layer MLPs on 1-D data <code>N(1.5, 0.5²)</code>, non-saturating loss, Adam. Four stages: start (G far off, D leans towards the data); G moves to where D says “real”; overshoot (the game oscillates); equilibrium <code>p<sub>g</sub> ≈ p<sub>data</sub></code>, <code>D ≈ ½</code>. <code>p<sub>g</sub></code> is estimated from 5,000 samples. <span class="cite">L05 pp.14–15</span> | The slide warns: “an illustrative successful training trajectory. Practical GANs do not necessarily achieve the same convergence.”
sat | saturation and the non-saturating loss | −log D(G(z)) | Early in training the fakes are poor, so <code>D(G(z)) ≈ 0</code>, and the original loss <code>log(1 − D(G(z)))</code> is flat there: almost no gradient for G. <strong>Saturation</strong>: the gradient of a loss vanishes in the region where the model currently is. <strong>Fix</strong>: G maximises <code>log D(G(z))</code>, i.e. minimises <code>L<sub>G</sub> = −E<sub>z</sub>&#91;log D(G(z))&#93;</code>. Same fixed point, strong gradients while G is poor. Standard in practice. <span class="cite">L05 p.16</span> | Quiz answer: D rejects every fake with high confidence → G gets almost no gradient; the non-saturating loss fixes this <span class="cite">p.18</span>.
mode | mode collapse |  | G produces only a few kinds of faces (one pose, one identity), not the full diversity: <code>p<sub>g</sub></code> concentrates on a few modes of <code>p<sub>data</sub></code>; samples look good but lack diversity. “Mode collapse is not simply the generator producing one image or one identity. It refers to <em>insufficient coverage</em> of the modes of the target distribution.” Toy: target of 8 Gaussian modes; the GAN samples visit one mode at a time. <span class="cite">L05 p.17</span> | A minibatch-std layer in D counters it <span class="cite">p.22</span>. VAE side of the table: mode coverage is good <span class="cite">p.59</span>.
instab | instability | non-convergence | Losses oscillate and may never converge. D too strong → vanishing gradients for G. Simultaneous gradient steps in a two-player game can cycle around the equilibrium instead of reaching it. “GAN training is a game, not a minimisation.” Three causes (p.30): disjoint supports; vanishing or noisy gradients; a game, not a descent. <span class="cite">L05 pp.17, 30</span> | This is why the lecture adds a toolbox of tricks. Takeaway 2: “expect mode collapse and oscillation” <span class="cite">p.62</span>.
disjoint | disjoint supports | JSD saturation | Real and fake images lie near low-dimensional manifolds that almost never overlap: a perfect D exists. <strong>Support</strong>: the region where a distribution has non-zero density. <strong>JSD saturation</strong>: if p and q have disjoint supports, <code>JSD(p ‖ q) = log 2</code> however far apart they are: no signal about the distance. Original loss: vanishing gradient (<code>JSD → log 2</code>); non-saturating <code>−log D</code>: the gradient survives but is unstable. <span class="cite">L05 p.30</span> | Link to p.12: <code>V(D&#42;, G) = −log 4 + 2 log 2 = 0</code> in this case (computed in the calculations below).
toolbox | practitioner’s toolbox | three concepts | (1) <strong>Improve G’s gradients</strong>: non-saturating loss (DCGAN, StyleGAN). (2) <strong>Regularise D / critic</strong>: instance noise (noise on D’s inputs, annealed to 0); R1 penalty (<code>‖∇<sub>x</sub>D(x)‖²</code> on real images); spectral normalisation (divide each W by its largest singular value; SNGAN, BigGAN). (3) <strong>Training dynamics</strong>: progressive growing (ProGAN, StyleGAN); minibatch standard deviation (D sees how varied the batch is); adaptive augmentation (augment every image D sees, adaptively; StyleGAN2-ADA). <strong>TTUR</strong>: D and G use different learning rates. <span class="cite">L05 p.31</span> | Heusel et al. prove convergence to a local equilibrium under assumptions <span class="cite">p.31</span>. The slide’s references include WGAN and WGAN-GP (Arjovsky 2017, Gulrajani 2017); the slides give no WGAN-GP formula.
r1 | R1 penalty | gradient penalty | <code>(γ/2) E<sub>x~data</sub>&#91;‖∇<sub>x</sub>D(x)‖²&#93;</code>: penalises a steep D, on <strong>real images only</strong>; <code>γ</code> is a weight (StyleGAN: <code>γ = 10</code>). “Local regularization around real data.” <span class="cite">L05 p.31</span> | Used in StyleGAN 1–3. The key-concepts slide calls it the “gradient penalty (R1)” <span class="cite">p.61</span>.
lip | Lipschitz discriminator | keep D smooth | “How do we keep it stable? <code>‖D‖<sub>Lip</sub> ≤ 1</code>: gradient penalty, spectral normalisation.” Key concept: keep D smooth so that G gets useful gradients (gradient penalty (R1), spectral normalisation). Takeaway 4: training tricks, gradient penalties and spectral normalisation give G useful gradients. <span class="cite">L05 pp.60–62</span> | Pairs with the unstable-training causes on p.30: D must not be able to separate real from fake with a steep, perfect decision.
```

```mcq
Q: [easy] Early in training D rejects every fake with high confidence. What happens with the original generator loss log(1 − D(G(z)))?
- G gets almost no gradient: the loss saturates
- G learns fastest, because its error is largest
- D and G immediately reach the equilibrium
A: 1
Why: With <code>D(G(z)) ≈ 0</code> the curve is flat; the non-saturating loss <code>−log D(G(z))</code> fixes this <span class="cite">L05 pp.16, 18</span>.

Q: [hard] Real and generated images have disjoint supports. What is JSD(p<sub>data</sub> ‖ p<sub>g</sub>) and what does that mean for G?
- It is 0, so D cannot tell them apart
- It is log 2 however far apart they are: no signal about the distance
- It grows with the distance, so G always gets a strong gradient
A: 2
Why: JSD saturates at <code>log 2</code> for disjoint supports; a perfect D exists and G gets vanishing or noisy gradients <span class="cite">L05 p.30</span>.

Q: [easy] What is TTUR in GAN training?
- Training D and G on two separate real data sets
- Using different learning rates for D and G
- Updating G twice as often as D in every iteration
A: 2
Why: TTUR: D and G use different learning rates; Heusel et al. prove convergence to a local equilibrium under assumptions <span class="cite">L05 p.31</span>.

Q: [hard] A near-perfect D separates real and fake images with disjoint supports. How do the two generator losses behave?
- Original loss: strong gradient; non-saturating loss: vanishing gradient
- Both losses keep giving G a strong and stable gradient
- Original: vanishing gradient; non-saturating: gradient survives, unstable
A: 3
Why: Original <code>log(1 − D)</code>: vanishing gradient (JSD → log 2). Non-saturating <code>−log D</code>: the gradient survives but is unstable <span class="cite">L05 p.30</span>.
```

## 3 · GAN architectures: DCGAN to StyleGAN2

```keywords
timeline | from 2014 to StyleGAN2 | faces at a glance | 2014 GAN: 48 × 48 grey faces, MLPs and the adversarial game. 2015 DCGAN: 64 × 64, all-convolutional G and D. 2017 ProGAN: 1024 × 1024, grow the resolution during training. 2018 StyleGAN: 1024 × 1024, mapping network and a style per layer. 2019 StyleGAN2: weight demodulation, no droplets. “Seven years, over 400× more pixels: better architectures and training tricks, the same adversarial game.” <span class="cite">L05 p.20</span> | Check: 1024² / 48² ≈ 455, so “over 400×” (computed below).
dcgan | DCGAN | convolutional GANs | Guidelines: strided convolutions instead of pooling (D); transposed convolutions to up-sample (G); batch normalisation in G and D; no fully connected hidden layers; ReLU in G (tanh output), LeakyReLU in D. The 100-d <code>z</code> is projected and up-sampled to 64 × 64 × 3. <code>LeakyReLU = max(x, 0.2x)</code>: keeps a small gradient for negative inputs. A transposed convolution with stride <code>s</code> enlarges the feature map by a factor <code>s</code>. <span class="cite">L05 p.21</span> | “DCGAN = the CNN recipe of Lecture 2 for GANs: the first stable, convolutional baseline.”
progan | progressive growing | ProGAN | Train at 4 × 4, then repeatedly double the resolution by adding layers to both G and D; new layers fade in smoothly. Learn the coarse structure first (face shape, pose), then details (hair, skin). First 1024 × 1024 faces (CelebA-HQ). A minibatch std layer in D counters mode collapse. <span class="cite">L05 p.22</span> | “Coarse to fine: growing both networks makes high-resolution faces trainable.”
stylegan | StyleGAN | style-based generator | Three changes. <strong>Mapping network</strong> <code>f</code>: 8 MLP layers map <code>z ∈ 𝒵</code> to <code>w ∈ 𝒲</code> (512-d); it learns a more suitable, less entangled intermediate latent. <strong>Styles</strong>: <code>A</code> turns <code>w</code> into a per-channel scale and bias; AdaIN applies them. <strong>Noise inputs</strong> <code>B</code>: per-pixel noise for stochastic details (hair strands, freckles). The synthesis network starts from a <strong>learned constant 4 × 4 × 512</strong>, not from <code>z</code>. <span class="cite">L05 p.23</span> | “StyleGAN controls each layer with a style derived from w, instead of feeding z only at the input.”
adain | AdaIN | adaptive instance normalisation | <code>AdaIN(x<sub>i</sub>, w) = y<sub>s,i</sub> (x<sub>i</sub> − μ(x<sub>i</sub>)) / σ(x<sub>i</sub>) + y<sub>b,i</sub></code>, with <code>(y<sub>s</sub>, y<sub>b</sub>) = A<sub>ℓ</sub>(w) = M<sub>ℓ</sub>w + c<sub>ℓ</sub></code>. Two steps: 1 normalise each feature map (mean 0, std 1); 2 multiply by <code>y<sub>s,i</sub></code>, add <code>y<sub>b,i</sub></code>. The learned affine map <code>A</code> is one fully connected layer without activation per AdaIN layer, <code>M<sub>ℓ</sub> ∈ ℝ<sup>2C×512</sup></code>: <code>2C</code> numbers, a scale and a bias per channel. 18 maps at 1024², all reading the same <code>w</code>, trained with G by the GAN loss. <span class="cite">L05 pp.23–24</span> | Instance normalisation: each channel of each image with its own mean and standard deviation. It is the source of StyleGAN2’s droplets (below).
mixing | style mixing | coarse, middle, fine | Generate with <code>w<sub>1</sub></code> for some layers and <code>w<sub>2</sub></code> for the rest. Coarse styles (4²–8²): pose, face shape, eyeglasses. Middle (16²–32²): facial features, hair style, eyes open or closed. Fine (64²–1024²): colour scheme, micro-structure, skin tone. Caution: the style parameters are not directly semantic labels; semantic attributes emerge from the learned representation and can be manipulated through latent directions. <span class="cite">L05 p.25</span> | “Different layers, different attributes”: the basis of W+ and face editing.
spaces | latent spaces Z, W and W+ | entanglement | <strong>𝒵</strong>: <code>z ~ N(0, I)</code>, 512-d, fixed shape, so G must warp it around missing combinations: attributes get entangled. <strong>𝒲</strong>: <code>w = f(z)</code>, 512-d, learned, so W can follow the data: smoother interpolation, more linearly separable attributes. <strong>𝒲+</strong>: <code>(w<sub>1</sub>, …, w<sub>18</sub>) ∈ ℝ<sup>18×512</sup></code>, one <code>w</code> per layer; 𝒲 is the special case <code>w<sub>1</sub> = … = w<sub>18</sub></code>. 𝒲+ is more expressive and used for inversion, but it can reduce editability and may give codes outside the usual latent distribution. <strong>Entanglement</strong>: moving along one direction changes several attributes (hair length and gender). <span class="cite">L05 p.27</span> | “Z is fixed and must warp, W is learned and flatter, W+ gives each layer its own w: more expressive, less constrained.”
sg2 | StyleGAN2 | weight demodulation | Cause of droplet artefacts: AdaIN normalises each feature map separately and G learns to sneak signal strength past it with a strong local spike, which shows up as a droplet. Fixes: <strong>weight demodulation</strong> replaces AdaIN (<code>w′<sub>ijk</sub> = s<sub>i</sub> w<sub>ijk</sub></code>, then <code>w″<sub>ijk</sub> = w′<sub>ijk</sub> / √(Σ<sub>i,k</sub> w′<sub>ijk</sub>² + ε)</code>): adjust the convolution weights instead of normalising feature maps; <strong>no progressive growing</strong> (skip and residual connections); <strong>path length regularisation</strong>: a fixed-size step in 𝒲 causes a fixed-size change in the image, smoother 𝒲. <span class="cite">L05 p.28</span> | “StyleGAN2 removes the droplets with weight demodulation and makes W smoother.” StyleGAN2-ADA appears again in SFace and IDnet <span class="cite">pp.38–39</span>.
```

```mcq
Q: [easy] Which statement matches the DCGAN guidelines?
- Pooling layers in D and fully connected hidden layers
- Sigmoid activations in G and ReLU in D
- Transposed convolutions in G, strided convolutions in D
A: 3
Why: Strided convolutions instead of pooling (D), transposed convolutions to up-sample (G), no fully connected hidden layers, ReLU in G, LeakyReLU in D <span class="cite">L05 p.21</span>.

Q: [hard] Why does StyleGAN2 replace AdaIN by weight demodulation?
- AdaIN’s per-map normalisation lets G hide signal in a local spike: droplets
- AdaIN needs a separate mapping network for every layer of G
- AdaIN removes the per-pixel noise that gives fine detail
A: 1
Why: The spike appears as a droplet; adjusting the convolution weights controls the output without normalising feature maps <span class="cite">L05 p.28</span>.

Q: [easy] How does progressive growing (ProGAN) train the networks?
- Starts at 1024 × 1024 and shrinks the images step by step
- Adds layers to the generator only, with D fixed at 4 × 4
- Starts at 4 × 4 and adds layers to both G and D up to 1024 × 1024
A: 3
Why: Training starts at 4 × 4; layers are added to G and D step by step, coarse structure first, then details <span class="cite">L05 p.22</span>.

Q: [hard] In style mixing, a face keeps source A’s colour scheme and skin tone but takes pose, face shape and eyeglasses from source B. Which layers use B’s w?
- B for the fine layers (64² – 1024²), A for the coarse layers (4² – 8²)
- B for the coarse layers (4² – 8²), A for the fine layers (64² – 1024²)
- B for the middle layers (16² – 32²), A for all the remaining layers
A: 2
Why: Coarse styles (4² – 8²): pose, face shape, eyeglasses, taken from source B. Fine styles (64² – 1024²): colour scheme and micro-structure such as skin tone <span class="cite">L05 p.25</span>.
```

## 4 · GANs for human data

```keywords
ffhq | FFHQ and high-fidelity faces | uncurated samples | FFHQ (Flickr-Faces-HQ): 70,000 aligned face images at 1024 × 1024, varied in age, ethnicity and accessories, released with StyleGAN. Architecture: StyleGAN, StyleGAN2. Quality: FID ≈ 2.8 on FFHQ (StyleGAN2). Uses: face data sets of non-existing people, augmentation and demographic balancing, test data for face recognition and detection. But identities are not controlled and FFHQ biases are inherited. <strong>Uncurated samples</strong>: random samples shown without selection, the honest way to show quality. <span class="cite">L05 p.33</span> | “Good data + StyleGAN = photorealistic faces; identity control and bias need extra work.”
control | controllable faces | DiscoFaceGAN · GAN-Control | <strong>DiscoFaceGAN</strong>: separate latents for identity, expression, illumination, pose, learned by imitating a 3D face model (3DMM coefficients) plus contrastive pairs; losses: adversarial, imitative and contrastive. <strong>GAN-Control</strong>: one latent sub-vector per attribute, disentangled by contrastive losses; attribute encoders map values such as “40 years” or “20° yaw” to latents. <strong>Disentangled control</strong>: each latent part changes one attribute while the identity stays fixed. <span class="cite">L05 pp.34–35</span> | “A 3D face model teaches the GAN which latent controls what”: the hybrid route of Lecture 1.
frneeds | what face recognition needs | identity label | Large FR datasets (MS-Celeb-1M, VGGFace2) were retracted over privacy and consent concerns. An FR dataset needs: many identities that are clearly different (<strong>inter-class separability</strong>); many images per identity with realistic variation (pose, age, expression, light; <strong>intra-class variation</strong>); weak identity leakage from the GAN’s training data. The catch: an unconditional GAN gives random faces <strong>without identity labels</strong>, which classification losses such as ArcFace (Lecture 3) need. <span class="cite">L05 p.36</span> | “FR needs identities, not just faces.” Privacy motivation links to Lecture 1.
synface | SynFace and USynthFace | labels or no labels | <strong>SynFace</strong> (labels): identity latent = label; <strong>identity mixup</strong> interpolates the identity latents (and labels) of two synthetic identities to enrich intra-class variation; domain mixup adds a few real images; margin loss. <strong>USynthFace</strong> (no labels): contrastive learning between two augmented views of the same synthetic instance (MoCo-style), GAN-based plus RandAugment. <span class="cite">L05 p.37</span> | “With or without labels: GAN faces can train FR by classification or contrastive learning.”
sface | SFace | class-conditional GAN | <strong>Class-conditional GAN</strong>: <code>G(z, c)</code> and <code>D(x, c)</code> receive the class label <code>c</code>, here one identity. SFace trains StyleGAN2-ADA on the identity labels of CASIA-WebFace (10,575 identities); one class = one synthetic identity: 634K images, 60 per class. Privacy: identity leakage and memorisation were evaluated empirically. FR training: classification, knowledge transfer from a pretrained FR model, or both. LFW: 91.87 % (classification), 99.13 % (combined). <span class="cite">L05 p.38</span> | “Labelled data for face recognition without real faces.” 10,575 × 60 = 634,500 ≈ 634K.
idnet | IDnet | third player for identity | Conditional GAN as in SFace plus a <strong>third player ID-3</strong>: an FR network with a margin-based loss (angular margin such as ArcFace or CosFace). G, D (real or fake?) and ID-3 (which identity?) are trained together. G must make faces that ID-3 assigns to the right identity. Result: more separable identities, realistic variation, very low similarity to training identities. <span class="cite">L05 p.39</span> | “IDnet adds an identity judge to the game: the generator learns identity-separable faces.”
overview | synthetic FR methods at a glance | table | DiscoFaceGAN (2020): StyleGAN + 3D face model, separate identity latent. GAN-Control (2021): StyleGAN + contrastive learning, identity sub-vector + attribute encoders. SynFace (2021): DiscoFaceGAN, identity latent + identity mixup. SFace (2022): class-conditional StyleGAN2-ADA, one class = one identity. USynthFace (2023): DiscoFaceGAN, each instance + augmentations. IDnet (2023): StyleGAN2-ADA + ID-3, identity player in the game. <strong>Synthetic-based FR</strong>: face recognition trained fully or mainly on generated images. Check: verify that synthetic identities cannot be linked to the GAN’s training identities. <span class="cite">L05 p.40</span> | “GANs became sources of labelled, privacy-friendlier face recognition data.”
risks | opportunities and risks | memorisation | Opportunities: unlimited, label-free face and body images; privacy (non-existing people, if nothing is memorised); controlled variation (pose, age, expression via latent editing); balancing under-represented groups. Risks and limits: <strong>identity</strong> (hard to make many images of the same synthetic person); <strong>memorisation</strong> (the generator reproduces near-copies of training images; samples can resemble training identities); <strong>bias</strong> (inherits the demographics of FFHQ or CelebA); <strong>misuse</strong> (realistic fakes and deepfakes, Lecture 9). <span class="cite">L05 p.41</span> | “GAN faces are realistic, but not automatically private or fair: check identity leakage and bias.”
```

```mcq
Q: [easy] In SFace, what is one class of the class-conditional GAN?
- One attribute, such as age or pose
- One synthetic identity
- One real photograph from CASIA-WebFace
A: 2
Why: One class = one synthetic identity; 634K images, 60 per class <span class="cite">L05 p.38</span>.

Q: [hard] What is the role of the third player ID-3 in IDnet?
- An FR network with a margin loss: G must make faces assigned to the right identity
- A second discriminator that only checks the image resolution
- An encoder that inverts real faces into the latent space
A: 1
Why: G, D and ID-3 are trained together; this gives more separable identities <span class="cite">L05 p.39</span>.

Q: [easy] What does an unconditional GAN lack that classification losses such as ArcFace need for face recognition training?
- Identity labels: it gives random faces without them
- Photorealism: its faces are too blurry to be recognised
- Resolution: it cannot produce more than 64 × 64 pixels
A: 1
Why: An unconditional GAN gives random faces without identity labels; FR needs identities, not just faces <span class="cite">L05 p.36</span>.

Q: [hard] Which pairing of methods is correct?
- SynFace: contrastive learning on augmented views; USynthFace: identity mixup with labels
- SynFace: identity latent as label plus identity mixup; USynthFace: contrastive learning without labels
- SynFace: no labels, MoCo-style training; USynthFace: one class per identity of CASIA-WebFace
A: 2
Why: SynFace (labels): identity latent = label, identity mixup blends two identities. USynthFace (no labels): contrastive learning between two augmented views of the same synthetic instance <span class="cite">L05 p.37</span>.
```

## 5 · Latent editing and inversion

```keywords
arith | latent direction | latent arithmetic | Attributes correspond to directions in the latent space; adding a direction adds the attribute. <strong>Latent direction</strong>: a vector <code>n</code> with <code>‖n‖ = 1</code>; the edit <code>z′ = z + α n</code> changes one attribute. Vector arithmetic: the mean code of smiling women − neutral women + neutral men decodes to a smiling man (Radford et al., DCGAN). Open questions: how to find directions, and how to edit a real photo. <span class="cite">L05 p.43</span> | “Directions in latent space are attributes: the basis of all GAN editing.”
inv | GAN inversion | find the code of a real face | Finding a latent code <code>w&#42;</code> with <code>G(w&#42;) ≈ x</code> for a given real image <code>x</code>. Why: G maps codes to images only; a real photo has no code yet. <strong>Optimisation</strong>: <code>w&#42; = argmin<sub>w</sub> ‖x − G(w)‖² + λ·LPIPS(x, G(w))</code>, gradient descent on <code>w</code> per image: accurate, but slow (minutes). <strong>Encoder</strong> <code>E: x ↦ w</code> (pSp, e4e): trained once, one forward pass, fast, less exact. <strong>Hybrid</strong>: encoder plus a few optimisation steps. LPIPS: a perceptual distance, the difference of deep-network features. <span class="cite">L05 pp.44–45</span> | The VAE has an encoder for free; a GAN needs inversion <span class="cite">p.59</span>.
three | editing a real image in three steps | invert, manipulate, generate | ① <strong>Invert</strong>: find <code>w&#42; ∈ 𝒲</code> with <code>G(w&#42;) ≈ x</code>. ② <strong>Manipulate</strong>: <code>w′ = w&#42; + α n</code>. ③ <strong>Generate</strong>: <code>x′ = G(w′)</code>. Why edit in 𝒲: an attribute change is a simple move of <code>w</code>. <strong>Edit strength α</strong>: the scalar step along <code>n</code>; too large a step causes artefacts or changes the identity. <span class="cite">L05 pp.44, 47</span> | “Edit a real face in three steps: invert it to w, move w, generate the new image.”
ifg | InterFaceGAN | attribute = hyperplane | Find <code>n</code> (supervised): label generated faces with an attribute classifier, train a <strong>linear SVM in 𝒲</strong>; <code>n</code> = the normal of its hyperplane. Edit: <code>w′ = w + α n</code>. <strong>Linear separability</strong>: an attribute can be predicted by a hyperplane <code>nᵀw + b = 0</code> in the latent space. Edits shown: age, eyeglasses, gender, pose, smile. <span class="cite">L05 p.46</span> | “Attribute = hyperplane, edit = move along its normal.”
cond | conditional editing | project out correlated attributes | Age and glasses are correlated. To edit attribute 1 and leave attribute 2 unchanged, remove the component of <code>n<sub>1</sub></code> along <code>n<sub>2</sub></code>: edit with <code>n<sub>1</sub> − (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub></code>. Conditional editing removes side effects. <span class="cite">L05 p.46</span> | It is a projection, the same idea as removing one component from a vector.
pipe | invert–move–check pipeline | distortion vs editability | 1 <strong>Invert</strong> with an encoder (e4e) or optimisation; choose 𝒲 or 𝒲+ by the <strong>distortion–editability trade-off</strong>. 2 <strong>Move</strong> along a direction <code>n</code> (e.g. from InterFaceGAN) with step <code>α</code>. 3 <strong>Check</strong>: same person? Compare face embeddings of <code>x</code> and <code>x′</code> (Lecture 3); attribute changed? Use a classifier. Identity preservation: <code>cos(e(x), e(x′))</code> above a verification threshold, with <code>e</code> an FR embedding. <span class="cite">L05 pp.27, 47</span> | Takeaway 5: invert into 𝒲 / 𝒲+, move along n, check that the identity is kept <span class="cite">p.62</span>.
exface | ExFaceGAN | identity directions | InterFaceGAN for identity. Works with any pretrained GAN (StyleGAN2-ADA, StyleGAN3, GAN-Control): label sampled codes by FR similarity to a reference, train an SVM to get an <strong>identity boundary</strong>: a hyperplane between codes whose faces match or do not match the reference identity. Positive side = new images of the same person; negative side = other people. <span class="cite">L05 p.48</span> | “Many images of one synthetic person from any pretrained GAN”: answers the identity-consistency limit of p.41.
recipe | the whole GAN recipe | putting it together | How is a face made? <code>x̃ = G<sub>θ</sub>(z)</code>, <code>z ~ N(0, I)</code> (generator). How is it judged? <code>D<sub>φ</sub>(x) ∈ &#91;0, 1&#93;</code> (discriminator). How do we train? <code>min<sub>G</sub> max<sub>D</sub> E<sub>x</sub>&#91;log D(x)&#93; + E<sub>z</sub>&#91;log(1 − D(G(z)))&#93;</code> (both, alternating). How do we keep it stable? <code>‖D‖<sub>Lip</sub> ≤ 1</code>: gradient penalty, spectral normalisation. How do we edit a real face? <code>w&#42; = argmin<sub>w</sub> ‖x − G(w)‖</code>, <code>x′ = G(w&#42; + α n)</code> (encoder + generator). <span class="cite">L05 p.60</span> | “A GAN is a generator trained by a learned critic; StyleGAN adds a controllable latent space for editing.” Next: diffusion <span class="cite">p.64</span>.
```

<div class="key"><strong>Five takeaways</strong> <span class="cite">L05 p.62</span><br/>1 A GAN is a game: G turns noise into images, D tells real from fake; with an optimal D, G minimises the JSD to the data.<br/>2 Use the non-saturating loss and expect mode collapse and oscillation: training is a game, not a descent.<br/>3 Architecture matters: DCGAN → StyleGAN 1–3 made faces photorealistic; identity-aware GANs (SFace, IDnet, ExFaceGAN) make them FR training data.<br/>4 Keep D smooth: training tricks, gradient penalties and spectral normalisation give G useful gradients.<br/>5 Edit real faces by inversion + directions: invert into 𝒲 / 𝒲+, move along a direction n, check that the identity is kept.</div>

```mcq
Q: [easy] What is GAN inversion?
- Finding a latent code w&#42; with G(w&#42;) ≈ x for a given real image x
- Swapping the roles of the generator and the discriminator
- Training G on the labels that D predicts for real faces
A: 1
Why: A GAN maps codes to images only; a real photo has no code until it is inverted <span class="cite">L05 pp.44–45</span>.

Q: [hard] An age direction n<sub>1</sub> is correlated with a glasses direction n<sub>2</sub>. Which edit direction changes age but leaves glasses unchanged?
- n<sub>1</sub> + (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub>
- n<sub>1</sub> · n<sub>2</sub>, the product of both directions
- n<sub>1</sub> − (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub>
A: 3
Why: Conditional manipulation removes the component of n<sub>1</sub> along n<sub>2</sub> <span class="cite">L05 p.46</span>.

Q: [easy] In the inversion objective, what does the LPIPS term measure?
- A perceptual distance between deep-network features of x and G(w)
- The pixel-wise squared error between x and the output G(w)
- The classification loss of the discriminator on the real image x
A: 1
Why: <code>w&#42; = argmin<sub>w</sub> ‖x − G(w)‖² + λ·LPIPS(x, G(w))</code>; LPIPS is a perceptual distance, the difference of deep network features of two images <span class="cite">L05 p.45</span>.

Q: [hard] How does ExFaceGAN obtain many new images of one synthetic person from a pretrained GAN?
- It fine-tunes the generator on one identity until it reproduces that person
- It adds a third player ID-3 with a margin loss and retrains the GAN
- It labels sampled codes by FR similarity to a reference and trains an SVM
A: 3
Why: ExFaceGAN = InterFaceGAN for identity: the SVM gives an identity boundary; positive side = new images of the same person, negative side = other people; any pretrained GAN works <span class="cite">L05 p.48</span>.
```

<h2 id="recall">6 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
GAN | G maps noise to images, D outputs P(real); D is the learned loss.
two players, two paths | D sees real + fake; G learns only through D’s gradient.
adversarial training and equilibrium | Opposite objectives; equilibrium: p<sub>g</sub> = p<sub>data</sub>, D = ½.
minimax objective | D maximises, G minimises; two log terms.
optimal discriminator | D&#42; = p<sub>data</sub> / (p<sub>data</sub> + p<sub>g</sub>); ½ where equal.
JSD result | With a perfect D, G minimises JSD; optimum p<sub>g</sub> = p<sub>data</sub>, V = −log 4.
alternating updates | Train D, then G with D frozen; two optimisers; watch samples and FID.
implicit vs explicit generative model | Implicit: sample, no density. VAE stable but blurry; GAN sharp but unstable.
1-D example | D points the way, G follows; D ends near ½; not guaranteed in practice.
saturation and the non-saturating loss | Use −log D(G(z)): same goal, useful gradients while fakes are poor.
mode collapse | p<sub>g</sub> covers only a few modes: good-looking but repetitive.
instability | Oscillation, cycling, D too strong; a game, not a descent.
disjoint supports | No overlap → JSD = log 2, no distance signal, perfect D.
practitioner’s toolbox | Better G gradients; regularise D; healthy dynamics (growing, minibatch std, ADA).
R1 penalty | (γ/2)·E‖∇<sub>x</sub>D(x)‖² on real images; γ = 10 in StyleGAN.
Lipschitz discriminator | ‖D‖<sub>Lip</sub> ≤ 1 via gradient penalty or spectral norm.
from 2014 to StyleGAN2 | 48×48 → 1024×1024; same game, better architecture and tricks.
DCGAN | Strided conv (D), transposed conv (G), BatchNorm, ReLU/LeakyReLU.
progressive growing | 4×4 first, add layers to G and D; coarse then fine.
StyleGAN | Mapping network, a style per layer via AdaIN, noise, learned constant input.
AdaIN | Normalise each map, then write a learned scale and bias from w.
style mixing | Early layers: pose and shape; middle: features and hair; late: colour.
latent spaces Z, W and W+ | Z fixed Gaussian, W learned, W+ one w per layer (18 × 512).
StyleGAN2 | Weight demodulation replaces AdaIN; no growing; path-length regulariser.
FFHQ and high-fidelity faces | FFHQ 70,000 faces; FID ≈ 2.8; identities uncontrolled, bias inherited.
controllable faces | Separate latents per attribute; 3D model or encoders give explicit control.
what face recognition needs | Separable identities, varied images per identity, no leakage, labels.
SynFace and USynthFace | SynFace: identity latent as label + mixup. USynthFace: contrastive, no labels.
SFace | One class = one synthetic identity; 634K images; LFW 99.13 % combined.
IDnet | G, D and an identity player ID-3 with a margin loss.
synthetic FR methods at a glance | From faces to identities: controllable, labelled, privacy-friendlier data.
opportunities and risks | Realistic but not automatically private or fair: leakage, bias, misuse.
latent direction | Attribute = direction n; edit z′ = z + αn.
GAN inversion | Find w&#42; with G(w&#42;) ≈ x: optimisation (slow, exact) or encoder (fast).
editing a real image in three steps | Invert to w&#42;, move w&#42; + αn, generate G(w′).
InterFaceGAN | Classifier-labelled codes, linear SVM, n = hyperplane normal.
conditional editing | n<sub>1</sub> − (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub> edits attribute 1 only.
invert–move–check pipeline | Invert, move, then verify identity with FR embeddings and an attribute classifier.
ExFaceGAN | SVM identity boundary in latent space: same person on the positive side.
the whole GAN recipe | Make: G(z). Judge: D(x). Train: minimax. Stabilise: Lipschitz D. Edit: invert + αn.
```

<h2 id="tf">7 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
F | [easy] The generator is trained directly on real face images. | False. G never sees a real image; it learns only through D’s gradient <span class="cite">L05 p.11</span>.
T | [easy] At the equilibrium of the game, p<sub>g</sub> = p<sub>data</sub> and D(x) = ½. | True. Neither player can improve alone <span class="cite">L05 p.10</span>.
F | [easy] Mode collapse simply means the generator outputs one single image. | False. It refers to insufficient coverage of the modes of the target distribution, not simply one image or identity <span class="cite">L05 p.17</span>.
F | [easy] The StyleGAN synthesis network starts from the latent code z. | False. It starts from a learned constant 4 × 4 × 512 <span class="cite">L05 p.23</span>.
T | [easy] In practice G minimises the non-saturating loss −log D(G(z)). | True. Same fixed point, strong gradients while the fakes are poor <span class="cite">L05 p.16</span>.
T | [easy] In one training iteration, the generator is updated while the discriminator is frozen. | True. Step 4: update G with D frozen; the D update (step 2) is done with G frozen <span class="cite">L05 p.13</span>.
F | [easy] The StyleGAN mapping network f maps w ∈ 𝒲 to z ∈ 𝒵 with 8 MLP layers. | False. The direction is the other way round: <code>f: 𝒵 → 𝒲, z ↦ w</code>, an 8-layer MLP with 512-d output <span class="cite">L05 p.23</span>.
T | [easy] FFHQ contains 70,000 aligned face images at 1024 × 1024. | True. FFHQ = Flickr-Faces-HQ, released with StyleGAN <span class="cite">L05 p.33</span>.
F | [easy] The noise inputs B of StyleGAN set the global pose of the face. | False. They are per-pixel noise for stochastic details such as hair strands and freckles; pose comes from the coarse styles <span class="cite">L05 pp.23, 25</span>.
T | [easy] FID is the Fréchet Inception Distance between real and generated images; lower is better. | True. No GAN loss simply goes down, so one monitors samples and FID (Lecture 12) <span class="cite">L05 p.13</span>.
T | [hard] With a perfect discriminator, V(D&#42;, G) = −log 4 + 2·JSD(p<sub>data</sub> ‖ p<sub>g</sub>), so its minimum −log 4 is reached at p<sub>g</sub> = p<sub>data</sub>. | True. JSD ≥ 0, and = 0 only if the distributions match <span class="cite">L05 p.12</span>.
F | [hard] The −log 4 optimum guarantees that practical GAN training converges. | False. It describes the theoretical global optimum, not a guarantee of convergence during practical training <span class="cite">L05 p.12</span>.
T | [hard] If real and fake images have disjoint supports, JSD(p ‖ q) = log 2 however far apart they are. | True. No signal about the distance: a perfect D exists <span class="cite">L05 p.30</span>.
F | [hard] The R1 penalty is computed on the generated images only. | False. R1 is applied on real images only: <code>(γ/2) E<sub>x~data</sub>&#91;‖∇<sub>x</sub>D(x)‖²&#93;</code> <span class="cite">L05 p.31</span>.
T | [hard] 𝒲+ is more expressive than 𝒲, but it can reduce editability. | True. One w per layer: good for inversion, but codes may leave the typical latent distribution <span class="cite">L05 p.27</span>.
F | [hard] StyleGAN2’s weight demodulation normalises the feature maps after each convolution, as AdaIN does. | False. It adjusts the convolution weights themselves instead of normalising feature maps: scale the weights by the style, then demodulate them <span class="cite">L05 p.28</span>.
F | [hard] With disjoint supports, the non-saturating loss −log D gives G a gradient that survives and is also stable. | False. The gradient survives but is unstable; the original <code>log(1 − D)</code> has a vanishing gradient <span class="cite">L05 p.30</span>.
T | [hard] The optimal discriminator is ½ at a point where p<sub>data</sub>(x) = p<sub>g</sub>(x), but it is not ½ everywhere unless p<sub>g</sub> = p<sub>data</sub>. | True. <code>D&#42; = p<sub>data</sub> / (p<sub>data</sub> + p<sub>g</sub>)</code> is ½ only where the two densities are equal <span class="cite">L05 p.12</span>.
T | [hard] StyleGAN style parameters are not directly semantic labels such as age or gender; attributes are edited through latent directions. | True. The style parameters are learned; semantic attributes emerge from the learned representation and can be manipulated through appropriate latent directions <span class="cite">L05 p.25</span>.
F | [hard] Because GAN faces show non-existing people, they are automatically private and free of bias. | False. Not automatically private or fair: samples can resemble training identities (memorisation) and the demographics of FFHQ or CelebA are inherited; check leakage and bias <span class="cite">L05 p.41</span>.
```

<h2 id="whatis">8 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] a GAN? | A generator <code>G<sub>θ</sub>: ℝ<sup>J</sup> → 𝒳</code> that maps noise to images, trained against a discriminator <code>D<sub>φ</sub>: 𝒳 → &#91;0, 1&#93;</code> that outputs the probability that an image is real. The hand-written likelihood is replaced by a learned critic <span class="cite">L05 p.7</span>.
[easy] the minimax value function? | <code>min<sub>G</sub> max<sub>D</sub> E<sub>x</sub>&#91;log D(x)&#93; + E<sub>z</sub>&#91;log(1 − D(G(z)))&#93;</code>. D maximises it (real → 1, fake → 0, binary cross-entropy); G minimises it by making <code>D(G(z)) → 1</code> <span class="cite">L05 p.11</span>.
[easy] the non-saturating generator loss, and why is it used? | <code>L<sub>G</sub> = −E<sub>z</sub>&#91;log D(G(z))&#93;</code>. Early on <code>D(G(z)) ≈ 0</code> and <code>log(1 − D(G(z)))</code> is flat: almost no gradient. Same fixed point, strong gradients while G is poor <span class="cite">L05 p.16</span>.
[easy] mode collapse? | <code>p<sub>g</sub></code> concentrates on a few modes of <code>p<sub>data</sub></code>: samples look good but lack diversity. It means insufficient coverage of the modes, not simply one image or identity <span class="cite">L05 p.17</span>.
[easy] GAN inversion? | Finding a latent code <code>w&#42;</code> with <code>G(w&#42;) ≈ x</code> for a real image <code>x</code>, by per-image optimisation (accurate, slow) or by an encoder (fast, less exact), or both (hybrid). Needed because a GAN has no encoder <span class="cite">L05 pp.45, 59</span>.
[easy] an implicit versus an explicit generative model? | <strong>Implicit</strong>: you can sample <code>x ~ p<sub>g</sub></code> but cannot evaluate <code>p<sub>g</sub>(x)</code>, as the GAN. <strong>Explicit</strong>: defines <code>p<sub>θ</sub>(x)</code> or a bound on it, as the VAE. Summary line: VAE stable and covering but blurry; GAN sharp but unstable <span class="cite">L05 p.59</span>.
[easy] LeakyReLU and a transposed convolution in DCGAN? | <code>LeakyReLU(x) = max(x, 0.2x)</code>: keeps a small gradient for negative inputs; used in D (G uses ReLU with a tanh output). <strong>Transposed convolution</strong>: a learnable up-sampling layer; with stride <code>s</code> it enlarges the feature map by a factor <code>s</code>. G up-samples a 100-d <code>z</code> to 64 × 64 × 3 <span class="cite">L05 p.21</span>.
[easy] the StyleGAN mapping network, and why is it there? | <code>f: 𝒵 → 𝒲, z ↦ w</code>, an 8-layer MLP, 512-d. It learns a more suitable intermediate latent, so the synthesis network can work with a less entangled representation of semantic factors. The synthesis network itself starts from a learned constant 4 × 4 × 512, not from <code>z</code> <span class="cite">L05 p.23</span>.
[easy] entanglement in a latent space? | Moving along one latent direction changes several attributes at once (e.g. hair length and gender). In 𝒵 (a fixed Gaussian) G must warp the space around missing combinations such as long-haired men; the learned 𝒲 need not warp, so it is flatter <span class="cite">L05 p.27</span>.
[easy] memorisation in a GAN, and why does it matter for privacy? | The generator reproduces (near-)copies of training images; samples can resemble training identities. “Non-existing people” are private only if nothing is memorised, so one checks identity leakage: verify that synthetic identities cannot be linked to the identities of the GAN’s training data <span class="cite">L05 pp.40–41</span>.
[hard] the optimal discriminator, and what follows when it is plugged into V? | <code>D&#42;(x) = p<sub>data</sub>(x) / (p<sub>data</sub>(x) + p<sub>g</sub>(x))</code>, ½ where the densities are equal. Plugging in with the mixture <code>m = ½(p<sub>data</sub> + p<sub>g</sub>)</code> gives <code>V(D&#42;, G) = −log 4 + 2·JSD(p<sub>data</sub> ‖ p<sub>g</sub>)</code>: G minimises the JSD, optimum at <code>p<sub>g</sub> = p<sub>data</sub></code> <span class="cite">L05 p.12</span>.
[hard] AdaIN and the affine map A in StyleGAN? | AdaIN normalises each feature map to mean 0 and std 1, then multiplies by a style scale <code>y<sub>s,i</sub></code> and adds a bias <code>y<sub>b,i</sub></code>. <code>(y<sub>s</sub>, y<sub>b</sub>) = M<sub>ℓ</sub>w + c<sub>ℓ</sub></code> is a learned dense layer without activation, one per layer, with <code>2C</code> outputs <span class="cite">L05 p.24</span>.
[hard] the latent spaces 𝒵, 𝒲 and 𝒲+, and the trade-off of 𝒲+? | 𝒵: fixed Gaussian, attributes entangled. 𝒲: <code>w = f(z)</code>, learned, flatter, more linearly separable attributes. 𝒲+: one <code>w</code> per layer (18 × 512): more expressive, used for inversion, but can reduce editability and give out-of-distribution codes <span class="cite">L05 p.27</span>.
[hard] InterFaceGAN, and how does conditional editing avoid side effects? | Label generated faces with an attribute classifier, train a linear SVM in 𝒲; <code>n</code> is the hyperplane normal; edit <code>w′ = w + α n</code>. For correlated attributes use <code>n<sub>1</sub> − (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub></code>, which removes the component along <code>n<sub>2</sub></code> <span class="cite">L05 p.46</span>.
[hard] weight demodulation in StyleGAN2, and which problem does it fix? | Problem: AdaIN normalises each feature map separately and G learns to sneak signal strength past it with a strong local spike: a droplet in the image. Fix: <code>w′<sub>ijk</sub> = s<sub>i</sub> · w<sub>ijk</sub></code> (scale the convolution weights by the style), then <code>w″<sub>ijk</sub> = w′<sub>ijk</sub> / √(Σ<sub>i,k</sub> w′<sub>ijk</sub>² + ε)</code> (demodulate): the convolution weights are adjusted instead of normalising feature maps <span class="cite">L05 p.28</span>.
[hard] knowledge transfer in SFace, and how is FR trained on SFace data? | Three options: classification, knowledge transfer from a pretrained FR model, or both. <strong>Knowledge transfer</strong>: train the FR model to reproduce the embeddings of a pretrained FR teacher on the synthetic images. LFW: 91.87 % (classification), 99.13 % (combined). Privacy: identity leakage and memorisation were evaluated empirically <span class="cite">L05 p.38</span>.
[hard] the check step of the editing pipeline, and how is identity preservation measured? | After inverting and moving, check: same person? Compare face embeddings of <code>x</code> and <code>x′</code> (Lecture 3): <code>cos(e(x), e(x′))</code> above a verification threshold, with <code>e</code> an FR embedding. Attribute changed? Use a classifier. Too large a step <code>α</code> causes artefacts or changes the identity <span class="cite">L05 p.47</span>.
[hard] the JSD, its range, and what disjoint supports do to it? | <code>JSD(p ‖ q) = ½ D<sub>KL</sub>(p ‖ m) + ½ D<sub>KL</sub>(q ‖ m)</code>, <code>m = ½(p + q)</code>; symmetric, <code>0 ≤ JSD ≤ log 2</code>, and 0 only if the distributions are equal. With disjoint supports <code>JSD = log 2</code> however far apart they are: no signal about the distance <span class="cite">L05 pp.12, 30</span>.
[hard] DiscoFaceGAN versus GAN-Control: how does each give control over faces? | <strong>DiscoFaceGAN</strong>: separate latents for identity, expression, illumination and pose, learned by imitating a 3D face model (3DMM coefficients) plus contrastive pairs; losses: adversarial, imitative (the face must agree with the 3DMM face from the same coefficients) and contrastive. <strong>GAN-Control</strong>: one latent sub-vector per attribute, disentangled by contrastive losses (phase 1); attribute encoders map values such as “40 years” or “20° yaw” to latents (phase 2): explicit control. Goal of both: each latent part changes one attribute while the identity stays fixed <span class="cite">L05 pp.34–35</span>.
[hard] the R1 penalty and the Lipschitz idea for the discriminator? | <code>(γ/2) E<sub>x~data</sub>&#91;‖∇<sub>x</sub>D(x)‖²&#93;</code> on real images (StyleGAN: γ = 10) keeps D from becoming too steep. Together with spectral normalisation it aims at <code>‖D‖<sub>Lip</sub> ≤ 1</code>: a smooth D that gives G useful gradients <span class="cite">L05 pp.31, 60–61</span>.
```

<h2 id="calc">9 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] What is V(D, G) when <code>D(x) = ½</code> for every input?
S: <code>V = log ½ + log(1 − ½) = 2 log ½ = −log 4 ≈ −1.386</code>. This is the value at the optimum <code>p<sub>g</sub> = p<sub>data</sub></code> <span class="cite">L05 pp.10, 12</span>.

Q: [easy] Hypothetical: at one point <code>x</code>, <code>p<sub>data</sub>(x) = 0.6</code> and <code>p<sub>g</sub>(x) = 0.2</code>. Value of the optimal discriminator? And if <code>p<sub>g</sub>(x) = 0.6</code>?
S: <code>D&#42;(x) = 0.6/(0.6 + 0.2) = 0.75</code>: D leans towards “real”. With <code>p<sub>g</sub>(x) = 0.6</code>: <code>0.6/1.2 = 0.5</code> <span class="cite">L05 p.12</span>.

Q: [easy] Early training with <code>D(G(z)) = 0.01</code>. Compare the original loss <code>log(1 − D(G(z)))</code> with the non-saturating loss <code>−log D(G(z))</code>, and their slopes with respect to <code>D(G(z))</code>.
S: Values: <code>log 0.99 = −0.010</code> vs <code>−log 0.01 = 4.605</code>. Slopes: <code>−1/(1 − d) = −1.01</code> vs <code>−1/d = −100</code>, about 100× stronger gradient for G with the non-saturating loss. The slide shows the original curve as flat there <span class="cite">L05 p.16</span>.

Q: [easy] Hypothetical: the target has 8 Gaussian modes and G only ever produces samples from 3 of them. What share of the modes does it cover? Is that mode collapse?
S: <code>3/8 = 37.5 %</code>. Yes: mode collapse is insufficient coverage of the modes (the toy on the slide visits one mode, 1/8 = 12.5 %, at a time); each mode may still look sharp <span class="cite">L05 p.17</span>.

Q: [easy] How many numbers does a 𝒲+ code have at 1024², and how many does a 𝒲 code have?
S: <code>18 × 512 = 9,216</code> numbers for 𝒲+ versus <code>512</code> for 𝒲: 18 times more freedom, which helps inversion but can hurt editability <span class="cite">L05 p.27</span>.

Q: [easy] Hypothetical: D outputs 0.9 for an input. With the binary cross-entropy <code>−&#91;y log D + (1 − y) log(1 − D)&#93;</code>, what is the loss if the input is real (y = 1)? If it is fake (y = 0)?
S: Real: <code>−log 0.9 = 0.105</code>, small, D is right. Fake: <code>−log(1 − 0.9) = −log 0.1 = 2.303</code>, large, D is wrongly confident. Maximising V is the same as minimising this loss, with labels real = 1, fake = 0 <span class="cite">L05 p.11</span>.

Q: [easy] How many times more pixels is a 1024 × 1024 image than a 48 × 48 image? Is “over 400×” correct?
S: <code>1024² = 1,048,576</code>; <code>48² = 2,304</code>; ratio <code>1,048,576 / 2,304 = 455.1</code>. So “over 400×” is correct. Per side it is only <code>1024 / 48 = 21.3</code>×. For comparison, DCGAN 64 × 64 has <code>64² / 48² = 1.78</code>× the pixels of 2014 <span class="cite">L05 p.20</span>.

Q: [easy] SFace has 10,575 synthetic identities with 60 images per class. How many images is that?
S: <code>10,575 × 60 = 634,500</code>, which is the “634K images” on the slide <span class="cite">L05 p.38</span>.

Q: [easy] Hypothetical: <code>LeakyReLU(x) = max(x, 0.2x)</code>. Evaluate it at <code>x = −2</code> and <code>x = 3</code>. What does a plain ReLU give?
S: <code>x = −2</code>: <code>max(−2, −0.4) = −0.4</code>. <code>x = 3</code>: <code>max(3, 0.6) = 3</code>. ReLU gives 0 and 3. LeakyReLU keeps a small gradient (slope 0.2) for negative inputs <span class="cite">L05 p.21</span>.

Q: [easy] Hypothetical: a generator starts from a 4 × 4 feature map and every transposed convolution has stride 2. How many layers reach 64 × 64? How many doublings go from 4 × 4 to 1024 × 1024, as in ProGAN?
S: Stride 2 enlarges the map by a factor 2: <code>4 → 8 → 16 → 32 → 64</code>, so 4 layers (<code>4 · 2⁴ = 64</code>). To 1024: <code>4 · 2⁸ = 1024</code>, so 8 doublings <span class="cite">L05 pp.21–22</span>.

Q: [hard] Disjoint supports: <code>p<sub>data</sub></code> and <code>p<sub>g</sub></code> never overlap. Compute <code>JSD</code> and <code>V(D&#42;, G)</code> with <code>V = −log 4 + 2·JSD</code>.
S: <code>JSD = log 2 ≈ 0.693</code> (its maximum, independent of the distance). <code>V = −log 4 + 2 log 2 = 0</code>. D separates perfectly, <code>D&#42; = 1</code> on data and <code>0</code> on fakes, and V gives no signal about how far apart the distributions are <span class="cite">L05 pp.12, 30</span>.

Q: [hard] Hypothetical discrete example: <code>p<sub>data</sub> = (0.5, 0.5)</code>, <code>p<sub>g</sub> = (0.9, 0.1)</code>. Find <code>m</code>, <code>JSD</code>, <code>D&#42;</code> and <code>V(D&#42;, G)</code>.
S: <code>m = (0.7, 0.3)</code>. <code>D<sub>KL</sub>(p<sub>data</sub> ‖ m) = 0.0872</code>, <code>D<sub>KL</sub>(p<sub>g</sub> ‖ m) = 0.1163</code>, so <code>JSD = ½(0.0872 + 0.1163) = 0.1017</code> (≤ log 2 = 0.693). <code>D&#42; = (0.5/1.4, 0.5/0.6) = (0.357, 0.833)</code>. Direct: <code>V = 0.5 log 0.357 + 0.5 log 0.833 + 0.9 log 0.643 + 0.1 log 0.167 = −1.1828</code>; formula: <code>−1.3863 + 2·0.1017 = −1.1828</code>. Both agree, and V is above −log 4 because p<sub>g</sub> ≠ p<sub>data</sub> <span class="cite">L05 p.12</span>.

Q: [hard] Hypothetical: a batch of 3 real images has gradient norms <code>‖∇<sub>x</sub>D(x)‖ = 2, 0.5, 1</code>, <code>γ = 10</code>. R1 penalty for the batch?
S: Squares: <code>4, 0.25, 1</code>, mean <code>1.75</code>. <code>R1 = (γ/2)·1.75 = 5 · 1.75 = 8.75</code>. A single image with norm 3 would give <code>5 · 9 = 45</code>: steep regions of D are punished quadratically <span class="cite">L05 p.31</span>.

Q: [hard] Hypothetical AdaIN on one channel <code>x = (2, 4, 4, 6)</code> with style <code>y<sub>s</sub> = 2</code>, <code>y<sub>b</sub> = −1</code> (as on the slide). Result?
S: <code>μ = 4</code>, <code>σ = √((4 + 0 + 0 + 4)/4) = √2 = 1.414</code>. Normalised: <code>(−1.414, 0, 0, 1.414)</code>. Styled: <code>2·x̂ − 1 = (−3.83, −1, −1, 1.83)</code>. The original statistics are wiped, the style writes mean −1 and std 2 <span class="cite">L05 p.24</span>.

Q: [hard] Hypothetical: <code>w = (1, 2)</code>, unit direction <code>n = (0.6, 0.8)</code>, <code>α = 2.5</code>. Edited code? Then with <code>n<sub>1</sub> = (1, 0)</code> and <code>n<sub>2</sub> = (0.6, 0.8)</code>, compute the conditional direction and check it.
S: <code>w′ = w + αn = (1 + 1.5, 2 + 2) = (2.5, 4)</code>. Conditional: <code>n<sub>1</sub>ᵀn<sub>2</sub> = 0.6</code>; <code>n<sub>1</sub> − 0.6·n<sub>2</sub> = (1 − 0.36, 0 − 0.48) = (0.64, −0.48)</code>. Check: <code>(0.64, −0.48)·(0.6, 0.8) = 0</code>, so attribute 2 does not change. Its length is 0.8; divide by 0.8 for a unit vector <span class="cite">L05 pp.44, 46</span>.

Q: [hard] Hypothetical: an AdaIN layer has <code>C = 512</code> channels. Size of <code>M<sub>ℓ</sub> ∈ ℝ<sup>2C×512</sup></code>, size of the bias <code>c<sub>ℓ</sub></code>, and number of parameters of this affine map? What are its outputs?
S: <code>2C = 1024</code>, so <code>M<sub>ℓ</sub></code> is <code>1024 × 512 = 524,288</code> weights. The bias has one entry per output: 1024. Total <code>524,288 + 1,024 = 525,312</code> parameters. Outputs: 1024 numbers = a scale <code>y<sub>s,i</sub></code> and a bias <code>y<sub>b,i</sub></code> for each of the 512 channels <span class="cite">L05 p.24</span>.

Q: [hard] Hypothetical: a discriminator ignores its input and outputs the constant <code>c</code> everywhere. Compute <code>V = log c + log(1 − c)</code> for <code>c = 0.9, 0.5, 0.1</code>. Which is largest, and how does this fit the optimal discriminator?
S: <code>c = 0.9</code>: <code>−0.105 − 2.303 = −2.408</code>. <code>c = 0.5</code>: <code>2 log 0.5 = −1.386 = −log 4</code>. <code>c = 0.1</code>: <code>−2.408</code>. The maximum is at <code>c = ½</code>: here both terms carry equal weight, <code>a = b</code>, and <code>a log y + b log(1 − y)</code> peaks at <code>y = a/(a + b) = ½</code>. A D that uses <code>x</code> can score higher only where <code>p<sub>g</sub> ≠ p<sub>data</sub></code>, since <code>V(D&#42;, G) = −log 4 + 2·JSD ≥ −log 4</code> <span class="cite">L05 p.12</span>.

Q: [hard] Hypothetical: in 𝒲 an attribute hyperplane is <code>nᵀw + b = 0</code> with <code>n = (0.6, 0.8)</code>, <code>b = −3</code>. A code <code>w = (1, 2)</code> is edited with <code>w′ = w + α n</code>. On which side is <code>w</code>? What <code>α</code> lands exactly on the hyperplane, and what happens at <code>α = 2</code>?
S: <code>nᵀw + b = 0.6 + 1.6 − 3 = −0.8</code>: negative side. After the edit <code>nᵀw′ + b = −0.8 + α‖n‖² = −0.8 + α</code> since <code>‖n‖ = 1</code>. So <code>α = 0.8</code> lands on the hyperplane (<code>w′ = (1.48, 2.64)</code>, check: <code>0.888 + 2.112 − 3 = 0</code>). At <code>α = 2</code>: <code>w′ = (2.2, 3.6)</code>, <code>nᵀw′ + b = +1.2</code>: the code crossed to the positive side, so the predicted attribute flips <span class="cite">L05 pp.44, 46</span>.

Q: [hard] Hypothetical unit-length face embeddings: <code>e(x) = (1, 0)</code>. After a small edit <code>e(x′) = (0.96, 0.28)</code>, after a large edit <code>e(x″) = (0.6, 0.8)</code>. With a verification threshold of 0.8 on the cosine, is the identity preserved in each case?
S: For unit vectors the cosine is the dot product. <code>cos(e(x), e(x′)) = 0.96</code> ≥ 0.8: same person. <code>cos(e(x), e(x″)) = 0.6</code> &lt; 0.8: the identity changed. This is why the pipeline has a check step: too large a step <code>α</code> causes artefacts or changes the identity (the threshold 0.8 is made up for this example) <span class="cite">L05 p.47</span>.

Q: [hard] Hypothetical alternating update with <code>η = 0.1</code>: <code>φ = 1</code>, <code>∇<sub>φ</sub>V = 0.4</code>, <code>θ = 2</code>, <code>∇<sub>θ</sub>V = −0.2</code>. Compute the new <code>φ</code> and <code>θ</code> with <code>φ ← φ + η∇<sub>φ</sub>V</code>, <code>θ ← θ − η∇<sub>θ</sub>V</code>. Which player ascends, which descends?
S: <code>φ ← 1 + 0.1·0.4 = 1.04</code>. <code>θ ← 2 − 0.1·(−0.2) = 2 + 0.02 = 2.02</code>. D (φ) takes gradient <em>ascent</em> on V (it maximises V); G (θ) takes gradient <em>descent</em> (it minimises V); each update holds the other network fixed <span class="cite">L05 p.13</span>.
```

<h2 id="exam">10 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Explain.</strong> The GAN game: roles of G and D, what each maximises or minimises in <code>V(D, G)</code>, and what the equilibrium looks like <span class="cite">L05 pp.10–11</span>.
[easy] <strong>Describe.</strong> One GAN training iteration (alternating updates, k steps, frozen network) and what you monitor since there is no loss that simply goes down <span class="cite">L05 p.13</span>.
[easy] <strong>Explain.</strong> Why does the original generator loss saturate early in training? Give the non-saturating loss and the argument for it <span class="cite">L05 pp.16, 18</span>.
[easy] <strong>Define.</strong> Mode collapse and training instability: how do they show up, and what is a common misconception about mode collapse <span class="cite">L05 p.17</span>?
[easy] <strong>Describe.</strong> The three steps to edit a real face with a pretrained StyleGAN, and the checks afterwards <span class="cite">L05 pp.44, 47</span>.
[easy] <strong>Define.</strong> Generator and discriminator: their input and output spaces, which parameters belong to which network, and which of the two paths trains which network <span class="cite">L05 pp.5, 7–9</span>.
[easy] <strong>List.</strong> The DCGAN architecture guidelines for G and D, and what a transposed convolution and LeakyReLU do <span class="cite">L05 p.21</span>.
[easy] <strong>Trace.</strong> The GAN timeline from 2014 to StyleGAN2: resolution, key idea of each step, and how progressive growing works <span class="cite">L05 pp.20, 22</span>.
[easy] <strong>State.</strong> What FFHQ is, which architectures and which FID it is associated with, what GAN faces are used for, and what limits remain <span class="cite">L05 p.33</span>.
[easy] <strong>Describe.</strong> Latent arithmetic and a latent direction: the edit equation, the smiling-man example, and the two open questions it leaves <span class="cite">L05 p.43</span>.
[hard] <strong>Derive.</strong> The optimal discriminator for a fixed G and the value <code>V(D&#42;, G)</code>; show that it equals <code>−log 4 + 2·JSD</code> and where the minimum lies. State what this does not guarantee <span class="cite">L05 p.12</span>.
[hard] <strong>Compare.</strong> VAE versus GAN: training signal, likelihood, encoder, sample quality, mode coverage, stability, latent editing <span class="cite">L05 p.59</span>.
[hard] <strong>Explain.</strong> StyleGAN: mapping network, AdaIN with the learned affine map, style mixing, and the latent spaces 𝒵, 𝒲 and 𝒲+. Why did StyleGAN2 replace AdaIN <span class="cite">L05 pp.23–28</span>?
[hard] <strong>Discuss.</strong> Why is GAN training unstable (disjoint supports, JSD saturation, a game rather than a descent)? Name the fixes from the toolbox, including R1 and spectral normalisation, and what each one targets <span class="cite">L05 pp.30–31, 60</span>.
[hard] <strong>Design.</strong> You need a labelled synthetic face data set to train a recognition model. Compare an unconditional GAN with SFace, IDnet and ExFaceGAN: where identities come from, what the privacy and bias risks are, and which checks you run <span class="cite">L05 pp.36–41, 48</span>.
[hard] <strong>Compare.</strong> GAN inversion by optimisation, by an encoder, and by a hybrid: the objective, speed, accuracy, and how the choice between 𝒲 and 𝒲+ trades distortion against editability <span class="cite">L05 pp.27, 45, 47</span>.
[hard] <strong>Explain.</strong> InterFaceGAN: how the direction n is found, what the edit is, and how conditional editing avoids side effects. How does ExFaceGAN reuse the idea for identity <span class="cite">L05 pp.46, 48</span>?
[hard] <strong>Contrast.</strong> DiscoFaceGAN and GAN-Control: how each obtains separate control over identity, pose, expression and other attributes, and which losses or encoders are used <span class="cite">L05 pp.34–35</span>.
[hard] <strong>Evaluate.</strong> “The 1-D GAN example converges, so practical GANs converge.” Describe the four stages of the example, what the optimal-discriminator result does and does not guarantee, and how you monitor a real GAN <span class="cite">L05 pp.12–15</span>.
[hard] <strong>Discuss.</strong> Opportunities and risks of GAN-generated human data for privacy and fairness: retracted real data sets, non-existing people, memorisation, bias, misuse, and the checks that you run <span class="cite">L05 pp.36, 38, 40–41</span>.
```

## Read next

<p>Reading list <span class="cite">L05 p.63</span>: recommended: Goodfellow et al., <em>Generative Adversarial Nets</em> (NeurIPS 2014); Karras et al., StyleGAN2 (CVPR 2020) and StyleGAN3 (NeurIPS 2021). Tutorial: Goodfellow, NIPS 2016 (arXiv:1701.00160). Blog: Weng, <em>From GAN to WGAN</em>. Optional: DCGAN, ProGAN, StyleGAN, SFace, IDnet, SynFace, DiscoFaceGAN, GAN-Control, ExFaceGAN, InterFaceGAN, GAN inversion survey. Next time: Lecture 6, diffusion models and controllable generation. Revise the minimax objective, the non-saturating loss and the 𝒲 / 𝒲+ latent spaces; try Exercise 5: GANs <span class="cite">L05 p.64</span>. Then review with the <a href="../reference/l05-gans.html">L05 cheat sheet</a>.</p>
