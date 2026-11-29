---
kind: lesson
course: HCSD
lecture: 06
topic: Diffusion models I: idea and applications
deck: L06
lesson: 0006
title: Diffusion models I: idea and applications, in 27 keywords
page_title: 0006 · Diffusion models I: idea and applications in keywords
subtitle: Generate a face by starting from pure noise and removing a little noise at a time. One network, one simple regression loss.
win: You can explain the 27 keywords, write the forward closed form and the noise-prediction loss, run one sampling step and one classifier-free-guidance mix by hand, and say why latent diffusion and identity conditioning matter for synthetic face data. About 55 minutes.
cheat: l06-diffusion.html
slides: ../../slides/HCSD_Lecture06_Diffusion_Models_I.pdf
prev: 0005-l05-gans-keywords.html
prev_title: 0005 · GANs and WGAN-GP
footer: <p>Something unclear? Ask me in chat. Say “I don't get X” and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
progress: yes
bank: 20
---

## 1 · The idea and the forward process

```keywords
idea | diffusion model | destroy, repair, generate, control | “A diffusion model learns to turn random noise into an image by removing noise in many small steps.” Four ideas: <strong>1 Destroy</strong> a real image with Gaussian noise step by step (fixed, nothing learned). <strong>2 Learn to repair</strong>: one network sees a noisy image and its noise level and predicts the noise that was added. <strong>3 Generate</strong>: start from pure noise and apply the network again and again. <strong>4 Control</strong>: give the network an extra input such as a text prompt, a class or an FR embedding. <span class="cite">L06 pp.7–8</span> | Formally a latent-variable model <code>x<sub>T</sub> → x<sub>T−1</sub> → … → x₀</code> whose latents are noisy versions of the image. The third family after VAE and GAN.
families | VAE vs GAN vs diffusion | trade-offs | VAE: decode <code>z</code> in one step, trained with the ELBO, stable, diverse, often blurry, fast. GAN: <code>G(z)</code> in one step, trained against a discriminator (a game), sharp, mode collapse, fast. Diffusion: <code>T</code> small denoising steps, trained by predicting the added noise (regression), sharp, good diversity, <strong>slow: many steps</strong>. <span class="cite">L06 p.8</span> | Today’s promise: “stable like a VAE, sharp like a GAN” <span class="cite">p.3</span>. The price is sampling speed.
forward | forward process q (noising) | diffusion process | Take a real image <code>x₀ ~ q(x)</code> and add a small amount of Gaussian noise <code>T</code> times: <code>x₀ → x₁ → … → x<sub>T</sub></code>. One step: <code>q(x<sub>t</sub> &#124; x<sub>t−1</sub>) = N(√(1 − β<sub>t</sub>) x<sub>t−1</sub>, β<sub>t</sub> I)</code>. DDPM: <code>T = 1000</code>. “The process is fixed: nothing is learned.” For <code>T → ∞</code>, <code>x<sub>T</sub></code> becomes isotropic Gaussian noise <code>N(0, I)</code>. <span class="cite">L06 pp.10, 12</span> | Also called the noising process. It is used for training: it makes noisy examples with known noise <span class="cite">p.18</span>.
markov | Markov chain |  | A sequence of random states in which each state depends only on the one before it: <code>q(x<sub>t</sub> &#124; x<sub>t−1</sub>, …, x₀) = q(x<sub>t</sub> &#124; x<sub>t−1</sub>)</code>. The whole chain is a product of steps: <code>q(x<sub>1:T</sub> &#124; x₀) = Π<sub>t</sub> q(x<sub>t</sub> &#124; x<sub>t−1</sub>)</code>. Denoising is also a chain: one network pass per step. <span class="cite">L06 p.11</span> | “Like the next position of a random walk.” Both the forward and the reverse process run over <code>t = 0 … T</code> as Markov chains <span class="cite">p.5</span>.
schedule | variance (noise) schedule | β<sub>t</sub> | The fixed sequence <code>β₁ &lt; β₂ &lt; … &lt; β<sub>T</sub></code>, each <code>β<sub>t</sub> ∈ (0, 1)</code>: how much noise each step adds. DDPM uses a <strong>linear</strong> schedule from <code>10⁻⁴</code> to <code>0.02</code> with <code>T = 1000</code>. Small steps keep each reverse step close to Gaussian and easy to learn. <span class="cite">L06 pp.10, 12–13</span> | The schedule is chosen by us, not learned. <code>α<sub>t</sub> = 1 − β<sub>t</sub></code> is the signal kept by step <code>t</code> <span class="cite">p.5</span>.
scale | why scale, then add noise | variance preserved | <code>x<sub>t</sub> = √(1 − β<sub>t</sub>) x<sub>t−1</sub> + √β<sub>t</sub> ε<sub>t</sub></code>, <code>ε<sub>t</sub> ~ N(0, I)</code>. Three reasons: <strong>① variance stays 1</strong>: <code>(1 − β<sub>t</sub>)·1 + β<sub>t</sub>·1 = 1</code>. <strong>② the image is forgotten</strong>: <code>x<sub>T</sub> ≈ N(0, I)</code> for any <code>x₀</code>, so sampling can start from pure noise. <strong>③ independent noise</strong>: Gaussian variances add, giving a closed form. Contrast: only adding noise gives variance <code>1 + Σβ<sub>t</sub> ≈ 11</code> and <code>N(x₀, 11 I)</code>, which still depends on the image. <span class="cite">L06 p.13</span> | After <code>T = 1000</code> steps scaling-then-adding leaves <code>√ᾱ<sub>T</sub> · x₀ ≈ 0.006 · x₀</code>.
alphabar | ᾱ<sub>t</sub> (alpha-bar) | signal kept | <code>ᾱ<sub>t</sub> = α₁ α₂ ⋯ α<sub>t</sub></code> with <code>α<sub>t</sub> = 1 − β<sub>t</sub></code>: “the share of the original image that survives t steps”: 1 at <code>t = 0</code>, ≈ 0 at <code>t = T</code>. Slide values: <code>ᾱ<sub>t</sub> = 0.97</code> at <code>t = 50</code>. Signal kept <code>√ᾱ<sub>t</sub></code>: 0.947 (t = 100), 0.630 (300), 0.280 (500), 0.006 (1000). <span class="cite">L06 pp.9, 14–15</span> | <code>ᾱ<sub>t</sub></code> is the one number that controls the closed form, the loss and the sampling step.
closed | closed form (jump to any step) | q(x<sub>t</sub> &#124; x₀) | Two steps equal one bigger step: scales multiply and independent Gaussian noises add their variances. Example <code>β₁ = 0.1, β₂ = 0.2</code>: <code>ᾱ₂ = 0.9·0.8 = 0.72</code>, image weight <code>√0.72 ≈ 0.85</code>, noise variance <code>0.8·0.1 + 0.2 = 0.28 = 1 − 0.72</code>. For any <code>t</code>: <code>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε</code>, i.e. <code>q(x<sub>t</sub> &#124; x₀) = N(√ᾱ<sub>t</sub> x₀, (1 − ᾱ<sub>t</sub>) I)</code>. Like a mixer with an image slider and a noise slider; at <code>t = 300</code>: <code>0.63·x₀ + 0.78·ε</code>. <span class="cite">L06 pp.15–16, 25</span> | <strong>Why it matters for training</strong>: a noisy example at any <code>t</code> instantly, and we drew <code>ε</code> ourselves, so we know it: it is the training label <span class="cite">p.16</span>. Highest exam value.
```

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

Q: [hard] A pixel has x₀ = 0.8. With the slide’s DDPM schedule, √ᾱ = 0.63 and √(1 − ᾱ) = 0.78 at t = 300. What are the mean and the spread of x<sub>t</sub>?
- Mean 0.50, spread 0.78
- Mean 0.78, spread 0.50
- Mean 0.63, spread 0.63
A: 1
Why: <code>q(x<sub>t</sub> &#124; x₀) = N(√ᾱ<sub>t</sub> x₀, (1 − ᾱ<sub>t</sub>) I)</code>: mean <code>0.63·0.8 ≈ 0.50</code>, spread <code>√(1 − ᾱ) = 0.78</code>; the slide table lists 0.50 and 0.78 for t = 300 <span class="cite">L06 pp.14, 16</span>.
```

## 2 · Reverse process, denoiser, training and sampling

```keywords
reverse | reverse process p<sub>θ</sub> (denoising) | learned | To generate we run the chain backwards, <code>x<sub>t</sub></code> to a slightly cleaner <code>x<sub>t−1</sub></code>. One learned step: <code>p<sub>θ</sub>(x<sub>t−1</sub> &#124; x<sub>t</sub>) = N(μ<sub>θ</sub>(x<sub>t</sub>, t), σ<sub>t</sub>² I)</code>, starting from <code>x<sub>T</sub> ~ N(0, I)</code>. It depends on what all faces look like, so we cannot compute it: a network learns it. The network predicts the noise <code>ε<sub>θ</sub>(x<sub>t</sub>, t)</code>; <code>μ<sub>θ</sub></code> follows from that prediction, <code>σ<sub>t</sub></code> is fixed. Each step removes only a little noise, so a Gaussian step is a good approximation. <span class="cite">L06 p.17</span> | Slide: the derivation comes in Lecture 7. Here we only need the recipe.
sidebyside | noising vs denoising | q vs p<sub>θ</sub> | Diffusion (noising) <code>q</code>: <code>x₀ → x<sub>T</sub></code>, image to noise, defined by us through the schedule <code>β<sub>t</sub></code>, used in training to make noisy examples with known noise. Denoising <code>p<sub>θ</sub></code>: <code>x<sub>T</sub> → x₀</code>, noise to a new image, defined by the network <code>ε<sub>θ</sub></code> learned from data, used in sampling to generate. <span class="cite">L06 p.18</span> | “Noising is fixed and used for training; denoising is learned and used for generation.”
unet | denoiser: a U-Net that predicts noise | time embedding | The network <code>ε<sub>θ</sub></code> gets the noisy image <code>x<sub>t</sub></code> and the step number <code>t</code> and outputs an image-sized prediction <code>ε̂</code> of the noise. It is the U-Net of Lecture 2 plus attention layers: ResNet blocks, self-attention, skip connections. <code>t</code> enters as a <strong>time embedding</strong> (sinusoidal features, as Transformer positions) added in every residual block, so <strong>one network handles all <code>t = 1 … T</code></strong>. <span class="cite">L06 p.19</span> | Reuses the U-Net, skip connections and ResNet blocks from lecture 2.
loss | simple loss L<sub>simple</sub> | noise prediction | <code>L<sub>simple</sub>(θ) = E<sub>x₀,t,ε</sub> ‖ε − ε<sub>θ</sub>(√ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε, t)‖²</code>: the mean squared error between the true noise and the predicted noise, averaged over <code>t</code>. The answer is known, so training is a simple, stable regression. “No discriminator, no sampling during training.” No full chain: the closed form gives <code>x<sub>t</sub></code> directly. <span class="cite">L06 pp.7, 20</span> | Because <code>t</code> is drawn at random, one network learns to denoise at all noise levels. Contrast: GAN needs a discriminator <span class="cite">p.8</span>.
train | one training step | 4 steps | <strong>1</strong> take a real image <code>x₀</code>. <strong>2</strong> pick <code>t ~ U{1, …, T}</code> and <code>ε ~ N(0, I)</code>. <strong>3</strong> build <code>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε</code>. <strong>4</strong> gradient step on <code>‖ε − ε<sub>θ</sub>(x<sub>t</sub>, t)‖²</code>. No annotation: “the label ε is generated during training”; one image, one random <code>t</code> and one <code>ε</code> give one training example. <span class="cite">L06 pp.20–21</span> | Why it teaches denoising: to tell noise from face in <code>x<sub>t</sub></code> the network must learn what faces look like <span class="cite">p.21</span>.
ancestral | sampling (ancestral sampling) | reverse chain | Draw <code>x<sub>T</sub> ~ N(0, I)</code>, then <code>x<sub>t−1</sub> ~ p<sub>θ</sub>(x<sub>t−1</sub> &#124; x<sub>t</sub>)</code> for <code>t = T, …, 1</code>. One step: <code>x<sub>t−1</sub> = (x<sub>t</sub> − β<sub>t</sub>/√(1 − ᾱ<sub>t</sub>) · ε<sub>θ</sub>(x<sub>t</sub>, t)) / √α<sub>t</sub> + σ<sub>t</sub> z</code>, <code>z ~ N(0, I)</code>: predict the noise, remove a scaled part, rescale by <code>1/√α<sub>t</sub></code>, add a little fresh noise (not in the last step). <code>σ<sub>t</sub>² = β<sub>t</sub></code> in DDPM. Cost: <strong>T = 1000 network passes per image; a GAN needs 1</strong>. <span class="cite">L06 p.22</span> | The cost of diffusion is sampling: it is the reason for latent diffusion, DDIM and distillation <span class="cite">p.40</span>.
coarse | denoising step by step, coarse to fine | x̂₀ guess | Five actions: ① input <code>x<sub>t</sub>, t</code>; ② predict <code>ε̂ = ε<sub>θ</sub>(x<sub>t</sub>, t)</code>; ③ guess the clean image <code>x̂₀ = (x<sub>t</sub> − √(1 − ᾱ<sub>t</sub>) ε̂)/√ᾱ<sub>t</sub></code>; ④ move part of the way: <code>μ = (x<sub>t</sub> − β<sub>t</sub>/√(1 − ᾱ<sub>t</sub>) · ε̂)/√α<sub>t</sub></code>; ⑤ add fresh noise <code>x<sub>t−1</sub> = μ + σ<sub>t</sub> z</code>. The guess <code>x̂₀</code> is blurry early and sharp late: “early steps decide the layout, late steps add the details.” In the 2-D swiss-roll example structure is lost early in the forward process and returns late in the reverse process. <span class="cite">L06 pp.23–25</span> | <code>x̂₀</code> is just the closed form solved for <code>x₀</code> with the predicted noise.
```

```mcq
Q: [easy] During DDPM training, what does the network ε<sub>θ</sub>(x<sub>t</sub>, t) learn to output?
- The noise ε that was added to x₀ to obtain x<sub>t</sub>
- The class of the clean image x₀
- The next, noisier image x<sub>t+1</sub>
A: 1
Why: Training is regression on the added noise; the noise is known because we added it ourselves <span class="cite">L06 p.26</span>.

Q: [easy] How does one network ε<sub>θ</sub> handle all noise levels t = 1 … T?
- A separate U-Net is trained for each noise level t = 1 … T
- t enters as a time embedding added in every residual block
- The network is not told t and infers the noise level from the image alone
A: 2
Why: “One network for all t = 1 … T”: the time embedding is added in every residual block <span class="cite">L06 p.19</span>.

Q: [hard] With T = 1000, how many network passes does DDPM sampling need per image, and how does a GAN compare?
- About 1000 passes, and a GAN also needs about 1000
- T = 1000 passes, while a GAN needs 1
- One pass, because the T steps are used only in training
A: 2
Why: “T = 1000 network passes per image. A GAN needs 1.” <span class="cite">L06 p.22</span>.

Q: [hard] Why can one DDPM training step skip the whole noising chain and still teach the network all noise levels?
- The network is trained on t = T only, and lower noise levels follow by themselves
- The reverse process is fixed, so training only has to fit the forward steps
- The closed form gives x<sub>t</sub> directly for a random t, with the known ε as label
A: 3
Why: “No full chain: the closed form gives x<sub>t</sub> directly”; because t is drawn at random, one network learns to denoise at all noise levels <span class="cite">L06 pp.16, 20</span>.
```

## 3 · Conditioning and classifier-free guidance

```keywords
cond | conditional denoiser | ε<sub>θ</sub>(x<sub>t</sub>, t, c) | The same denoiser with one more input <code>c</code>, trained with the same noise-prediction loss <code>L = E ‖ε − ε<sub>θ</sub>(x<sub>t</sub>, t, c)‖²</code>; it learns <code>p<sub>θ</sub>(x₀ &#124; c)</code>. The condition <code>c</code>: a class label, a text prompt, an identity embedding or a spatial map such as a pose skeleton. <strong>Three ways to feed <code>c</code></strong>: add it (class, identity vector); cross-attention (text or identity tokens); feature maps (pose, edges, ControlNet). <span class="cite">L06 p.28</span> | Control = idea 4 of the big picture <span class="cite">p.7</span>. Text says what appears; next, ControlNet says where <span class="cite">p.35</span>.
cfg | classifier-free guidance (CFG) | scale w | <code>ε̃ = ε<sub>θ</sub>(x<sub>t</sub>, t, ∅) + w · (ε<sub>θ</sub>(x<sub>t</sub>, t, c) − ε<sub>θ</sub>(x<sub>t</sub>, t, ∅))</code>. Compute both predictions and move further in the direction from “without c” to “with c”, by the factor <code>w</code>. <strong><code>w = 1</code> is ordinary conditioning (no guidance)</strong>; larger <code>w</code> follows <code>c</code> more strongly. Stable Diffusion: <code>w ≈ 7.5</code>. Paper notation (Ho &amp; Salimans): <code>ε̃ = (1 + w′) ε<sub>θ</sub>(x<sub>t</sub>, c) − w′ ε<sub>θ</sub>(x<sub>t</sub>, ∅)</code>, the same with <code>w = 1 + w′</code>. <span class="cite">L06 p.29</span> | “CFG gives the same trade-off as classifier guidance, without a classifier” <span class="cite">p.30</span>. Highest exam value.
cdrop | condition dropout | null token ∅ | One network learns both <code>p(x)</code> and <code>p(x &#124; c)</code> by replacing <code>c</code> with a null token <code>∅</code> at random during training: <strong>drop <code>c</code> for 10–20 % of examples</strong>. Sampling needs <strong>two denoiser evaluations per step</strong> (with <code>c</code> and with <code>∅</code>), usually batched in one forward pass; guidance doubles the passes per step. <span class="cite">L06 pp.29, 40</span> | No separate classifier is needed. <code>w</code> only changes sampling, so there is no retraining and no speed-up <span class="cite">p.36</span>.
tradeoff | guidance trades diversity for fidelity | precision vs recall | Guidance concentrates samples on the most typical images for <code>c</code>. More guidance: samples match <code>c</code> better, higher precision. But less diversity, lower recall, and over-saturated images at very high <code>w</code>. For synthetic training data, a moderate <code>w</code> keeps variation. Malamute example: dogs become more typical and more alike as guidance grows. <span class="cite">L06 pp.30–31</span> | The same quality–diversity trade-off as StyleGAN’s truncation trick (lecture 5) <span class="cite">p.31</span>. Precision and recall return in Lecture 12.
```

```mcq
Q: [easy] In classifier-free guidance, which scale w gives ordinary conditioning?
- w = 0: the condition is ignored
- w = 7.5: the usual strong guidance
- w = 1: no extra guidance
A: 3
Why: “w = 1: no guidance”; larger <code>w</code> follows <code>c</code> more strongly <span class="cite">L06 p.29</span>.

Q: [easy] Why is the condition c randomly replaced by a null token ∅ during classifier-free-guidance training?
- So that one network learns both p(x) and p(x &#124; c)
- So that a separate classifier can be trained on the dropped examples
- So that sampling needs only one denoiser evaluation per step
A: 1
Why: Condition dropout lets one network learn both; sampling still needs two evaluations per step (with c and with ∅) <span class="cite">L06 p.29</span>.

Q: [hard] You raise the classifier-free guidance scale w from 1 to 15. What do you expect?
- Samples follow c more closely but become less diverse
- Samples become more diverse and ignore c more often
- The model has to be retrained for the new w
A: 1
Why: Guidance trades diversity for fidelity; <code>w</code> only changes sampling, so no retraining and no speed-up <span class="cite">L06 p.36</span>.

Q: [hard] Ho &amp; Salimans write ε̃ = (1 + w′) ε<sub>θ</sub>(x<sub>t</sub>, c) − w′ ε<sub>θ</sub>(x<sub>t</sub>, ∅). Which w′ matches the slide’s scale w = 7.5?
- w′ = 7.5
- w′ = 6.5
- w′ = 8.5
A: 2
Why: The paper form is the same as the slide form with <code>w = 1 + w′</code>, so <code>w′ = w − 1 = 6.5</code> <span class="cite">L06 p.29</span>.
```

## 4 · Text conditioning with cross-attention

```keywords
selfcross | self-attention vs cross-attention | Q, K, V | Self-attention (lecture 3): <code>Q, K, V</code> come from the same sequence, image positions look at image positions. <strong>Cross-attention</strong>: <code>Q</code> comes from the image, <code>K</code> and <code>V</code> from another sequence: the text tokens. Question and answer picture: query (image position) “what should I show here?”; key (word) “what I am about”; value (word) “what I contribute”. Similar query and key ⇒ large weight ⇒ that word’s value goes into this position. <span class="cite">L06 p.32</span> | “Cross-attention lets the image listen to the text.” Queries are compared with keys, and the values are mixed with the resulting weights.
xattn | cross-attention in the U-Net | text encoder (CLIP) | A text encoder (CLIP) turns the prompt into token embeddings <code>τ</code>; <code>K = W<sub>K</sub> τ</code>, <code>V = W<sub>V</sub> τ</code>, and <code>Q = W<sub>Q</sub> φ(x<sub>t</sub>)</code> from the U-Net features. <code>Attention(Q, K, V) = softmax(QKᵀ / √d<sub>k</sub>) V</code>. Shapes: <code>Q</code>: <code>N</code> image positions × <code>d<sub>k</sub></code>; <code>K, V</code>: <code>M</code> text tokens × <code>d<sub>k</sub></code>; <code>QKᵀ</code>: <code>N × M</code>; output <code>N × d</code>: the image positions are kept, now with text information. CLIP: a Transformer trained contrastively on image–text pairs. <span class="cite">L06 p.33</span> | Layers sit at several U-Net resolutions and run at every denoising step <span class="cite">p.34</span>.
attnsteps | cross-attention step by step | attention weight a<sub>ij</sub> | Four actions: ① encode the prompt: <code>K = W<sub>K</sub> τ</code>, <code>V = W<sub>V</sub> τ</code>. ② each image position <code>i</code>: query <code>q<sub>i</sub> = W<sub>Q</sub> φ<sub>i</sub>(x<sub>t</sub>)</code>. ③ weights <code>a<sub>ij</sub> = softmax<sub>j</sub>(q<sub>i</sub> · k<sub>j</sub> / √d<sub>k</sub>)</code>. ④ <code>Output<sub>i</sub> = Σ<sub>j</sub> a<sub>ij</sub> v<sub>j</sub></code>, added to position <code>i</code>. <code>a<sub>ij</sub></code>: how much image position <code>i</code> listens to word <code>j</code>; each row sums to 1. <span class="cite">L06 p.34</span> | Slide example: prompt “a smiling woman with glasses”; the weights shown are illustrative, not measured values.
```

```mcq
Q: [easy] In cross-attention for text-to-image, where do queries, keys and values come from?
- Q from the text tokens, K and V from the image
- Q from the image features, K and V from the text tokens
- Q, K and V all from the same image features
A: 2
Why: “Q comes from the image, K and V from another sequence: the text tokens” <span class="cite">L06 p.32</span>.

Q: [easy] In cross-attention, what does the attention weight a<sub>ij</sub> mean?
- How much word j listens to image position i
- How much image position i listens to image position j
- How much image position i listens to word j
A: 3
Why: “a<sub>ij</sub>: how much image position i listens to word j”; a softmax over the words, so each row sums to 1 <span class="cite">L06 p.34</span>.

Q: [hard] Q is N × d<sub>k</sub> (N image positions) and K is M × d<sub>k</sub> (M text tokens). What is QKᵀ?
- M × M: how much each word listens to the other words
- N × N: how much each position listens to the other positions
- N × M: how much each image position weights each text token
A: 3
Why: <code>QKᵀ</code> is <code>N × M</code>: each position weights the tokens <span class="cite">L06 p.33</span>.

Q: [hard] <strong>Hypothetical:</strong> the prompt grows from M to 2M tokens; the image still has N positions. What changes in cross-attention?
- QKᵀ becomes N × 2M; the output stays N × d
- QKᵀ becomes 2N × M; the output becomes 2N × d
- QKᵀ stays N × M; the output becomes N × 2d
A: 1
Why: <code>Q</code> (from the image) is unchanged; <code>K, V</code> become <code>2M × d<sub>k</sub></code>, so <code>QKᵀ</code> is <code>N × 2M</code>. The output keeps the N image positions: <code>N × d</code> <span class="cite">L06 p.33</span>.
```

## 5 · Latent diffusion and identity for face recognition

```keywords
ldm | latent diffusion model | Stable Diffusion | An autoencoder first compresses the image into a small latent, about 48× fewer numbers. <strong>Encode</strong>: <code>z₀ = ℰ(x₀)</code>, <code>512² × 3 → 64² × 4</code> (downsampling factor <code>f = 8</code>). <strong>Diffuse in <code>z</code></strong>: the same DDPM loss with conditioning, <code>L = E ‖ε − ε<sub>θ</sub>(z<sub>t</sub>, t, τ<sub>θ</sub>(y))‖²</code>. <strong>Decode once</strong>: <code>x̃ = 𝒟(z̃₀)</code>. The autoencoder is not a plain VAE: trained with reconstruction + perceptual + adversarial losses, with light latent regularisation (small KL or vector quantisation). <span class="cite">L06 pp.38–39</span> | “Encode once, diffuse in the latent, decode once.” Stable Diffusion = autoencoder + diffusion in its latent space + cross-attention.
cost | sampling cost: steps × cost per step | DDIM, distillation | Cost per image = steps × cost per step. <strong>Cheaper step</strong>: diffuse in a latent (≈ 48× fewer values). <strong>Fewer steps</strong>: DDIM and ODE solvers, 1000 → 20–50 steps. <strong>Distillation</strong>: a student model reproduces the teacher’s samples in 1–4 steps (e.g. SD-Turbo). <strong>Guidance doubles the passes per step.</strong> <span class="cite">L06 p.40</span> | This is the answer to “diffusion is slow” <span class="cite">p.8</span>. The DDIM details come in Lecture 7 <span class="cite">p.50</span>.
percept | perceptual vs semantic compression | why latent | The autoencoder compresses the image while preserving perceptually important information (it removes barely visible detail); the diffusion model then learns the distribution of these compressed representations (the content). The slide calls it “an explanatory picture from the LDM paper, not a strict split”. <span class="cite">L06 p.40</span> | Guiding question of part 3: why run diffusion on millions of pixels if most carry no meaning <span class="cite">p.37</span>?
idemb | identity embedding as condition | text says what, FR says who | A prompt describes attributes, not who someone is. Use an FR embedding <code>c<sub>id</sub> = f(x) / ‖f(x)‖</code> from a face-recognition network, e.g. ArcFace, as the condition: <code>ε<sub>θ</sub>(x<sub>t</sub>, t, c<sub>id</sub>, c<sub>text</sub>)</code>. Uses: personalisation and synthetic FR training data. <strong>Not a guarantee</strong>: the identity may not be kept; measure it with an independent FR model, not the one used as condition. <span class="cite">L06 p.42</span> | Connects lecture 3 (ArcFace embeddings) with generation. Text cannot describe who a specific person is <span class="cite">p.45</span>.
idiff | IDiff-Face and contextual partial dropout (CPD) | synthetic identities | A latent diffusion model conditioned on an FR embedding (identity context via cross-attention) creates training data for face recognition. <strong>CPD</strong>: randomly zero a share of the identity-context dimensions during training. Without it the model copies the identity rigidly and all images of an identity look alike; with it you get more <strong>intra-class variation</strong> (pose, light, expression). New identities come from synthetic contexts. “The dropout rate trades identity consistency for variation.” <span class="cite">L06 pp.43–44</span> | Intra-class variation is needed to train FR. More dropout, more variation within an identity <span class="cite">p.44</span>.
```

<div class="key"><strong>Five takeaways</strong> <span class="cite">L06 p.48</span><br/>1 Diffusion = destroy with noise, learn to repair: a fixed forward process and a learned reverse process.<br/>2 One network does the repair: ε<sub>θ</sub>(x<sub>t</sub>, t) predicts the noise; training is a simple, stable regression.<br/>3 Sampling is the cost: one network pass per step; latent diffusion makes each step cheaper.<br/>4 Text steers generation: cross-attention brings the prompt in, classifier-free guidance makes the model follow it.<br/>5 Identity is a condition: an FR embedding as condition (IDiff-Face) creates synthetic identities for face recognition.</div>

```mcq
Q: [easy] In latent diffusion, what do we diffuse, and when do we decode?
- The latent z₀ = ℰ(x₀); we decode once at the end
- The pixels x₀; we decode after every denoising step
- The text tokens; we decode once before the first step
A: 1
Why: Encode once, diffuse in the latent, decode once <span class="cite">L06 pp.38–39</span>.

Q: [easy] Which measure makes sampling cheaper by using fewer steps, not by making each step cheaper?
- Diffusing in a latent space (≈ 48× fewer values)
- DDIM and ODE solvers: 1000 → 20–50 steps
- Classifier-free guidance with a larger w
A: 2
Why: Cost = steps × cost per step. Latent: cheaper step; DDIM / ODE solvers: fewer steps; guidance doubles the passes per step <span class="cite">L06 p.40</span>.

Q: [hard] Why does IDiff-Face use contextual partial dropout on the identity context?
- To speed up sampling by skipping steps
- To avoid rigid copying of the identity, giving more variation
- To replace the FR embedding with a text prompt
A: 2
Why: Without it all images of an identity look alike; the dropout rate trades consistency for variation <span class="cite">L06 p.43</span>.

Q: [hard] How does the autoencoder of Stable Diffusion differ from a plain VAE?
- It is trained with the DDPM noise-prediction loss and has no reconstruction term
- It has no decoder: the U-Net writes the image directly into pixel space
- It adds perceptual and adversarial losses and regularises the latent only lightly
A: 3
Why: “Not a plain VAE: trained with reconstruction + perceptual + adversarial losses”, with light latent regularisation (small KL or vector quantisation); the decoder maps the final latent back once <span class="cite">L06 p.38</span>.
```

<h2 id="recall">6 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
diffusion model | Destroy with noise, learn to repair, generate from noise, steer with a condition.
VAE vs GAN vs diffusion | Diffusion: stable regression loss, sharp, diverse, but many steps.
forward process q (noising) | Fixed chain that adds Gaussian noise in T steps: x<sub>T</sub> ≈ N(0, I).
Markov chain | Each step looks only at the previous image.
variance (noise) schedule | Fixed list β₁…β<sub>T</sub>; DDPM: linear 10⁻⁴ → 0.02, T = 1000.
why scale, then add noise | Scaling keeps variance 1 and erases the image; fresh noise gives a closed form.
ᾱ<sub>t</sub> (alpha-bar) | Product of α<sub>s</sub>: 1 at t = 0, ≈ 0 at t = T.
closed form (jump to any step) | x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε: any noise level in one step.
reverse process p<sub>θ</sub> (denoising) | Learned Gaussian step x<sub>t</sub> → x<sub>t−1</sub>; the network predicts the noise.
noising vs denoising | q: fixed, for training. p<sub>θ</sub>: learned, for generation.
denoiser: a U-Net that predicts noise | In: x<sub>t</sub> and t. Out: ε̂, same size. One network for all t.
simple loss L<sub>simple</sub> | MSE between the true noise ε and ε<sub>θ</sub>(x<sub>t</sub>, t).
one training step | Image, random t and ε, build x<sub>t</sub>, regress ε.
sampling (ancestral sampling) | Repeat T times: predict noise, remove a bit, add fresh noise.
denoising step by step, coarse to fine | Predict ε̂, guess x̂₀, step part of the way, add noise.
conditional denoiser | One extra input c; it enters by addition, cross-attention or feature maps.
classifier-free guidance (CFG) | ε̃ = ε(∅) + w (ε(c) − ε(∅)); w = 1: no guidance.
condition dropout | Randomly replace c by ∅ in training; two passes per step when sampling.
guidance trades diversity for fidelity | More w: closer to c, higher precision, lower recall.
self-attention vs cross-attention | Q from image, K and V from text: image asks, words answer.
cross-attention in the U-Net | softmax(QKᵀ/√d<sub>k</sub>) V; QKᵀ is N × M.
cross-attention step by step | Score q·k/√d<sub>k</sub>, softmax over words, weighted sum of values.
latent diffusion model | Diffuse in an autoencoder latent (≈ 48× fewer values), decode once.
sampling cost: steps × cost per step | Latent: cheaper step. DDIM: 20–50 steps. Distillation: 1–4. CFG: 2× passes.
perceptual vs semantic compression | Autoencoder drops invisible detail; diffusion learns the content.
identity embedding as condition | Condition on an FR embedding (who); verify with another FR model.
IDiff-Face and contextual partial dropout (CPD) | Identity-conditioned LDM; dropout on the context trades consistency for variation.
```

<h2 id="tf">7 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
F | [easy] The forward process has learnable parameters. | False. The forward process is fixed; nothing is learned <span class="cite">L06 pp.10, 12</span>.
T | [easy] In DDPM training the network learns to predict the noise ε that was added. | True. Training is regression on the added noise <span class="cite">L06 p.20</span>.
F | [easy] A diffusion model generates an image in a single network pass, like a GAN. | False. It needs T = 1000 passes; a GAN needs 1 <span class="cite">L06 p.22</span>.
T | [easy] After T steps of the forward process, x<sub>T</sub> is approximately N(0, I). | True. The image is forgotten and sampling can start from pure noise <span class="cite">L06 pp.10, 13</span>.
T | [easy] In cross-attention the queries come from the image and the keys and values from the text tokens. | True. Q from the image, K and V from the text <span class="cite">L06 p.32</span>.
T | [easy] ᾱ<sub>t</sub> is the product α₁ ⋯ α<sub>t</sub>: about 1 at t = 0 and about 0 at t = T. | True. It is the share of the original image that survives t steps <span class="cite">L06 pp.9, 15</span>.
F | [easy] A separate denoiser network is trained for each step t. | False. One network ε<sub>θ</sub>(x<sub>t</sub>, t) handles all t = 1 … T; t enters as a time embedding <span class="cite">L06 p.19</span>.
T | [easy] Noising is used for training; denoising is used for generating new images. | True. Noising: fixed, makes noisy examples with known noise. Denoising: learned, used for sampling <span class="cite">L06 p.18</span>.
F | [easy] In the DDPM schedule β<sub>t</sub> decreases linearly from 0.02 to 10⁻⁴. | False. β<sub>t</sub> grows linearly from 10⁻⁴ to 0.02 (T = 1000) <span class="cite">L06 pp.12–13</span>.
F | [easy] Cross-attention layers act only at the first denoising step. | False. They sit at several U-Net resolutions and run at every denoising step <span class="cite">L06 p.34</span>.
F | [hard] Classifier-free guidance needs a separate, trained classifier network. | False. One network learns both predictions by randomly dropping c; “no extra classifier is involved” <span class="cite">L06 pp.29–30</span>.
T | [hard] With classifier-free guidance scale w = 1 the model uses ordinary conditioning. | True. <code>ε̃ = ε(∅) + 1·(ε(c) − ε(∅)) = ε(c)</code>; w = 1 means no guidance <span class="cite">L06 p.29</span>.
F | [hard] A higher guidance scale w increases the diversity of the samples. | False. More guidance: higher precision, but less diversity and lower recall <span class="cite">L06 p.31</span>.
F | [hard] Conditioning on a face-recognition embedding guarantees that the generated person keeps the identity. | False. Not a guarantee; measure it with an independent FR model <span class="cite">L06 p.42</span>.
T | [hard] Because we draw the noise ε ourselves in training, we know it and it serves as the label. | True. No annotation is needed: the label is generated during training <span class="cite">L06 pp.16, 21</span>.
T | [hard] If we only add noise (no scaling), x<sub>T</sub> ~ N(x₀, 11 I), which still depends on the image. | True. Variance <code>1 + Σβ<sub>t</sub> ≈ 11</code> and the whole x₀ is left; scale-then-add leaves <code>√ᾱ<sub>T</sub> ≈ 0.006</code> <span class="cite">L06 p.13</span>.
F | [hard] Given x₀, the noisy image x<sub>t</sub> has mean √ᾱ<sub>t</sub> x₀ and variance ᾱ<sub>t</sub>. | False. The variance is <code>1 − ᾱ<sub>t</sub></code>: <code>q(x<sub>t</sub> &#124; x₀) = N(√ᾱ<sub>t</sub> x₀, (1 − ᾱ<sub>t</sub>) I)</code> <span class="cite">L06 pp.14, 16</span>.
T | [hard] The clean-image guess x̂₀ = (x<sub>t</sub> − √(1 − ᾱ<sub>t</sub>) ε̂) / √ᾱ<sub>t</sub> is the closed form solved for x₀ with the predicted noise. | True. Blurry early, sharp late in sampling <span class="cite">L06 p.24</span>.
F | [hard] Batching the c and ∅ passes in one forward pass means guidance needs no extra denoiser evaluations. | False. Batching is only a speed trick: two evaluations per step remain, so guidance doubles the passes per step <span class="cite">L06 pp.29, 40</span>.
T | [hard] In latent diffusion the training loss is the same noise-prediction loss, applied to the noised latent z<sub>t</sub> (with conditioning) instead of to pixels. | True. <code>L = E ‖ε − ε<sub>θ</sub>(z<sub>t</sub>, t, τ<sub>θ</sub>(y))‖²</code>: “same DDPM loss, with conditioning” <span class="cite">L06 p.38</span>.
```

<h2 id="whatis">8 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] a diffusion model? | A generative model that turns random noise into an image by removing noise in many small steps. A fixed forward process destroys an image with Gaussian noise; a learned reverse process (one network predicting the noise) repairs it. A latent-variable model <code>x<sub>T</sub> → … → x₀</code> whose latents are noisy versions of the image <span class="cite">L06 pp.7–8</span>.
[easy] the forward (noising) process? | A fixed Markov chain that adds a little Gaussian noise in each of <code>T</code> steps: <code>q(x<sub>t</sub> &#124; x<sub>t−1</sub>) = N(√(1 − β<sub>t</sub>) x<sub>t−1</sub>, β<sub>t</sub> I)</code>. Nothing is learned; after <code>T = 1000</code> steps <code>x<sub>T</sub> ≈ N(0, I)</code> <span class="cite">L06 pp.10–12</span>.
[easy] the noise (variance) schedule? | The fixed sequence <code>β₁ &lt; … &lt; β<sub>T</sub></code> saying how much noise each step adds. DDPM: linear from <code>10⁻⁴</code> to <code>0.02</code>, <code>T = 1000</code> <span class="cite">L06 pp.10, 12</span>.
[easy] ᾱ<sub>t</sub>? | The product <code>α₁ ⋯ α<sub>t</sub></code> with <code>α<sub>t</sub> = 1 − β<sub>t</sub></code>: the share of the original image that survives <code>t</code> steps. It is 1 at <code>t = 0</code> and ≈ 0 at <code>t = T</code> (0.97 at <code>t = 50</code>) <span class="cite">L06 pp.9, 15</span>.
[easy] a latent diffusion model (Stable Diffusion)? | An autoencoder compresses the image (<code>512² × 3 → 64² × 4</code>, ≈ 48× fewer values); the diffusion model works on the latent <code>z</code> with the same noise-prediction loss plus conditioning; the decoder maps the final latent back to an image once <span class="cite">L06 p.38</span>.
[easy] a Markov chain? | A sequence of random states in which each state depends only on the state before it: <code>q(x<sub>t</sub> &#124; x<sub>t−1</sub>, …, x₀) = q(x<sub>t</sub> &#124; x<sub>t−1</sub>)</code>, like the next position of a random walk. The whole forward chain is a product of steps, <code>q(x<sub>1:T</sub> &#124; x₀) = Π<sub>t</sub> q(x<sub>t</sub> &#124; x<sub>t−1</sub>)</code>; denoising is also a chain, one network pass per step <span class="cite">L06 p.11</span>.
[easy] the reverse (denoising) process p<sub>θ</sub>? | The learned chain that runs backwards from <code>x<sub>T</sub> ~ N(0, I)</code>: one step is <code>p<sub>θ</sub>(x<sub>t−1</sub> &#124; x<sub>t</sub>) = N(μ<sub>θ</sub>(x<sub>t</sub>, t), σ<sub>t</sub>² I)</code>. It cannot be computed, because it depends on what all faces look like; a network predicts the noise, <code>μ<sub>θ</sub></code> follows from it and <code>σ<sub>t</sub></code> is fixed. Used for generation <span class="cite">L06 pp.17–18</span>.
[easy] the time embedding? | Sinusoidal features of the step number <code>t</code> (as Transformer positions), added in every residual block of the U-Net. It tells the network the noise level, so one network handles all <code>t = 1 … T</code> <span class="cite">L06 p.19</span>.
[easy] distillation (for diffusion sampling)? | Training a student model to reproduce the teacher’s samples in far fewer steps: 1–4 steps instead of 1000 (e.g. SD-Turbo). One of the ways to cut cost = steps × cost per step, next to latent diffusion (cheaper step) and DDIM / ODE solvers (20–50 steps) <span class="cite">L06 p.40</span>.
[easy] an identity embedding as condition? | <code>c<sub>id</sub> = f(x) / ‖f(x)‖</code> from a face-recognition network <code>f</code> such as ArcFace. Text says what appears, the embedding says who. Used as <code>ε<sub>θ</sub>(x<sub>t</sub>, t, c<sub>id</sub>, c<sub>text</sub>)</code> for personalisation and synthetic FR data; it does not guarantee that the identity is kept <span class="cite">L06 p.42</span>.
[hard] the closed form of the forward process, and why does it matter for training? | <code>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε</code>, i.e. <code>q(x<sub>t</sub> &#124; x₀) = N(√ᾱ<sub>t</sub> x₀, (1 − ᾱ<sub>t</sub>) I)</code>. Derived by merging steps: scales multiply, independent noise variances add. Training gets a noisy example at any <code>t</code> instantly, with a known noise <code>ε</code> as the label <span class="cite">L06 pp.15–16</span>.
[hard] the DDPM simple loss, and what is the network’s input and output? | <code>L<sub>simple</sub> = E ‖ε − ε<sub>θ</sub>(√ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε, t)‖²</code>. Input: the noisy image <code>x<sub>t</sub></code> and step <code>t</code> (time embedding); output: image-sized noise prediction <code>ε̂</code>. A U-Net with ResNet blocks, self-attention and skips; one network for all <code>t</code>. No discriminator, no sampling during training <span class="cite">L06 pp.19–20</span>.
[hard] one DDPM sampling step, and what does sampling cost? | Predict <code>ε̂ = ε<sub>θ</sub>(x<sub>t</sub>, t)</code>; remove a scaled part and rescale: <code>(x<sub>t</sub> − β<sub>t</sub>/√(1 − ᾱ<sub>t</sub>) · ε̂)/√α<sub>t</sub></code>; add fresh noise <code>σ<sub>t</sub> z</code> (not in the last step). Repeat for <code>t = T … 1</code> from <code>x<sub>T</sub> ~ N(0, I)</code>: 1000 network passes per image, a GAN needs 1 <span class="cite">L06 pp.22, 24</span>.
[hard] classifier-free guidance, and what happens during training and sampling? | Training: replace the condition <code>c</code> by a null token <code>∅</code> for 10–20 % of examples, so one network learns both conditional and unconditional prediction. Sampling: two evaluations per step and <code>ε̃ = ε(∅) + w (ε(c) − ε(∅))</code>; <code>w = 1</code> is no guidance, larger <code>w</code> gives better match to <code>c</code> but less diversity (SD: <code>w ≈ 7.5</code>) <span class="cite">L06 pp.29, 31</span>.
[hard] IDiff-Face, and what does contextual partial dropout do? | Identity-conditioned latent diffusion for synthetic face-recognition training data: the FR embedding is the identity context (cross-attention), new identities come from synthetic contexts. CPD randomly zeroes a share of the context dimensions in training; this prevents rigid copying of the identity and gives more intra-class variation, at some cost in identity consistency <span class="cite">L06 pp.43–44</span>.
[hard] the “scale, then add noise” design of a forward step, and what are its three reasons? | <code>x<sub>t</sub> = √(1 − β<sub>t</sub>) x<sub>t−1</sub> + √β<sub>t</sub> ε<sub>t</sub></code>. ① Variance stays 1: <code>(1 − β<sub>t</sub>)·1 + β<sub>t</sub>·1 = 1</code>. ② The image is forgotten: <code>x<sub>T</sub> ≈ N(0, I)</code> for any <code>x₀</code>, so sampling can start from pure noise. ③ Independent noise: Gaussian variances add, which gives the closed form. Only adding noise would give <code>N(x₀, 11 I)</code> <span class="cite">L06 p.13</span>.
[hard] the clean-image guess x̂₀, and how does it look during sampling? | The closed form solved for <code>x₀</code> with the predicted noise: <code>x̂₀ = (x<sub>t</sub> − √(1 − ᾱ<sub>t</sub>) ε̂) / √ᾱ<sub>t</sub></code>. The step <code>μ</code> moves only part of the way towards it (a weighted mix of <code>x<sub>t</sub></code> and <code>x̂₀</code>) and fresh noise is added. The guess is blurry early (layout and colours) and sharp late (details) <span class="cite">L06 pp.23–24</span>.
[hard] cross-attention step by step, and what is the attention weight a<sub>ij</sub>? | ① Encode the prompt: <code>K = W<sub>K</sub> τ</code>, <code>V = W<sub>V</sub> τ</code>. ② Each image position <code>i</code> gets a query <code>q<sub>i</sub> = W<sub>Q</sub> φ<sub>i</sub>(x<sub>t</sub>)</code>. ③ Weights <code>a<sub>ij</sub> = softmax<sub>j</sub>(q<sub>i</sub> · k<sub>j</sub> / √d<sub>k</sub>)</code>: how much position <code>i</code> listens to word <code>j</code>; each row sums to 1. ④ <code>Output<sub>i</sub> = Σ<sub>j</sub> a<sub>ij</sub> v<sub>j</sub></code>, added to position <code>i</code>. Q comes from the image, K and V from the text tokens <span class="cite">L06 pp.32–34</span>.
[hard] the guidance trade-off between precision and recall? | Guidance concentrates samples on the most typical images for <code>c</code>. More guidance: samples match <code>c</code> better, higher precision (share of samples that look like real data). But lower recall (share of the real data covered), less diversity, and over-saturated images at very high <code>w</code>. It is the quality–diversity trade-off of StyleGAN’s truncation trick; for synthetic training data a moderate <code>w</code> keeps variation <span class="cite">L06 pp.30–31</span>.
[hard] sampling cost = steps × cost per step, and how can it be reduced? | Cost per image = number of steps × cost of one network pass. <strong>Cheaper step</strong>: diffuse in a latent (≈ 48× fewer values). <strong>Fewer steps</strong>: DDIM and ODE solvers (1000 → 20–50 steps); distillation (student with 1–4 steps). <strong>Guidance doubles</strong> the passes per step. DDPM pixel sampling: 1000 passes per image, a GAN needs 1 <span class="cite">L06 pp.22, 40</span>.
```

<h2 id="calc">9 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] <strong>Hypothetical:</strong> a three-step forward process with <code>β = 0.1, 0.2, 0.3</code>. Find <code>ᾱ₃</code>, the image weight <code>√ᾱ₃</code> and the noise standard deviation <code>√(1 − ᾱ₃)</code>.
S: <code>α = 0.9, 0.8, 0.7</code>, <code>ᾱ₃ = 0.9·0.8·0.7 = 0.504</code>. Image weight <code>√0.504 ≈ 0.710</code>; noise std <code>√(1 − 0.504) = √0.496 ≈ 0.704</code>. Same method as the slide’s two-step example (<code>ᾱ₂ = 0.72</code>) <span class="cite">L06 p.15</span>.

Q: [easy] A pixel has clean value <code>x₀ = 0.8</code>. Using the slide’s DDPM schedule at <code>t = 500</code> (<code>√ᾱ = 0.280</code>), give the mean and spread of <code>x<sub>t</sub></code>.
S: Mean <code>√ᾱ<sub>t</sub> x₀ = 0.280·0.8 = 0.224 ≈ 0.22</code>. Spread <code>√(1 − ᾱ<sub>t</sub>) = √(1 − 0.0784) ≈ 0.96</code>. As on the slide: mean shrinks towards 0, spread grows towards 1 <span class="cite">L06 p.14</span>.

Q: [easy] Stable Diffusion maps <code>512² × 3</code> numbers to a latent <code>64² × 4</code>. By what factor is the image compressed?
S: <code>512·512·3 = 786,432</code>; <code>64·64·4 = 16,384</code>; <code>786,432 / 16,384 = 48</code>. The slide: about 48× fewer numbers (<code>f = 8</code>, so 8× per side) <span class="cite">L06 p.38</span>.

Q: [easy] <strong>Hypothetical:</strong> true noise at one pixel <code>ε = 0.5</code>, prediction <code>ε̂ = 0.2</code>. What is the squared-error loss for this pixel?
S: <code>(ε − ε̂)² = (0.5 − 0.2)² = 0.09</code>. <code>L<sub>simple</sub></code> averages this squared error over pixels, random <code>t</code> and random <code>ε</code> <span class="cite">L06 p.20</span>.

Q: [easy] <strong>Hypothetical:</strong> <code>ε(∅) = 0.2</code>, <code>ε(c) = 0.5</code>. Compute the guided prediction <code>ε̃</code> for <code>w = 1</code> and for Stable Diffusion’s <code>w = 7.5</code>.
S: <code>ε̃ = 0.2 + w·(0.5 − 0.2)</code>. <code>w = 1</code>: <code>0.5</code>, which is just <code>ε(c)</code> (no guidance). <code>w = 7.5</code>: <code>0.2 + 7.5·0.3 = 2.45</code>: extrapolated far beyond the conditional prediction <span class="cite">L06 p.29</span>.

Q: [easy] The slide lists the signal kept √ᾱ<sub>t</sub> = 0.947, 0.630, 0.280, 0.006 at t = 100, 300, 500, 1000. Compute ᾱ<sub>t</sub> and the noise variance 1 − ᾱ<sub>t</sub> for each.
S: Square the signal kept: <code>ᾱ = 0.947² ≈ 0.897</code>, <code>0.630² ≈ 0.397</code>, <code>0.280² ≈ 0.078</code>, <code>0.006² ≈ 0.00004</code>. Noise variance <code>1 − ᾱ ≈ 0.103, 0.603, 0.922, ≈ 1.000</code>. The image share falls, the noise share rises, and the two add to 1 <span class="cite">L06 pp.14–15</span>.

Q: [easy] <strong>Hypothetical:</strong> a pixel x₀ and the noise ε both have variance 1 and are independent. The slide’s mixers are <code>0.63·x₀ + 0.78·ε</code> (t = 300) and <code>0.16·x₀ + 0.99·ε</code> (t = 600). What is the variance of x<sub>t</sub> in each case?
S: Variance of <code>a·x₀ + b·ε</code> is <code>a² + b²</code>. t = 300: <code>0.63² + 0.78² = 0.3969 + 0.6084 = 1.0053 ≈ 1</code>. t = 600: <code>0.16² + 0.99² = 0.0256 + 0.9801 = 1.0057 ≈ 1</code> (rounding of the slide’s two-digit weights). In general <code>ᾱ + (1 − ᾱ) = 1</code>: the variance stays 1 <span class="cite">L06 pp.13, 16</span>.

Q: [easy] At the last schedule value <code>β = 0.02</code> (t = 1000), find <code>α</code>, <code>√α</code>, the rescaling factor <code>1/√α</code> of the sampling step, and the fresh-noise std <code>σ</code> if <code>σ² = β</code>.
S: <code>α = 1 − 0.02 = 0.98</code>; <code>√α ≈ 0.990</code>; <code>1/√α ≈ 1.010</code>; <code>σ = √0.02 ≈ 0.141</code>. So the rescale is small and the fresh noise is small: each step changes the image only a little. <code>σ<sub>t</sub>² = β<sub>t</sub></code> is the DDPM choice <span class="cite">L06 pp.12, 22</span>.

Q: [easy] <strong>Hypothetical:</strong> cross-attention with <code>N = 16</code> image positions, <code>M = 4</code> text tokens and <code>d<sub>k</sub> = 8</code>. Give the shapes of Q, K, V and QKᵀ, and the number of attention weights.
S: <code>Q</code>: 16 × 8. <code>K, V</code>: 4 × 8 each. <code>QKᵀ</code>: 16 × 4, so <code>16·4 = 64</code> attention weights; each of the 16 rows (one per image position) sums to 1 after the softmax. The output keeps the 16 image positions: <code>16 × d</code> <span class="cite">L06 pp.33–34</span>.

Q: [easy] <strong>Hypothetical:</strong> a training batch has 64 examples and the condition is dropped for 10–20 % of them. How many examples get <code>c = ∅</code> on average? How many denoiser evaluations does one guided sample with 50 steps need?
S: <code>0.10·64 = 6.4</code> to <code>0.20·64 = 12.8</code>: about 6 to 13 examples per batch. Sampling: two evaluations per step (with c and with ∅), so <code>50·2 = 100</code> evaluations <span class="cite">L06 p.29</span>.

Q: [hard] <strong>Hypothetical:</strong> at <code>t = 300</code> use <code>√ᾱ = 0.63</code>, <code>√(1 − ᾱ) = 0.78</code>. With <code>x₀ = 0.8</code> and <code>ε = −1</code> compute <code>x<sub>t</sub></code>. Then recover <code>x̂₀</code> from a perfect prediction <code>ε̂ = −1</code> and from <code>ε̂ = −0.5</code>.
S: <code>x<sub>t</sub> = 0.63·0.8 + 0.78·(−1) = 0.504 − 0.78 = −0.276</code>. <code>x̂₀ = (x<sub>t</sub> − 0.78 ε̂)/0.63</code>: with <code>ε̂ = −1</code>: <code>(−0.276 + 0.78)/0.63 = 0.8</code> (exact). With <code>ε̂ = −0.5</code>: <code>(−0.276 + 0.39)/0.63 ≈ 0.181</code>: a wrong noise estimate gives a wrong clean-image guess <span class="cite">L06 pp.16, 24</span>.

Q: [hard] DDPM linear schedule: <code>β</code> from <code>10⁻⁴</code> to <code>0.02</code>, <code>T = 1000</code>. Estimate <code>Σβ<sub>t</sub></code> and the variance of <code>x<sub>T</sub></code> if we only add noise (no scaling). Compare with <code>√ᾱ<sub>T</sub></code> for scale-then-add.
S: Mean of a linear schedule × T: <code>Σβ ≈ 1000·(10⁻⁴ + 0.02)/2 = 10.05</code>. Only adding noise: variance <code>1 + Σβ ≈ 11</code> and <code>x<sub>T</sub> ~ N(x₀, 11 I)</code>, still image-dependent. Scale-then-add: <code>√ᾱ<sub>T</sub> ≈ 0.006</code>, so <code>x<sub>T</sub> ≈ N(0, I)</code> for any <code>x₀</code> <span class="cite">L06 p.13</span>.

Q: [hard] <strong>Hypothetical:</strong> assume cost per step is proportional to the number of values. Pixel DDPM: 1000 steps = 1000 units. Cost in units for (a) latent DDPM with 1000 steps, (b) latent with 50 DDIM steps, (c) (b) with classifier-free guidance?
S: Latent step costs <code>1/48</code> unit. (a) <code>1000/48 ≈ 20.8</code>. (b) <code>50/48 ≈ 1.04</code>. (c) guidance doubles the passes per step: <code>100/48 ≈ 2.08</code>. Compared with pixel DDPM (1000 units, no guidance): (b) is about 960× cheaper, (c) about 480× cheaper. Slide rule: cost = steps × cost per step <span class="cite">L06 p.40</span>.

Q: [hard] <strong>Hypothetical:</strong> one DDPM reverse step with <code>x<sub>t</sub> = 1.0</code>, <code>ε̂ = 0.5</code>, <code>β<sub>t</sub> = 0.02</code>, <code>ᾱ<sub>t</sub> = 0.64</code>, drawn <code>z = 0</code>. Find <code>μ</code> and <code>x̂₀</code>.
S: <code>√(1 − ᾱ) = 0.6</code>, <code>α = 0.98</code>, <code>√α ≈ 0.990</code>. <code>μ = (1.0 − 0.02/0.6·0.5)/0.990 = (1 − 0.01667)/0.990 ≈ 0.993</code>. Clean guess: <code>x̂₀ = (1.0 − 0.6·0.5)/√0.64 = 0.7/0.8 = 0.875</code>. The step moves only a little towards the guess <span class="cite">L06 pp.22, 24</span>.

Q: [hard] <strong>Hypothetical:</strong> cross-attention for one image position with scores <code>q·k = (4, 2, 0)</code> for three words, <code>d<sub>k</sub> = 4</code>, and scalar values <code>v = (1, 0, −1)</code>. Find the weights and the output.
S: Scaled scores <code>q·k/√4 = (2, 1, 0)</code>. Softmax: <code>e² = 7.389, e¹ = 2.718, e⁰ = 1</code>, sum <code>11.107</code> → weights <code>(0.665, 0.245, 0.090)</code> (sum 1). Output <code>0.665·1 + 0.245·0 + 0.090·(−1) ≈ 0.575</code> <span class="cite">L06 pp.33–34</span>.

Q: [hard] <strong>Hypothetical:</strong> a three-step forward process with <code>β = 0.05, 0.1, 0.2</code>. Follow the noise variance step by step (as on the two-step slide) and compare it with <code>1 − ᾱ₃</code>.
S: <code>α = 0.95, 0.90, 0.80</code>. Step 1 noise variance: <code>β₁ = 0.05</code>. Step 2: <code>α₂β₁ + β₂ = 0.9·0.05 + 0.1 = 0.145 = 1 − 0.95·0.9 = 1 − 0.855</code> ✓. Step 3: <code>α₃·0.145 + β₃ = 0.8·0.145 + 0.2 = 0.316</code>. Closed form: <code>ᾱ₃ = 0.95·0.9·0.8 = 0.684</code>, <code>1 − 0.684 = 0.316</code> ✓. Image weight <code>√0.684 ≈ 0.827</code>. The merged-noise argument works for any number of steps <span class="cite">L06 p.15</span>.

Q: [hard] <strong>Hypothetical:</strong> <code>ε(∅) = 0.2</code> and <code>ε(c) = 0.5</code>. Compute <code>ε̃</code> with the slide form for <code>w = 3</code>, then with the paper form <code>ε̃ = (1 + w′) ε(c) − w′ ε(∅)</code> for the matching <code>w′</code>.
S: Slide form: <code>0.2 + 3·(0.5 − 0.2) = 0.2 + 0.9 = 1.1</code>. The paper form is the same with <code>w = 1 + w′</code>, so <code>w′ = 2</code>: <code>(1 + 2)·0.5 − 2·0.2 = 1.5 − 0.4 = 1.1</code> ✓. Both give 1.1: the two notations are one formula <span class="cite">L06 p.29</span>.

Q: [hard] <strong>Hypothetical:</strong> scores <code>q·k = (4, 2, 0)</code> for three words. Compute the attention weights with <code>d<sub>k</sub> = 16</code> using the slide’s <code>q·k / √d<sub>k</sub></code>, and without the division. Compare.
S: <code>√16 = 4</code>, scaled scores <code>(1, 0.5, 0)</code>: <code>e¹ = 2.718, e⁰·⁵ = 1.649, e⁰ = 1</code>, sum <code>5.367</code> → weights <code>(0.506, 0.307, 0.186)</code>. Without division: <code>e⁴ = 54.60, e² = 7.389, 1</code>, sum <code>62.99</code> → <code>(0.867, 0.117, 0.016)</code>. Both sum to 1; dividing by <code>√d<sub>k</sub></code> gives much flatter weights <span class="cite">L06 pp.33–34</span>.

Q: [hard] <strong>Hypothetical:</strong> an autoencoder with downsampling factor <code>f = 4</code> and 4 latent channels maps <code>512² × 3</code> to a latent. Find the compression factor and compare with Stable Diffusion’s <code>f = 8</code>.
S: Latent: <code>(512/4)² × 4 = 128² × 4 = 65,536</code>. Image: <code>512² × 3 = 786,432</code>. Factor <code>786,432 / 65,536 = 12</code>. For <code>f = 8</code>: <code>64² × 4 = 16,384</code>, factor 48. In general <code>3·f²/4</code>: doubling f gives 4× more compression. If cost per step is proportional to the number of values, each step is 12× (f = 4) or 48× (f = 8) cheaper <span class="cite">L06 pp.38, 40</span>.

Q: [hard] <strong>Hypothetical:</strong> a short constant schedule <code>β = 0.01</code> with <code>T = 100</code>. Compute <code>ᾱ<sub>T</sub></code> and <code>√ᾱ<sub>T</sub></code> for scale-then-add, and the variance of <code>x<sub>T</sub></code> if we only add noise. Is <code>x<sub>T</sub> ≈ N(0, I)</code>?
S: <code>ᾱ<sub>T</sub> = 0.99¹⁰⁰ ≈ 0.366</code>, <code>√ᾱ<sub>T</sub> ≈ 0.605</code>: about 60 % of <code>x₀</code> is still in <code>x<sub>T</sub></code>, so it is not pure noise and sampling from <code>N(0, I)</code> would not match. Only adding noise: variance <code>1 + 100·0.01 = 2</code> and still centred on <code>x₀</code>. DDPM’s <code>T = 1000</code> and β up to 0.02 give <code>√ᾱ<sub>T</sub> ≈ 0.006</code> <span class="cite">L06 pp.12–13</span>.
```

<h2 id="exam">10 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Describe.</strong> The four ideas of diffusion models (destroy, learn to repair, generate, control) and which part is fixed and which is learned <span class="cite">L06 pp.7, 18</span>.
[easy] <strong>Compare.</strong> VAE, GAN and diffusion: generation, training signal, stability, sample quality, diversity and sampling speed <span class="cite">L06 p.8</span>.
[easy] <strong>Explain.</strong> One forward step <code>x<sub>t</sub> = √(1 − β<sub>t</sub>) x<sub>t−1</sub> + √β<sub>t</sub> ε<sub>t</sub></code>: why scale and add noise, what does the schedule do, and why is the process a Markov chain <span class="cite">L06 pp.11–13</span>.
[easy] <strong>Describe.</strong> One DDPM training step and the simple loss. Why is no discriminator needed, and where does the label come from <span class="cite">L06 pp.20–21</span>?
[easy] <strong>Describe.</strong> The denoiser <code>ε<sub>θ</sub>(x<sub>t</sub>, t)</code>: architecture, input, output, and how one network handles all noise levels <span class="cite">L06 p.19</span>.
[easy] <strong>Describe.</strong> The Markov property and the Markov chain: what it says, how the whole forward chain factorises, and why denoising is also a chain <span class="cite">L06 p.11</span>.
[easy] <strong>Compare.</strong> Noising <code>q</code> and denoising <code>p<sub>θ</sub></code>: direction, who defines it, what is learned, and what each is used for <span class="cite">L06 pp.17–18</span>.
[easy] <strong>Describe.</strong> The five actions of one reverse step (input, noise prediction, clean-image guess, partial step, fresh noise) and the formula of each <span class="cite">L06 p.24</span>.
[easy] <strong>List.</strong> The three ways to feed a condition <code>c</code> into the denoiser, with an example of a condition for each <span class="cite">L06 p.28</span>.
[easy] <strong>Describe.</strong> The three steps of latent diffusion (encode, diffuse, decode), the numbers for Stable Diffusion, and how its autoencoder differs from a plain VAE <span class="cite">L06 p.38</span>.
[hard] <strong>Derive.</strong> Merge two forward steps into one to obtain <code>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε</code>. Check with <code>β₁ = 0.1, β₂ = 0.2</code> and say why this closed form is needed for training <span class="cite">L06 pp.15–16</span>.
[hard] <strong>Explain.</strong> How a sample is generated: the sampling step, the clean-image guess <code>x̂₀</code>, why images appear coarse to fine, and the cost compared with a GAN <span class="cite">L06 pp.22–24</span>.
[hard] <strong>Explain.</strong> Classifier-free guidance: formula, how <code>c</code> is dropped in training, two passes at sampling, <code>w = 1</code> versus <code>w = 7.5</code>, and the diversity–fidelity trade-off <span class="cite">L06 pp.29–31</span>.
[hard] <strong>Explain.</strong> Cross-attention for text-to-image: where Q, K, V come from, the shapes (N × d<sub>k</sub>, M × d<sub>k</sub>, N × M) and what one attention weight <code>a<sub>ij</sub></code> means <span class="cite">L06 pp.32–34</span>.
[hard] <strong>Design.</strong> You need many images of new synthetic identities for face-recognition training. Describe latent diffusion (and why it saves cost), the identity condition, contextual partial dropout, and how you check that identity is preserved <span class="cite">L06 pp.38, 40, 42–43</span>.
[hard] <strong>Explain.</strong> Why predicting the noise teaches the network what faces look like, why <code>t</code> is drawn at random, and why no discriminator and no full chain are needed in training <span class="cite">L06 pp.19–21</span>.
[hard] <strong>Interpret.</strong> The pixel table for <code>x₀ = 0.8</code> (mean and spread of <code>x<sub>t</sub></code> at t = 100, 300, 500, 1000) with <code>q(x<sub>t</sub> &#124; x₀)</code>, and what the 2-D swiss-roll example shows in the forward and the reverse process <span class="cite">L06 pp.14, 16, 25</span>.
[hard] <strong>Compare.</strong> Guidance and StyleGAN’s truncation trick: what each trades, what precision and recall mean here, and why a moderate <code>w</code> is a good choice for synthetic training data <span class="cite">L06 pp.30–31</span>.
[hard] <strong>Analyse.</strong> Sampling cost = steps × cost per step: name every measure that lowers it, say which factor each changes, and what guidance does to the cost <span class="cite">L06 pp.22, 40</span>.
[hard] <strong>Predict.</strong> In IDiff-Face the contextual-partial-dropout rate is set to zero, or to a very high value. What happens to identity consistency and intra-class variation, and why does face-recognition training need that variation <span class="cite">L06 pp.43–44</span>?
```

## Read next

<p>Reading list <span class="cite">L06 p.49</span>: recommended: Ho, Jain &amp; Abbeel, <em>Denoising Diffusion Probabilistic Models</em> (NeurIPS 2020); Rombach et al., <em>High-Resolution Image Synthesis with Latent Diffusion Models</em> (CVPR 2022); Ho &amp; Salimans, <em>Classifier-Free Diffusion Guidance</em>. Blog: Weng, <em>What are Diffusion Models?</em>. Optional: Boutros et al., <em>IDiff-Face</em> (ICCV 2023); Sohl-Dickstein et al. (2015); Radford et al., <em>CLIP</em> (2021). Before the next lecture <span class="cite">L06 p.50</span>: revise the closed form, the noise-prediction loss and classifier-free guidance, and try the 2-D diffusion notebook. Lecture 7 covers the derivations, DDIM, ControlNet and more; its slides are not on disk yet. Then review with the <a href="../reference/l06-diffusion.html">L06 cheat sheet</a>.</p>
