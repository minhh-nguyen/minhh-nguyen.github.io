---
kind: lesson
course: HCSD
lecture: 04
topic: Probabilistic models and VAEs
deck: L04
lesson: 0004
title: Probabilistic models and VAEs, in 31 keywords
page_title: 0004 · Probabilistic models and VAEs in keywords
subtitle: How can a network learn the distribution of human images, so that we can sample new, realistic faces from it? Today: the variational autoencoder.
win: You can explain the 31 keywords, derive the ELBO from the KL to the true posterior, compute the Gaussian KL and a reparameterised sample by hand, and say why a plain autoencoder cannot generate and a VAE can. About 60 minutes.
cheat: l04-vaes.html
slides: ../../slides/HCSD_Lecture04_Probabilistic_Models_VAEs.pdf
prev: 0003-l03-representation-learning-keywords.html
prev_title: 0003 · Representation learning
footer: <p>Something unclear? Ask me in chat. Say “I don't get X” and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0005-l05-gans-keywords.html">0005 · GANs and WGAN-GP</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
progress: yes
bank: 20
---

## 1 · Autoencoders, and why they cannot generate

```keywords
notation | notation: φ, θ, z, x′ | encoder / decoder symbols | <code>𝒟 = {x₁, …, x<sub>N</sub>}</code> is the dataset of <code>N</code> faces; one face <code>x ∈ ℝ<sup>D</sup></code> has <code>D = 64·64·3 = 12,288</code> pixel values. <code>z ∈ ℝ<sup>J</sup></code> is the latent code in the bottleneck, <code>J ≪ D</code>. Encoder <code>g<sub>φ</sub></code>, decoder <code>f<sub>θ</sub></code>. <code>p(z) = N(0, I)</code> is the prior; <code>p<sub>θ</sub>(x &#124; z)</code> is the likelihood (probabilistic decoder); <code>q<sub>φ</sub>(z &#124; x)</code> is the estimated posterior (probabilistic encoder). “φ always belongs to the encoder, θ to the decoder; q is the guess, p is the model.” <span class="cite">L04 p.6</span> | Read every formula in the lecture through this table: φ = encoder, θ = decoder, q = guess, p = model.
ae | autoencoder | bottleneck | <code>z = g<sub>φ</sub>(x)</code>, <code>x′ = f<sub>θ</sub>(z)</code>, loss <code>L<sub>AE</sub> = (1/N) Σ<sub>i</sub> ‖x<sub>i</sub> − f<sub>θ</sub>(g<sub>φ</sub>(x<sub>i</sub>))‖²</code>. Bottleneck: <code>z</code> is much smaller than <code>x</code>, e.g. <code>D = 12,288 → J = 128</code> for a face. Encoder and decoder are trained jointly to reconstruct the input. Use: compression, features, denoising. “Autoencoder = compress, then reconstruct: the bottleneck keeps only what is needed to rebuild the image.” <span class="cite">L04 p.7</span> | It is term 1 of the VAE loss later: the ELBO's reconstruction term is the autoencoder loss <span class="cite">p.32</span>.
dae | denoising autoencoder | Vincent et al., 2008 | Corrupt the input, <code>x̃ ~ M<sub>D</sub>(x̃ &#124; x)</code> (mask a fraction of the inputs to zero, or add Gaussian noise), and reconstruct the <strong>clean</strong> <code>x</code>: <code>L<sub>DAE</sub> = (1/N) Σ<sub>i</sub> ‖x<sub>i</sub> − f<sub>θ</sub>(g<sub>φ</sub>(x̃<sub>i</sub>))‖²</code>. Copying the input is no longer possible. Result: robust features that capture the structure of the data, less overfitting. <span class="cite">L04 p.8</span> | It is a better feature learner, but still no generator: takeaway 1 says “neither is trained for reliable sampling from a prior” <span class="cite">p.53</span>.
gaps | why an autoencoder cannot generate | prior · points with gaps | Codes of training images are isolated points; “the space in between was never trained, and there is no prior to sample from.” A random <code>z</code> decodes to garbage. Code set: the AE maps the data to the finite set <code>{g<sub>φ</sub>(x₁), …, g<sub>φ</sub>(x<sub>N</sub>)}</code>; <code>f<sub>θ</sub></code> is only trained on these points. <strong>Prior</strong>: a distribution <code>p(z)</code> over the latent space from which codes are sampled; in a VAE <code>p(z) = N(0, I)</code>. VAE: each image becomes a distribution <code>q<sub>φ</sub>(z &#124; x)</code>, pulled towards the prior, so neighbouring codes overlap. <span class="cite">L04 p.9</span> | This is the quiz answer B <span class="cite">p.46</span>. The whole VAE construction below exists to close these gaps.
```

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

Q: [hard] Why is the midpoint of two training codes of a plain autoencoder not guaranteed to decode to a plausible face?
- f<sub>θ</sub> is trained only on the finite set of training codes; the space in between was never trained
- The autoencoder's KL term makes neighbouring codes overlap, which does not cover the midpoint
- The decoder is trained on samples from the prior N(0, I), which exclude the midpoint
A: 1
Why: An AE maps the data to a finite code set and f<sub>θ</sub> is only trained on these points <span class="cite">L04 p.9</span>. Its objective is reconstruction only, with no KL and no prior, and its interpolation is “not guaranteed to be meaningful” <span class="cite">p.44</span>.
```

## 2 · The VAE idea: latent variables, likelihood, posterior

```keywords
four | prior, likelihood, posterior, evidence | Bayes' rule | Four distributions. Prior <code>p(z) = N(0, I)</code>: codes before seeing any face. Likelihood <code>p<sub>θ</sub>(x &#124; z)</code>: how a code becomes a face, the <strong>decoder</strong>. Posterior <code>p<sub>θ</sub>(z &#124; x)</code>: which codes explain a face, the <strong>encoder</strong>. Evidence <code>p<sub>θ</sub>(x)</code> (marginal likelihood): how probable is the observed image overall. “Posterior = likelihood × prior / evidence”: <code>p<sub>θ</sub>(z &#124; x) = p<sub>θ</sub>(x &#124; z) p(z) / p<sub>θ</sub>(x)</code>. The AE maps <code>x</code> to one code; the VAE maps <code>x</code> to a distribution over codes. <span class="cite">L04 p.11</span> | Memorise the pairing: likelihood ↔ decoder, posterior ↔ encoder. It is the key to reading the network off the maths.
latent | latent variable model and generation | ancestral sampling | Two steps, with the true parameters <code>θ&#42;</code>: 1 <code>z<sub>i</sub> ~ p(z)</code>, 2 <code>x<sub>i</sub> ~ p<sub>θ&#42;</sub>(x &#124; z = z<sub>i</sub>)</code>. Latent variable: an unobserved <code>z</code> with a simple prior. Latent variable model: <code>p<sub>θ</sub>(x, z) = p<sub>θ</sub>(x &#124; z) p(z)</code>, “first the code, then the image”. Why it helps: few factors (pose, identity, expression, light) give a short code; a Gaussian <code>z</code> through a deep decoder gives a complex <code>p<sub>θ</sub>(x)</code>; generating is easy: sample <code>z</code>, decode. <span class="cite">L04 p.12</span> | Generation needs only the decoder and the prior <span class="cite">p.42</span>.
ml | likelihood and maximum likelihood | L(θ) = Π p(x<sub>i</sub>) | <code>L(θ) = p<sub>θ</sub>(x₁) · p<sub>θ</sub>(x₂) · … · p<sub>θ</sub>(x<sub>N</sub>)</code>: how probable are our training images under <code>θ</code>. Maximum likelihood: <code>θ&#42; = argmax<sub>θ</sub> L(θ)</code>. Example: 5 faces, 3 smile, model “smiles with probability θ”: <code>L(θ) = θ³(1−θ)²</code>; <code>L(0.5) = 0.031</code>, <code>L(0.6) = 0.035</code> (largest), <code>L(0.9) = 0.007</code>; <code>θ&#42; = 0.6 = 3/5</code>, the fraction of smiling faces. <span class="cite">L04 p.13</span> | A VAE is trained to be “approximately maximum likelihood” <span class="cite">p.19</span>.
loglik | log-likelihood and NLL | product → sum | <code>log(a·b) = log a + log b</code>, so <code>argmax Π<sub>i</sub> p<sub>θ</sub>(x<sub>i</sub>) = argmax Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>)</code>. Why take the log: 1 same answer (log only grows); 2 works on a computer (a product of 1,000 small numbers becomes 0, a sum of logs does not); 3 a loss to minimise: <code>L<sub>NLL</sub>(θ) = −Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>)</code>. Smile example: <code>log L = 3 log θ + 2 log(1−θ)</code>, same peak <code>θ&#42; = 0.6</code>. <span class="cite">L04 p.14</span> | “Max likelihood = max log-likelihood = min NLL: same θ&#42;, but a sum instead of a product.”
rules | product rule and sum rule | generate vs score | Product rule <code>p(z, x) = p(x &#124; z) p(z)</code> = <strong>generate</strong>: follow one path and multiply (<code>0.3 · 0.9 = 0.27</code>). Sum rule <code>p(x) = Σ<sub>z</sub> p(x &#124; z) p(z)</code> = <strong>score an image</strong>: <code>z</code> is unknown, so add all paths that end in <code>x</code> (<code>0.27 + 0.14 = 0.41</code>). For continuous <code>z</code> the sum is an integral. In the VAE: generating is the product rule, the likelihood <code>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz</code> is the sum rule. <span class="cite">L04 p.15</span> | Explains why generating is easy but evaluating the likelihood is hard.
evidence | marginal likelihood is intractable | evidence p<sub>θ</sub>(x) | <code>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz</code>, the probability of <code>x</code> averaged over all codes. “No formula: the decoder is a deep network.” Sampling <code>z</code> from the prior fails: almost every random <code>z</code> explains this face badly, so naive Monte Carlo needs far too many samples. “We cannot even evaluate the likelihood we want to maximise.” <span class="cite">L04 p.16</span> | This is the problem the ELBO solves.
posterior | the posterior and Bayes' rule | p(z &#124; x) | <code>p<sub>θ</sub>(z &#124; x) = p<sub>θ</sub>(x &#124; z) p(z) / p<sub>θ</sub>(x)</code>: the distribution of the code after seeing the image. Evidence = normalising constant. Small example, corners up, smiling? Prior <code>p(smile) = 0.3</code>, <code>p(up &#124; smile) = 0.9</code>, <code>p(up &#124; no) = 0.2</code>, evidence <code>p(up) = 0.27 + 0.14 = 0.41</code>, posterior <code>p(smile &#124; up) = 0.27/0.41 = 0.66</code>. “The posterior points to the right codes, but it needs p<sub>θ</sub>(x) too: still intractable.” <span class="cite">L04 p.17</span> | The true posterior needs the evidence, so we cannot use it directly: next keyword.
vi | variational inference and amortised inference | the encoder guesses the posterior | <code>q<sub>φ</sub>(z &#124; x) = N(μ<sub>φ</sub>(x), diag σ<sub>φ</sub>²(x)) ≈ p<sub>θ</sub>(z &#124; x)</code>. Variational inference: approximate an intractable posterior by the closest member of a simple family. The encoder outputs a distribution (<code>μ</code> and <code>σ</code> per latent dimension) instead of one code. Amortised inference: one encoder <code>x ↦ (μ<sub>φ</sub>(x), σ<sub>φ</sub>(x))</code> for all images, instead of separate parameters per image: one forward pass, no per-image optimisation. <span class="cite">L04 p.18</span> | “The autoencoder returns, now probabilistic.”
graph | the VAE as a graphical model | auto-encoding variational Bayes | Solid arrows: the generative model <code>p(z) p<sub>θ</sub>(x &#124; z)</code> (parameters θ, decoder). Dashed arrows: the inference model <code>q<sub>φ</sub>(z &#124; x)</code> (parameters φ, encoder) approximating the intractable posterior. The objective is a lower bound of <code>log p<sub>θ</sub>(x)</code>, optimised jointly w.r.t. φ and θ: approximately maximum likelihood. Simple SGD on mini-batches with samples from the approximate posterior. Bonus: it minimises <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>, cheap approximate inference for new data. Plate: variables in the box repeat for <code>N</code> i.i.d. data points. <span class="cite">L04 p.19</span> | Two networks, one objective, trained together.
```

```mcq
Q: [easy] In a VAE, which network plays the role of the likelihood p<sub>θ</sub>(x &#124; z)?
- The decoder: it turns a code into a face
- The encoder: it turns a face into a code
- The KL term: it scores a face under the prior
A: 1
Why: Likelihood = decoder; posterior = encoder <span class="cite">L04 p.11</span>.

Q: [hard] Why can we not simply maximise log p<sub>θ</sub>(x) directly?
- Maximum likelihood needs labels that faces do not have
- p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz has no closed form, and random z rarely explain x
- The decoder is not differentiable with respect to θ
A: 2
Why: The integral over all codes cannot be evaluated: “we cannot even evaluate the likelihood we want to maximise” <span class="cite">L04 p.16</span>.

Q: [easy] In the graphical model of the VAE, what do the dashed arrows show?
- The generative model p(z) p<sub>θ</sub>(x &#124; z), with the decoder parameters θ
- The inference model q<sub>φ</sub>(z &#124; x), an approximation of the intractable posterior
- The plate: variables repeated for N i.i.d. data points
A: 2
Why: Solid arrows = generative model (θ); dashed arrows = inference model q<sub>φ</sub>(z &#124; x) ≈ p<sub>θ</sub>(z &#124; x) (φ, encoder). The plate is the box around repeated variables <span class="cite">L04 p.19</span>.

Q: [hard] We want the probability of an observed image x, but the code z is unknown. Which rule gives it, and what does it do?
- Product rule p(z, x) = p(x &#124; z) p(z): follow one path and multiply
- Bayes' rule p(z &#124; x) = p(x &#124; z) p(z) / p(x): turn the likelihood into a posterior
- Sum rule p(x) = Σ<sub>z</sub> p(x &#124; z) p(z): add all paths that end in x
A: 3
Why: Score an image = sum rule: z is unknown, so add all paths to x (an integral for continuous z, which is the marginal likelihood). The product rule is for generating <span class="cite">L04 p.15</span>. Bayes' rule needs p(x) as an input <span class="cite">p.17</span>.
```

## 3 · The ELBO: KL divergence and the derivation

```keywords
chain | how the pieces connect | goal → problem → need → guess → measure → result | 1 Goal: maximise <code>log p<sub>θ</sub>(x)</code>. 2 Problem: <code>p<sub>θ</sub>(x)</code> is an integral with no formula. 3 Need: the posterior needs <code>p<sub>θ</sub>(x)</code> too. 4 Guess: encoder <code>q<sub>φ</sub>(z &#124; x) ≈ p<sub>θ</sub>(z &#124; x)</code>. 5 Measure: <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>. 6 Result: <code>log p<sub>θ</sub>(x) = ELBO + KL ≥ ELBO</code>. Therefore: maximise the ELBO over θ (decoder) and φ (encoder) = train a VAE. “Each step is forced by the previous one.” <span class="cite">L04 p.21</span> | A story you can retell in the exam in six lines.
kl | KL divergence | Kullback–Leibler | <code>D<sub>KL</sub>(q ‖ p) = ∫ q(z) log &#91;q(z)/p(z)&#93; dz = E<sub>q</sub>&#91;log q(z) − log p(z)&#93;</code>; discrete: <code>Σ<sub>z</sub> q(z) log &#91;q(z)/p(z)&#93;</code>. <strong>≥ 0, and = 0 only if q = p</strong> (Gibbs' inequality). Not symmetric: <code>q = (0.5, 0.5)</code>, <code>p = (0.9, 0.1)</code> gives <code>D<sub>KL</sub>(q‖p) = 0.51</code>, <code>D<sub>KL</sub>(p‖q) = 0.37</code>. “Asymmetric divergence (not a distance).” In the VAE the term <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ N(0, I))</code> pulls every code distribution towards the prior: centred (<code>μ → 0</code>), not a point (<code>σ → 1</code>). <span class="cite">L04 pp.22–23, 52</span> | Used twice: KL to the true posterior (the gap) and KL to the prior (the regulariser).
deriv | deriving the ELBO | step by step | Start from <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x)) = ∫ q log &#91;q / p<sub>θ</sub>(z &#124; x)&#93; dz</code>. Insert <code>p(z &#124; x) = p(z, x)/p(x)</code>: <code>= ∫ q log &#91;q p<sub>θ</sub>(x) / p<sub>θ</sub>(z, x)&#93; dz</code>. Split the log; because <code>∫ q dz = 1</code> the <code>log p<sub>θ</sub>(x)</code> term comes out: <code>= log p<sub>θ</sub>(x) + ∫ q log &#91;q / p<sub>θ</sub>(z, x)&#93; dz</code>. Insert <code>p(z, x) = p(x &#124; z) p(z)</code> and split the log: <code>= log p<sub>θ</sub>(x) + D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z)) − E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93;</code>. “Everything on the right is computable, except log p<sub>θ</sub>(x).” <span class="cite">L04 pp.24–30</span> | Highest exam value of the lecture. Learn the five moves: posterior = joint / evidence, ∫ q = 1, joint = likelihood × prior, split the log, KL definition.
elbo | ELBO and the VAE loss | evidence lower bound | Rearrange: <code>log p<sub>θ</sub>(x) − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x)) = E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. Left = what we want (<code>log p<sub>θ</sub>(x)</code> up, KL to the posterior down); right = what we can compute (reconstruction, and a KL that is closed form for Gaussians). <code>ℒ(θ, φ; x) = −L<sub>VAE</sub> ≤ log p<sub>θ</sub>(x)</code>, with <code>L<sub>VAE</sub>(θ, φ) = −E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; + D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. Training: <code>θ&#42;, φ&#42; = argmin L<sub>VAE</sub></code>. <span class="cite">L04 p.31</span> | “Minimising the VAE loss maximises the ELBO, a lower bound on the log-likelihood of the data.”
terms | ELBO term by term | reconstruction + KL regulariser | <code>ℒ = E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. Term 1: reconstruction; <code>log p<sub>θ</sub>(x &#124; z)</code> scores the decoding against the same <code>x</code> (auto-encoding). Term 2: KL regulariser, from <code>μ, σ</code> in closed form. The network is read off the ELBO: <code>q<sub>φ</sub>(z &#124; x)</code> → encoder, <code>p<sub>θ</sub>(x &#124; z)</code> → decoder, <code>p(z)</code> → prior. Max over φ trains the encoder, max over θ trains the decoder; one objective, SGD. “Term 1 = autoencoder loss of Part 1; term 2 fills its gaps.” <span class="cite">L04 p.32</span> | Term 2 is what turns an autoencoder into a generator.
gap | maximising the ELBO: the bound gap | two effects at once | Decoder θ: <code>ELBO ≤ log p<sub>θ</sub>(x)</code>, so raising the ELBO raises the likelihood. Encoder φ: the gap <code>log p<sub>θ</sub>(x) − ℒ = D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x)) ≥ 0</code>; raising the ELBO closes it, a better guess. Price: we optimise a bound; its maximiser can differ from the true <code>θ&#42;</code>. Objective: maximise <code>Σ<sub>i</sub> ℒ(θ, φ; x<sub>i</sub>)</code> jointly. <span class="cite">L04 p.33</span> | Gap = 0 exactly when q equals the true posterior (KL = 0 only if q = p).
```

```mcq
Q: [easy] Which statement about the KL divergence D<sub>KL</sub>(q ‖ p) is correct?
- It is symmetric: D<sub>KL</sub>(q‖p) = D<sub>KL</sub>(p‖q)
- It can be negative when q is narrower than p
- It is never negative and zero only when q = p
A: 3
Why: ≥ 0, = 0 only if q = p; not symmetric (0.51 vs 0.37) <span class="cite">L04 p.23</span>.

Q: [hard] How are the log-likelihood, the ELBO and the posterior gap related?
- log p<sub>θ</sub>(x) = ELBO + D<sub>KL</sub>(q<sub>φ</sub>(z&#124;x) ‖ p<sub>θ</sub>(z&#124;x)), so ELBO ≤ log p<sub>θ</sub>(x)
- log p<sub>θ</sub>(x) = ELBO − D<sub>KL</sub>(q<sub>φ</sub>(z&#124;x) ‖ p<sub>θ</sub>(z&#124;x)), so ELBO ≥ log p<sub>θ</sub>(x)
- log p<sub>θ</sub>(x) = ELBO + D<sub>KL</sub>(q<sub>φ</sub>(z&#124;x) ‖ p(z)), so ELBO ≤ log p<sub>θ</sub>(x)
A: 1
Why: The gap is the KL to the <em>true posterior</em>, not to the prior: <code>log p<sub>θ</sub>(x) − ℒ = D<sub>KL</sub>(q ‖ p<sub>θ</sub>(z &#124; x))</code> <span class="cite">L04 pp.31, 33</span>.

Q: [easy] In <code>log p<sub>θ</sub>(x) − D<sub>KL</sub>(q ‖ p<sub>θ</sub>(z &#124; x)) = E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; − D<sub>KL</sub>(q ‖ p(z))</code>, which side can we compute?
- The right side: the reconstruction term and the KL to the prior
- The left side: log p<sub>θ</sub>(x) and the KL to the true posterior
- Neither side: both still need the evidence p<sub>θ</sub>(x)
A: 1
Why: Left = what we want, right = what we can compute (reconstruction, and a KL that is closed form for Gaussians) <span class="cite">L04 p.31</span>.

Q: [hard] Which sequence of moves turns <code>D<sub>KL</sub>(q ‖ p<sub>θ</sub>(z &#124; x))</code> into <code>log p<sub>θ</sub>(x) + D<sub>KL</sub>(q ‖ p(z)) − E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93;</code>?
- p(z &#124; x) = p(z, x) · p(x); ∫ q dz = 1 pulls out log p<sub>θ</sub>(x); p(z, x) = p(x &#124; z) p(z); split the log; KL definition
- p(z &#124; x) = p(z, x) / p(x); ∫ q dz = 1 pulls out log p<sub>θ</sub>(x); p(z, x) = p(x &#124; z) p(z); split the log; KL definition
- p(z &#124; x) = p(z, x) / p(x); Gibbs' inequality pulls out log p<sub>θ</sub>(x); p(z, x) = p(x &#124; z) p(z); split the log; KL definition
A: 2
Why: The slide steps: posterior = joint / evidence, ∫ q dz = 1 (q is a distribution) takes log p<sub>θ</sub>(x) out, joint = likelihood × prior, split the log, KL definition <span class="cite">L04 pp.24–30</span>. Dividing, not multiplying, by p(x) is Bayes' rule <span class="cite">p.17</span>.
```

## 4 · The reparameterisation trick and the Gaussian VAE

```keywords
grad | gradient of the ELBO: decoder easy, encoder hard | score-function estimator | Decoder θ: easy. <code>q<sub>φ</sub></code> does not depend on θ, so the gradient moves inside the expectation, <code>∇<sub>θ</sub> E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; = E<sub>q</sub>&#91;∇<sub>θ</sub> log p<sub>θ</sub>(x &#124; z)&#93;</code>: sample <code>z ~ q<sub>φ</sub>(z &#124; x)</code>, then ordinary backprop. Encoder φ: hard. The distribution we average over depends on φ: <code>∇<sub>φ</sub> E<sub>q</sub>&#91;f(z)&#93; ≠ E<sub>q</sub>&#91;∇<sub>φ</sub> f(z)&#93;</code>; a drawn sample is just a number, with no backprop path to φ. The score-function estimator works but is unbiased with high variance (very noisy). <span class="cite">L04 p.35</span> | This is why a trick is needed at all.
reparam | reparameterisation trick | z = μ + σ ⊙ ε | Move the randomness out: draw <code>ε ~ N(0, I)</code> as an extra input, like the data (it does not depend on the encoder). Build <code>z</code> deterministically: <code>z = μ + σ ⊙ ε</code>, a shift and a scale, <code>∂z/∂μ = 1</code>, <code>∂z/∂σ = ε</code>, same distribution as before. Example: <code>μ = 0.5, σ = 1, ε = 0.3</code> → <code>z = 0.8</code>; same ε and <code>μ = 0.6</code> → <code>z = 0.9</code>: z follows μ smoothly. General form <code>z = 𝒯<sub>φ</sub>(x, ε)</code> with noise independent of φ; ⊙ is the element-wise product. <span class="cite">L04 p.36</span> | “Randomness becomes an input.” Quiz answer C <span class="cite">p.47</span>.
gaussvae | the Gaussian VAE | diagonal Gaussian encoder | Encoder: <code>q<sub>φ</sub>(z &#124; x) = N(z; μ, σ²I)</code>, with <code>μ</code> and <code>σ</code> from a network. Sample: <code>z = μ + σ ⊙ ε</code>, <code>ε ~ N(0, I)</code>. Decoder: <code>p<sub>θ</sub>(x &#124; z)</code> with mean <code>f<sub>θ</sub>(z)</code> → <code>x′</code>. Loss: reconstruction of <code>x</code> + <code>D<sub>KL</sub></code> to <code>N(0, I)</code>. “Gaussian VAE: encode to (μ, σ), sample z = μ + σ ⊙ ε, decode; loss = reconstruction + KL.” <span class="cite">L04 p.37</span> | One forward pass: encode, sample, decode.
klclosed | closed-form KL for Gaussians | no sampling needed | <code>D<sub>KL</sub>(N(μ, diag σ²) ‖ N(0, I)) = ½ Σ<sub>j</sub> (μ<sub>j</sub>² + σ<sub>j</sub>² − log σ<sub>j</sub>² − 1)</code>. <code>μ²</code>: codes with mean far from 0 cost, pulled to the centre. <code>σ² − log σ² − 1</code>: 0 at <code>σ = 1</code>, so codes may not become points. “No sampling needed: exact, from μ and σ.” Example <code>μ = (0.5, −1), σ = (1, 0.5)</code>: dim 1: <code>½(0.25 + 1 − 0 − 1) = 0.125</code>; dim 2: <code>½(1 + 0.25 + 1.386 − 1) = 0.818</code>; KL = 0.943. For diagonal q the KL is a sum over the J latent dimensions. In 1-D: <code>N(1,1)</code>: 0.50, <code>N(0, 0.5²)</code>: 0.32, <code>N(2, 0.5²)</code>: 2.32. <span class="cite">L04 pp.22, 38</span> | A guaranteed exam calculation: plug μ and σ into the formula and sum over dimensions.
```

```mcq
Q: [easy] What does the reparameterisation trick achieve?
- It makes the KL term zero by centring the codes
- It moves the randomness into ε, so gradients flow to μ and σ
- It lets the decoder be trained without an encoder
A: 2
Why: z = μ + σ ⊙ ε is a differentiable function of μ and σ, so the encoder can be trained by backpropagation <span class="cite">L04 pp.36, 47</span>.

Q: [hard] Which code distribution costs the most KL against the prior N(0, 1)?
- q = N(1, 1), a shifted unit Gaussian
- q = N(0, 0.5²), centred but too narrow
- q = N(2, 0.5²), shifted and narrow
A: 3
Why: The KL values are 0.50, 0.32 and 2.32: shifted <em>and</em> narrow costs most <span class="cite">L04 p.22</span>.

Q: [easy] What is the drawback of the score-function estimator for the encoder gradient?
- It is biased, although its variance is low
- It only works if the decoder is a Gaussian
- It is unbiased but has high variance: very noisy
A: 3
Why: The score-function estimator works, but it is unbiased with high variance, so it is very noisy; reparameterisation avoids it <span class="cite">L04 p.35</span>.

Q: [hard] Hypothetical: <code>z = μ + σ ε</code> with <code>ε = −2</code> fixed. The encoder raises σ from 1 to 1.1. What happens to z?
- z falls by 0.2, because ∂z/∂σ = ε = −2
- z rises by 0.1, because ∂z/∂σ = 1
- z does not change, because only μ shifts z
A: 1
Why: z = μ + σ ⊙ ε gives <code>∂z/∂μ = 1</code> and <code>∂z/∂σ = ε</code>. Here <code>Δz = ε Δσ = −2 · 0.1 = −0.2</code> <span class="cite">L04 p.36</span>.
```

## 5 · The VAE in practice: training, generation, balance, uses

```keywords
arch | VAE architecture | μ and log σ² heads | Encoder <code>g<sub>φ</sub>(x)</code>: CNN → two heads <code>μ</code> and <code>log σ²</code>, <code>J</code> values each. Sampling <code>z = μ + σ ⊙ ε</code>. Decoder <code>f<sub>θ</sub>(z)</code>: parameters of <code>p<sub>θ</sub>(x &#124; z)</code>: means (Gaussian) or sigmoid probabilities (Bernoulli). Loss: reconstruction <code>−log p<sub>θ</sub>(x &#124; z)</code> + <code>D<sub>KL</sub></code> from <code>μ, σ</code> in closed form. <code>σ = exp(½ log σ²) &gt; 0</code>. <span class="cite">L04 p.40</span> | The encoder predicts log σ² so that σ = exp(½ log σ²) is always positive.
loop | training loop (AEVB) | mini-batch, one ε per image | Per mini-batch: <code>mu, logvar = encoder(x)</code>; <code>eps = torch.randn&#95;like(mu)</code>; <code>z = mu + torch.exp(0.5&#42;logvar)&#42;eps</code>; <code>x&#95;hat = decoder(z)</code>; <code>rec</code> = squared error summed over pixels, mean over the batch; <code>kl = 0.5&#42;(mu&#42;&#42;2 + logvar.exp() - logvar - 1).sum(1).mean()</code>; <code>loss = rec + beta&#42;kl</code>; <code>zero&#95;grad, backward, step</code>. AEVB: mini-batch of <code>M</code> images, e.g. <code>M = 100</code>; one sample ε per image (<code>L = 1</code>) is enough for large M. Doubly stochastic: random mini-batch and random ε, still unbiased. One objective, encoder and decoder trained jointly by SGD / Adam. <span class="cite">L04 p.41</span> | The slide code is exactly the maths: reparameterisation line, closed-form KL line, weighted loss. See the code questions below.
gen | generation after training | ancestral sampling · temperature | <code>z ~ p(z) = N(0, I)</code> → decoder <code>f<sub>θ</sub>(z)</code> → new face. No input image, no encoder. Two uses of a trained VAE: reconstruct (encode a real face → z → decode) and generate (z from the prior → decode). “Works because the KL kept all training codes where N(0, I) samples.” Ancestral sampling: draw <code>z ~ p(z)</code>, then <code>x ~ p<sub>θ</sub>(x &#124; z)</code> (or take its mean). Sampling temperature: <code>z ~ N(0, τ²I)</code>; <code>τ &lt; 1</code> trades diversity for sample quality. <span class="cite">L04 p.42</span> | “The encoder is only needed for training and for editing real faces.”
klspace | what the KL does to the latent space | overlap · holes closed | Codes of test digits fill the prior region N(0, 1), and points between codes decode to plausible images. “The KL term closes the gaps of Part 1: random and in-between codes decode to plausible images.” <span class="cite">L04 p.43</span> | This is the answer to the gaps problem of the autoencoder <span class="cite">p.9</span>.
aevae | autoencoder vs VAE | comparison table | Encoder output: AE one latent point <code>z</code>; VAE distribution parameters <code>μ, σ</code>. Latent space: AE not necessarily structured; VAE regularised towards <code>N(0, I)</code>. Objective: AE reconstruction; VAE reconstruction + KL (= −ELBO). Generation by sampling: AE not reliable; VAE core capability. Interpolation: AE not guaranteed meaningful; VAE encouraged by the KL regularisation. <span class="cite">L04 p.44</span> | A classic table question: learn all five rows.
beta | balance of losses: β and posterior collapse | KL annealing · free bits | <code>L = −E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; + β · D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code>. KL too weak (<code>β → 0</code>): codes spread out like a plain AE; sharp reconstructions but holes in the latent space, bad samples. Balanced (<code>β = 1</code>): the ELBO itself; smooth latent space and reasonable reconstructions. KL too strong (<code>β ≫ 1</code>): <code>q<sub>φ</sub>(z &#124; x) ≈ p(z)</code> for every image, the code is ignored: <strong>posterior collapse</strong>, blurry, average faces (KL ≈ 0, decoder ignores z). Tips: KL annealing (β from 0 to 1 during training); free bits (no KL penalty below a minimum per dimension); learn σ² of the Gaussian decoder instead of tuning β. β (or the decoder σ²) sets the balance. <span class="cite">L04 p.45</span> | “Reconstruction pulls codes apart, KL pulls them together: too little KL = holes, too much = collapse.”
interp | latent interpolation and morphing attacks | z(α) | <code>z(α) = (1 − α) μ<sub>A</sub> + α μ<sub>B</sub></code>, <code>α ∈ &#91;0, 1&#93;</code>, with <code>μ<sub>A</sub> = μ<sub>φ</sub>(x<sub>A</sub>)</code>; decode each <code>z(α)</code>. Why it works: the KL makes neighbouring codes overlap, so every point on the line decodes to a plausible face. Why it matters: editing and data augmentation, but also <strong>morphing attacks</strong>: an image a face recogniser accepts as both identity A and identity B; a face at <code>α = 0.5</code> can match both (Exercise 4.4). <span class="cite">L04 p.49</span> | Links to the face-recognition lectures: a smooth latent space is also a risk for recognisers.
today | VAEs today | latent diffusion · VQ-VAE | Stable Diffusion encodes 512 × 512 × 3 images into 64 × 64 × 4 latents with a VAE-style autoencoder (tiny KL weight); the diffusion model then works in that compressed latent space (Lecture 6). Latent diffusion: a diffusion model trained on the codes <code>z = g<sub>φ</sub>(x)</code> of a pretrained autoencoder. The discrete alternative is VQ-VAE. Putting it together: how is a face made? <code>p<sub>θ</sub>(x, z) = p(z) p<sub>θ</sub>(x &#124; z)</code> (decoder); which code explains a face? <code>q<sub>φ</sub>(z &#124; x)</code> (encoder); how do we train? <code>L = −E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; + D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code> with <code>z = μ + σ ⊙ ε</code>; how do we generate? <code>z ~ N(0, I), x = f<sub>θ</sub>(z)</code> (decoder only). <span class="cite">L04 pp.50–51</span> | Next lectures: GANs (lecture 5), diffusion in a VAE latent space (lecture 6) <span class="cite">p.51</span>.
```

<div class="key"><strong>Takeaways on the slide</strong> <span class="cite">L04 p.53</span><br/>1 Autoencoders compress and reconstruct; the denoising variant learns robust features, but neither is trained for reliable sampling from a prior.<br/>2 A generative model learns p(x); a VAE draws a simple latent z ~ N(0, I) and decodes it into an image.<br/>3 The VAE loss = reconstruction + KL; the reparameterisation trick makes it trainable, and it is the negative ELBO, a lower bound on log p<sub>θ</sub>(x).<br/><em>The slide shows three takeaways, although its title says five.</em> Key concepts <span class="cite">p.52</span>: ELBO, KL divergence, reparameterisation trick, Bayes' rule.</div>

```mcq
Q: [easy] How do you generate a new face with a trained VAE?
- Sample z ~ N(0, I) and decode it; no encoder is needed
- Encode a real face, add noise to z, and decode it
- Run the encoder on random pixels and decode the result
A: 1
Why: Generation = z ~ p(z) → decoder; “the encoder is only needed for training and for editing real faces” <span class="cite">L04 p.42</span>.

Q: [hard] A VAE trained with β ≫ 1 produces blurry, average faces. What is happening?
- The KL is too weak, so codes spread out and leave holes
- Posterior collapse: q(z &#124; x) ≈ p(z) for every image, so the decoder ignores z
- The encoder outputs a single point instead of a distribution
A: 2
Why: Too strong a KL pushes every q(z &#124; x) towards the prior: the code is ignored <span class="cite">L04 p.45</span>. Too weak a KL gives holes instead.

Q: [easy] Which row of the autoencoder versus VAE comparison is correct?
- Latent space: AE regularised towards N(0, I); VAE not necessarily structured
- Generation by sampling: AE not reliable; VAE a core capability
- Training objective: AE reconstruction + KL; VAE reconstruction only
A: 2
Why: The table: AE = one latent point, not necessarily structured, reconstruction only, sampling not reliable; VAE = (μ, σ), regularised towards N(0, I), reconstruction + KL (= −ELBO), sampling is a core capability <span class="cite">L04 p.44</span>.

Q: [hard] Prior samples z ~ N(0, I) of a trained VAE often decode to implausible faces. Which change, without retraining, trades diversity for quality?
- Sample with τ &gt; 1, z ~ N(0, τ²I), which trades diversity for quality
- Run the encoder on random pixels and decode the result
- Sample with τ &lt; 1, z ~ N(0, τ²I): less diversity, better quality
A: 3
Why: Sampling temperature: <code>z ~ N(0, τ²I)</code>, and τ &lt; 1 trades diversity for sample quality <span class="cite">L04 p.42</span>. Generation needs no encoder and no input image, so the second option cannot be right.
```

<h2 id="recall">6 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
notation: φ, θ, z, x′ | φ encoder, θ decoder; q = guess, p = model; z ∈ ℝ<sup>J</sup>, J ≪ D.
autoencoder | Compress to z (J ≪ D), reconstruct x′; trained by reconstruction error.
denoising autoencoder | Corrupt x, reconstruct clean x: robust features, still no prior.
why an autoencoder cannot generate | AE codes are isolated points, no prior; VAE pulls q(z&#124;x) to N(0, I).
prior, likelihood, posterior, evidence | Prior p(z); likelihood = decoder; posterior = encoder; evidence p(x).
latent variable model and generation | Sample z ~ N(0, I), then decode; p(x, z) = p(x &#124; z) p(z).
likelihood and maximum likelihood | Pick θ that makes the observed data most probable.
log-likelihood and NLL | Max likelihood = max log-likelihood = min NLL.
product rule and sum rule | Generate = one path, multiply; score = all paths, add.
marginal likelihood is intractable | ∫ over all codes; no closed form; only a tiny region of z explains a face.
the posterior and Bayes' rule | Posterior = likelihood × prior / evidence; needs p(x), so intractable.
variational inference and amortised inference | Encoder = learned guess q(z&#124;x) ≈ p(z&#124;x); one network for all faces.
the VAE as a graphical model | Generative model (decoder) + inference model (encoder), one objective.
how the pieces connect | likelihood → integral → posterior → encoder guess → KL → ELBO → VAE.
KL divergence | E<sub>q</sub>&#91;log q − log p&#93; ≥ 0, = 0 iff q = p, not symmetric.
deriving the ELBO | KL(q‖p(z&#124;x)) = log p(x) + KL(q‖p(z)) − E<sub>q</sub>&#91;log p(x&#124;z)&#93;.
ELBO and the VAE loss | ELBO = E<sub>q</sub>&#91;log p(x&#124;z)&#93; − KL(q‖p(z)) ≤ log p(x); loss = −ELBO.
ELBO term by term | Term 1 reconstruction (AE loss), term 2 KL to the prior.
maximising the ELBO: the bound gap | log p(x) − ELBO = KL(q‖p(z&#124;x)) ≥ 0; ELBO up closes the gap.
gradient of the ELBO: decoder easy, encoder hard | θ: sample and backprop. φ: the sampling distribution depends on φ.
reparameterisation trick | Randomness into ε; z = μ + σ ⊙ ε is differentiable in μ, σ.
the Gaussian VAE | Encode to (μ, σ), sample z = μ + σ ⊙ ε, decode; loss = rec + KL.
closed-form KL for Gaussians | ½ Σ (μ² + σ² − log σ² − 1): 0 at μ = 0, σ = 1.
VAE architecture | CNN → (μ, log σ²) → z → decoder → pixel distribution; loss = rec + KL.
training loop (AEVB) | Encode, sample ε, reparameterise, decode, rec + β·KL, backprop.
generation after training | z ~ N(0, I) → decoder; encoder not needed; τ &lt; 1 = quality over diversity.
what the KL does to the latent space | KL makes codes fill the prior region; in-between codes decode well.
autoencoder vs VAE | AE: point, unstructured, rec only; VAE: (μ, σ), N(0, I), rec + KL.
balance of losses: β and posterior collapse | β → 0: holes; β = 1: ELBO; β ≫ 1: posterior collapse.
latent interpolation and morphing attacks | Line between μ<sub>A</sub> and μ<sub>B</sub>; smooth morph; morphing attack risk.
VAEs today | Latent diffusion uses a VAE-style autoencoder; VQ-VAE = discrete codes.
```

<h2 id="tf">7 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
T | [easy] In a VAE the prior over the latent code is p(z) = N(0, I). | True. Codes before seeing any face come from a standard normal <span class="cite">L04 p.11</span>.
F | [easy] A plain autoencoder's encoder outputs a distribution over codes (μ, σ). | False. It outputs one latent point z; the VAE outputs distribution parameters μ, σ <span class="cite">L04 p.44</span>.
T | [easy] D<sub>KL</sub>(q ‖ p) ≥ 0, and it is 0 only if q = p. | True. Gibbs' inequality <span class="cite">L04 p.23</span>.
F | [easy] To generate new faces after training, a VAE needs the encoder. | False. Sample z ~ N(0, I) and decode; no input image and no encoder <span class="cite">L04 p.42</span>.
F | [easy] The ELBO is an upper bound on log p<sub>θ</sub>(x). | False. It is a lower bound: ELBO ≤ log p<sub>θ</sub>(x) <span class="cite">L04 p.31</span>.
T | [easy] In the latent variable model, p<sub>θ</sub>(x, z) = p<sub>θ</sub>(x &#124; z) p(z): first the code, then the image. | True. Sample the code z from the prior, then the image from p<sub>θ</sub>(x &#124; z) <span class="cite">L04 p.12</span>.
F | [easy] The evidence p<sub>θ</sub>(x) is the distribution of the code after seeing the image x. | False. That is the posterior p<sub>θ</sub>(z &#124; x). The evidence is the probability of the image itself, the normalising constant of Bayes' rule <span class="cite">L04 p.17</span>.
T | [easy] Maximum likelihood, maximum log-likelihood and minimum NLL give the same θ&#42;. | True. The log only grows, so the best θ stays the same: product becomes sum, and the NLL is the loss form <span class="cite">L04 p.14</span>.
F | [easy] Free bits means that the KL weight β rises from 0 to 1 during training. | False. That is KL annealing. Free bits: no KL penalty below a minimum per dimension <span class="cite">L04 p.45</span>.
T | [easy] The decoder outputs the parameters of p<sub>θ</sub>(x &#124; z): means (Gaussian) or sigmoid probabilities (Bernoulli). | True. Architecture slide: the decoder f<sub>θ</sub> maps ℝ<sup>J</sup> to the parameters of p<sub>θ</sub>(x &#124; z) <span class="cite">L04 p.40</span>.
F | [hard] D<sub>KL</sub>(q ‖ p) = D<sub>KL</sub>(p ‖ q) for all distributions. | False. Not symmetric: for q = (0.5, 0.5), p = (0.9, 0.1) it is 0.51 versus 0.37 <span class="cite">L04 p.23</span>.
F | [hard] If we sample z directly from N(μ, σ²), there is a straightforward backprop path to μ and σ. | False. A drawn sample is just a number; the reparameterisation z = μ + σ ⊙ ε creates the path <span class="cite">L04 pp.35–36</span>.
T | [hard] Maximising the ELBO over the encoder parameters φ closes the gap D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x)). | True. The gap between log p<sub>θ</sub>(x) and the ELBO is exactly this KL; raising the ELBO closes it <span class="cite">L04 p.33</span>.
F | [hard] For a diagonal Gaussian q<sub>φ</sub>, the KL to N(0, I) has to be estimated by sampling. | False. It is exact and cheap in closed form from μ and σ: no sampling needed <span class="cite">L04 p.38</span>.
T | [hard] The bound is tight (gap 0) exactly when q<sub>φ</sub>(z &#124; x) equals the true posterior p<sub>θ</sub>(z &#124; x). | True. Gap = D<sub>KL</sub>(q ‖ p<sub>θ</sub>(z &#124; x)), which is 0 only if q = p <span class="cite">L04 pp.23, 33</span>.
T | [hard] Because we maximise a bound, the ELBO's maximiser can differ from the true maximum-likelihood θ&#42;. | True. The slide names this as the price: the ELBO lies below log p<sub>θ</sub>(x), and their maxima can differ <span class="cite">L04 p.33</span>.
F | [hard] For large mini-batches (M = 100), an unbiased gradient needs several samples ε per image (L &gt; 1). | False. One sample ε per image (L = 1) is enough for large M; training is doubly stochastic (random mini-batch, random ε), still unbiased <span class="cite">L04 p.41</span>.
T | [hard] The decoder gradient can move inside the expectation, ∇<sub>θ</sub> E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; = E<sub>q</sub>&#91;∇<sub>θ</sub> log p<sub>θ</sub>(x &#124; z)&#93;, because q<sub>φ</sub> does not depend on θ. | True. That is why the decoder is the easy case: sample z ~ q<sub>φ</sub>(z &#124; x), then ordinary backpropagation. For φ the averaged distribution depends on φ <span class="cite">L04 p.35</span>.
F | [hard] The KL term D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ N(0, I)) pushes σ towards 0, so that each code becomes a sharp point. | False. It pulls towards the prior: centred (μ → 0) and not a point (σ → 1). The term σ² − log σ² − 1 is 0 at σ = 1 <span class="cite">L04 pp.22, 38</span>.
T | [hard] Latent diffusion trains a diffusion model on the codes z = g<sub>φ</sub>(x) of a pretrained autoencoder; Stable Diffusion uses a VAE-style one with a tiny KL weight. | True. 512 × 512 × 3 images are encoded into 64 × 64 × 4 latents; the diffusion model works in that compressed space <span class="cite">L04 p.50</span>.
```

<h2 id="whatis">8 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] an autoencoder? | Encoder <code>z = g<sub>φ</sub>(x)</code> and decoder <code>x′ = f<sub>θ</sub>(z)</code> trained jointly to reconstruct the input, <code>L<sub>AE</sub> = (1/N) Σ ‖x<sub>i</sub> − f<sub>θ</sub>(g<sub>φ</sub>(x<sub>i</sub>))‖²</code>. The bottleneck <code>J ≪ D</code> (e.g. 12,288 → 128) keeps only what is needed to rebuild the image. Use: compression, features, denoising. It is not trained for sampling from a prior <span class="cite">L04 pp.7, 9</span>.
[easy] a denoising autoencoder? | Corrupt the input (mask a fraction to zero or add Gaussian noise) and reconstruct the clean <code>x</code>. Copying is no longer possible, so it learns robust features that capture the structure of the data, with less overfitting <span class="cite">L04 p.8</span>.
[easy] the KL divergence? | <code>D<sub>KL</sub>(q ‖ p) = E<sub>q</sub>&#91;log q(z) − log p(z)&#93;</code>: the average under q of the log-ratio q/p. Never negative, zero only for q = p, not symmetric. In the VAE it keeps the codes close to <code>N(0, I)</code> <span class="cite">L04 pp.22–23</span>.
[easy] the reparameterisation trick? | Draw <code>ε ~ N(0, I)</code> as an extra input and compute <code>z = μ + σ ⊙ ε</code>. The sample is now a deterministic, differentiable function of <code>μ</code> and <code>σ</code> (<code>∂z/∂μ = 1</code>, <code>∂z/∂σ = ε</code>), so backpropagation reaches the encoder <span class="cite">L04 p.36</span>.
[easy] latent interpolation, and why can it be risky? | <code>z(α) = (1 − α) μ<sub>A</sub> + α μ<sub>B</sub></code>, decode each <code>z(α)</code>: a gradual change from person A to person B, possible because the KL makes neighbouring codes overlap. Risk: a morphing attack, an image a recogniser accepts as both identities (<code>α = 0.5</code>) <span class="cite">L04 p.49</span>.
[easy] the prior, and what is it in a VAE? | A distribution <code>p(z)</code> over the latent space from which codes are sampled: the codes before seeing any face. In a VAE <code>p(z) = N(0, I)</code>. The KL term pulls every <code>q<sub>φ</sub>(z &#124; x)</code> towards it, so neighbouring codes overlap and <code>z ~ p(z)</code> tends to decode to a plausible image. A plain autoencoder has no prior <span class="cite">L04 pp.9, 11</span>.
[easy] a latent variable model, and how does it generate a face? | A latent variable is an unobserved <code>z</code> with a simple prior <code>p(z) = N(0, I)</code>; the model is <code>p<sub>θ</sub>(x, z) = p<sub>θ</sub>(x &#124; z) p(z)</code>: first the code, then the image. Two steps with the true parameters θ&#42;: 1 <code>z<sub>i</sub> ~ p(z)</code>, 2 <code>x<sub>i</sub> ~ p<sub>θ&#42;</sub>(x &#124; z = z<sub>i</sub>)</code>. A short code (pose, identity, expression, light) is enough, and a Gaussian z through a deep decoder gives a complex <code>p<sub>θ</sub>(x)</code> <span class="cite">L04 p.12</span>.
[easy] maximum likelihood? | The likelihood <code>L(θ) = p<sub>θ</sub>(x₁) · … · p<sub>θ</sub>(x<sub>N</sub>)</code> says how probable the training images are under θ. Maximum likelihood picks <code>θ&#42; = argmax<sub>θ</sub> L(θ)</code>, the θ that makes the observed data most probable. Example: 5 faces, 3 smile, <code>L(0.5) = 0.031</code>, <code>L(0.6) = 0.035</code> (largest), <code>L(0.9) = 0.007</code>, so <code>θ&#42; = 3/5 = 0.6</code> <span class="cite">L04 p.13</span>.
[easy] the product rule and the sum rule, and which does a VAE use for what? | Product rule <code>p(z, x) = p(x &#124; z) p(z)</code>: <strong>generate</strong>, follow one path and multiply (<code>0.3 · 0.9 = 0.27</code>). Sum rule <code>p(x) = Σ<sub>z</sub> p(z, x)</code>: <strong>score an image</strong>, z is unknown, so add all paths that end in x (<code>0.27 + 0.14 = 0.41</code>); an integral for continuous z. In the VAE, generating is the product rule; the likelihood <code>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz</code> is the sum rule <span class="cite">L04 p.15</span>.
[easy] ancestral sampling, and what is the sampling temperature? | Ancestral sampling: draw <code>z ~ p(z)</code>, then <code>x ~ p<sub>θ</sub>(x &#124; z)</code> (or take its mean <code>f<sub>θ</sub>(z)</code>). No input image and no encoder. Sampling temperature: <code>z ~ N(0, τ²I)</code>; <code>τ &lt; 1</code> trades diversity for sample quality <span class="cite">L04 p.42</span>.
[hard] the ELBO, and what is the gap to log p<sub>θ</sub>(x)? | <code>ℒ = E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p(z))</code> (reconstruction minus KL regulariser). It equals <code>log p<sub>θ</sub>(x) − D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>, so <code>ELBO ≤ log p<sub>θ</sub>(x)</code>; the gap is the KL from the guess to the true posterior, ≥ 0. VAE loss = −ELBO <span class="cite">L04 pp.31, 33</span>.
[hard] the intractable marginal likelihood, and why can we not just sample the prior? | <code>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz</code> averages the probability of <code>x</code> over all codes. The decoder is a deep network, so there is no formula; sampling <code>z ~ p(z)</code> fails because almost every random z explains this face badly (<code>p<sub>θ</sub>(x &#124; z) ≈ 0</code>), so naive Monte Carlo needs far too many samples. The posterior <code>p<sub>θ</sub>(x &#124; z) p(z) / p<sub>θ</sub>(x)</code> needs it too <span class="cite">L04 pp.16–17</span>.
[hard] variational and amortised inference? | Variational inference: approximate the intractable posterior by the closest member of a simple family, here <code>q<sub>φ</sub>(z &#124; x) = N(μ<sub>φ</sub>(x), diag σ<sub>φ</sub>²(x))</code>. Amortised: one encoder network for all images instead of separate parameters per image, so inference is one forward pass, with no per-image optimisation <span class="cite">L04 p.18</span>.
[hard] the closed-form Gaussian KL, term by term? | <code>½ Σ<sub>j</sub> (μ<sub>j</sub>² + σ<sub>j</sub>² − log σ<sub>j</sub>² − 1)</code>. <code>μ²</code> pulls the means to the centre (μ → 0). <code>σ² − log σ² − 1</code> is 0 at σ = 1 and penalises both too narrow and too wide codes, so codes cannot become points. Exact, from μ and σ, no sampling <span class="cite">L04 p.38</span>.
[hard] posterior collapse, and how is it fought? | <code>q<sub>φ</sub>(z &#124; x) ≈ p(z)</code> for all <code>x</code>: KL ≈ 0 and the decoder ignores z, giving blurry average faces (typical for KL too strong, <code>β ≫ 1</code>). Remedies: KL annealing (β from 0 to 1), free bits (no KL penalty below a minimum per dimension), learning σ² of the Gaussian decoder instead of tuning β <span class="cite">L04 p.45</span>.
[hard] the log-likelihood, and why do we take the log? | <code>log L(θ) = Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>)</code>, since <code>log(a · b) = log a + log b</code>. Three reasons: 1 same answer, the log only grows, so the best θ stays the same; 2 works on a computer, a product of 1,000 small numbers becomes 0 and a sum of logs does not; 3 a loss to minimise, <code>L<sub>NLL</sub>(θ) = −Σ<sub>i</sub> log p<sub>θ</sub>(x<sub>i</sub>)</code>. Smile example: <code>log L = 3 log θ + 2 log(1 − θ)</code>, same peak <code>θ&#42; = 0.6</code> <span class="cite">L04 p.14</span>.
[hard] AEVB training, and what does “doubly stochastic” mean? | Per step: a random mini-batch of <code>M</code> images (e.g. <code>M = 100</code>), one sample <code>ε</code> per image (<code>L = 1</code>, enough for large M), encode, reparameterise, decode, loss = reconstruction + KL, backprop, update. Encoder and decoder are trained jointly by SGD / Adam. Doubly stochastic: random mini-batch <em>and</em> random ε, the gradient is still unbiased; <code>(N/M) Σ<sub>i</sub> ∇ℒ(x<sub>i</sub>)</code> estimates the full gradient <span class="cite">L04 p.41</span>.
[hard] the autoencoder versus the VAE: how do they differ? | Encoder output: AE one latent point z, VAE distribution parameters μ, σ. Latent space: AE not necessarily structured, VAE regularised towards <code>N(0, I)</code>. Objective: AE reconstruction, VAE reconstruction + KL (= −ELBO). Generation by sampling: AE not reliable, VAE a core capability. Interpolation: AE not guaranteed meaningful, VAE encouraged by the KL regularisation <span class="cite">L04 p.44</span>.
[hard] the VAE as a graphical model: what do the solid and dashed arrows mean, and what is optimised? | Solid arrows: the generative model <code>p(z) p<sub>θ</sub>(x &#124; z)</code> (θ, decoder). Dashed arrows: the inference model <code>q<sub>φ</sub>(z &#124; x) = N(μ<sub>φ</sub>(x), diag σ<sub>φ</sub>²(x)) ≈ p<sub>θ</sub>(z &#124; x)</code> (φ, encoder). One objective, a lower bound of <code>log p<sub>θ</sub>(x)</code>, optimised jointly in φ and θ by SGD on mini-batches: approximately maximum likelihood. Bonus: it minimises <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>, cheap approximate inference for new data. The plate repeats the variables for N i.i.d. data points <span class="cite">L04 p.19</span>.
[hard] the chain of reasoning from the goal to the VAE? | 1 Goal: maximise <code>log p<sub>θ</sub>(x)</code>. 2 Problem: <code>p<sub>θ</sub>(x) = ∫ p<sub>θ</sub>(x &#124; z) p(z) dz</code> has no formula. 3 Need: the posterior needs <code>p<sub>θ</sub>(x)</code> too. 4 Guess: an encoder <code>q<sub>φ</sub>(z &#124; x) ≈ p<sub>θ</sub>(z &#124; x)</code>. 5 Measure: <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>. 6 Result: <code>log p<sub>θ</sub>(x) = ELBO + KL ≥ ELBO</code>. Therefore maximise the ELBO over θ (decoder) and φ (encoder): that is training a VAE. Each step is forced by the previous one <span class="cite">L04 p.21</span>.
```

<h2 id="calc">9 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] Hypothetical: one latent dimension with <code>μ = 2</code>, <code>σ = 1</code>. What is <code>D<sub>KL</sub>(N(μ, σ²) ‖ N(0, 1))</code>?
S: <code>½(μ² + σ² − log σ² − 1) = ½(4 + 1 − 0 − 1) = 2</code>. Only the mean is off, so the cost is <code>μ²/2</code>. Compare <code>N(1, 1)</code> = 0.50 on the slide <span class="cite">L04 pp.22, 38</span>.

Q: [easy] Smile model with 5 faces, 3 smiling: <code>L(θ) = θ³(1 − θ)²</code>. Compute <code>L(0.7)</code> and compare with <code>L(0.6) = 0.035</code>.
S: <code>0.7³ · 0.3² = 0.343 · 0.09 = 0.0309</code>, smaller than 0.0346 at 0.6. The maximum is at <code>θ&#42; = 3/5 = 0.6</code>, the fraction of smiling faces <span class="cite">L04 p.13</span>.

Q: [easy] Smile tree example: <code>p(smile) = 0.3</code>, <code>p(up &#124; smile) = 0.9</code>, <code>p(up &#124; no) = 0.2</code>. What is <code>p(no smile &#124; up)</code>?
S: Evidence <code>p(up) = 0.3·0.9 + 0.7·0.2 = 0.27 + 0.14 = 0.41</code>. <code>p(no &#124; up) = 0.14/0.41 = 0.341</code>; with <code>p(smile &#124; up) = 0.27/0.41 = 0.66</code> they add to 1 <span class="cite">L04 pp.15, 17</span>.

Q: [easy] Hypothetical: <code>μ = 0.5</code>, <code>σ = 2</code>, <code>ε = −0.5</code>. Compute <code>z = μ + σ ε</code>, <code>∂z/∂μ</code> and <code>∂z/∂σ</code>.
S: <code>z = 0.5 + 2·(−0.5) = −0.5</code>. <code>∂z/∂μ = 1</code>, <code>∂z/∂σ = ε = −0.5</code>. Slide example: <code>μ = 0.5, σ = 1, ε = 0.3</code> → 0.8 <span class="cite">L04 p.36</span>.

Q: [easy] Hypothetical: <code>μ<sub>A</sub> = (1, −2)</code>, <code>μ<sub>B</sub> = (3, 2)</code>. Decode which codes for <code>α = 0.25</code> and <code>α = 0.5</code>?
S: <code>z(α) = (1 − α) μ<sub>A</sub> + α μ<sub>B</sub></code>. <code>α = 0.25</code>: <code>0.75·(1, −2) + 0.25·(3, 2) = (1.5, −1)</code>. <code>α = 0.5</code>: <code>(2, 0)</code>, the midpoint <span class="cite">L04 p.49</span>.

Q: [easy] Compare the compression of a face code (<code>D = 64·64·3 → J = 128</code>) with the Stable Diffusion latent (<code>512 × 512 × 3 → 64 × 64 × 4</code>). Which shrinks more, and by what factor?
S: Face: <code>D = 64·64·3 = 12,288</code>, so <code>12,288 / 128 = 96</code>. Stable Diffusion: <code>512·512·3 = 786,432</code> values and <code>64·64·4 = 16,384</code>, so <code>786,432 / 16,384 = 48</code>. The face bottleneck of the example is twice as strong as the Stable Diffusion latent <span class="cite">L04 pp.7, 50</span>.

Q: [easy] Smile model, 5 faces, 3 smiling: <code>log L(θ) = 3 log θ + 2 log(1 − θ)</code>. Compute <code>log L</code> at <code>θ = 0.5</code> and <code>θ = 0.6</code>, and the NLL at <code>θ = 0.6</code>. Which θ is better?
S: <code>θ = 0.5</code>: <code>5 log 0.5 = −3.466</code> (and <code>e<sup>−3.466</sup> = 0.031 = L(0.5)</code>). <code>θ = 0.6</code>: <code>3 log 0.6 + 2 log 0.4 = −1.532 − 1.833 = −3.365</code> (<code>e<sup>−3.365</sup> = 0.035</code>). <code>L<sub>NLL</sub>(0.6) = 3.365</code>. θ = 0.6 is better: larger log-likelihood, smaller NLL, same peak as <code>L</code> <span class="cite">L04 pp.13–14</span>.

Q: [easy] Hypothetical: a data set of <code>N = 50,000</code> images is trained with mini-batches of <code>M = 100</code>. By which factor is the sum of the mini-batch gradients <code>Σ<sub>i</sub> ∇ℒ(x<sub>i</sub>)</code> scaled to estimate the full gradient?
S: <code>(N/M) Σ<sub>i=1</sub><sup>M</sup> ∇ℒ(x<sub>i</sub>)</code>: the factor is <code>N/M = 50,000 / 100 = 500</code>. The mini-batch has 1/500 of the images, so its sum is scaled up by 500; with one sample ε per image (<code>L = 1</code>) the estimate is still unbiased <span class="cite">L04 p.41</span>.

Q: [easy] Hypothetical: the encoder returns <code>μ = (0.5, −1)</code>, <code>σ = (1, 0.5)</code> (as in the KL example) and the noise is <code>ε = (0.3, −0.8)</code>. Compute <code>z = μ + σ ⊙ ε</code>.
S: ⊙ is the element-wise product: <code>z<sub>1</sub> = 0.5 + 1·0.3 = 0.8</code>, <code>z<sub>2</sub> = −1 + 0.5·(−0.8) = −1.4</code>. So <code>z = (0.8, −1.4)</code>. Dimension 1 matches the slide example (μ = 0.5, σ = 1, ε = 0.3 → 0.8) <span class="cite">L04 pp.36, 38</span>.

Q: [easy] Hypothetical: the encoder's log-variance head returns <code>log σ² = (0, −2, 2)</code>. Compute <code>σ = exp(½ log σ²)</code> in each dimension.
S: <code>exp(0) = 1</code>; <code>exp(−1) = 0.368</code>; <code>exp(1) = 2.718</code>. Every σ is positive, whatever the sign of log σ²; <code>log σ² = 0</code> is <code>σ = 1</code>, the prior's width <span class="cite">L04 p.40</span>.

Q: [hard] Hypothetical: <code>μ = (1, 0)</code>, <code>σ = (0.5, 2)</code>. Compute the KL to <code>N(0, I)</code> per dimension and in total.
S: Dim 1: <code>½(1 + 0.25 − log 0.25 − 1) = ½(0.25 + 1.386) = 0.818</code>. Dim 2: <code>½(0 + 4 − log 4 − 1) = ½(3 − 1.386) = 0.807</code>. Total <code>1.625</code>. A σ above 1 costs about as much as a σ of 0.5: the KL penalises both <span class="cite">L04 p.38</span>.

Q: [hard] Hypothetical: for one image <code>log p<sub>θ</sub>(x) = −100</code> and the gap <code>D<sub>KL</sub>(q ‖ p<sub>θ</sub>(z &#124; x)) = 3</code>. The reconstruction term is <code>E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; = −98</code>. Find the ELBO, <code>D<sub>KL</sub>(q ‖ p(z))</code> and <code>L<sub>VAE</sub></code>.
S: ELBO = <code>log p − gap = −100 − 3 = −103</code>. Also <code>ELBO = rec − KL(q‖p(z))</code>, so <code>−103 = −98 − KL</code> gives <code>KL(q‖p(z)) = 5</code>. <code>L<sub>VAE</sub> = −ELBO = 103</code>, and <code>103 = 98 + 5</code>. The ELBO ≤ log p, as it must <span class="cite">L04 pp.31, 33</span>.

Q: [hard] Hypothetical: per image, reconstruction loss <code>rec = 120</code> and <code>KL = 8</code>. Compute <code>L = rec + β·KL</code> for <code>β = 0.1, 1, 4</code> and say which one is the ELBO.
S: <code>β = 0.1</code>: 120.8. <code>β = 1</code>: 128, the negative ELBO. <code>β = 4</code>: 152. Larger β weighs the KL more, so training pushes the KL down (towards collapse); smaller β lets the codes spread out <span class="cite">L04 pp.41, 45</span>.

Q: [hard] Discrete distributions <code>q = (0.8, 0.2)</code> and <code>p = (0.5, 0.5)</code>. Compute <code>D<sub>KL</sub>(q ‖ p)</code> and <code>D<sub>KL</sub>(p ‖ q)</code> with natural logs.
S: <code>D<sub>KL</sub>(q‖p) = 0.8 log 1.6 + 0.2 log 0.4 = 0.376 − 0.183 = 0.193</code>. <code>D<sub>KL</sub>(p‖q) = 0.5 log 0.625 + 0.5 log 2.5 = −0.235 + 0.458 = 0.223</code>. Both are positive and different: not symmetric (slide: 0.51 versus 0.37) <span class="cite">L04 p.23</span>.

Q: [hard] A product of 1,000 likelihood values, each 0.01, is multiplied on a computer. What happens, and what is the log-likelihood?
S: <code>0.01<sup>1000</sup> = 10<sup>−2000</sup></code>, which underflows to 0 in floating point. The sum of logs is fine: <code>1000 · log 0.01 = −4605.2</code>, so <code>L<sub>NLL</sub> = 4605.2</code>. Reason 2 for taking the log <span class="cite">L04 p.14</span>.

Q: [hard] Hypothetical: for the same x and decoder, <code>log p<sub>θ</sub>(x) = −90</code>. Encoder A reaches <code>ELBO = −95</code>, encoder B <code>ELBO = −92</code>. Find the gaps and <code>L<sub>VAE</sub></code> of both, say which guesses the posterior better, and whether <code>ELBO = −88</code> is possible.
S: Gap = <code>log p<sub>θ</sub>(x) − ℒ = D<sub>KL</sub>(q ‖ p<sub>θ</sub>(z &#124; x))</code>. A: <code>−90 − (−95) = 5</code>, <code>L<sub>VAE</sub> = 95</code>. B: <code>−90 − (−92) = 2</code>, <code>L<sub>VAE</sub> = 92</code>. B has the smaller KL to the true posterior, so it is the better guess (and the lower loss). <code>ELBO = −88</code> is impossible: it would give a gap of −2, but the gap is ≥ 0 (ELBO ≤ log p<sub>θ</sub>(x)) <span class="cite">L04 pp.31, 33</span>.

Q: [hard] Hypothetical: <code>J = 128</code> latent dimensions, and every dimension has <code>μ<sub>j</sub> = 0</code>, <code>σ<sub>j</sub> = 0.5</code>. Compute <code>D<sub>KL</sub>(q ‖ N(0, I))</code> and compare with one dimension.
S: One dimension: <code>½(0 + 0.25 − log 0.25 − 1) = ½(0.25 + 1.386 − 1) = 0.318</code> (the slide's 0.32 for <code>N(0, 0.5²)</code>). For a diagonal q the KL is a sum over the J dimensions: <code>128 · 0.318 = 40.7</code>. The KL grows with J, although each code is only a little too narrow <span class="cite">L04 pp.22, 38</span>.

Q: [hard] Hypothetical: three codes <code>z ∈ {A, B, C}</code> with prior <code>p(z) = (0.5, 0.3, 0.2)</code> and likelihoods <code>p(x &#124; z) = (0.1, 0.4, 0.9)</code> for an observed image x. Compute the evidence <code>p(x)</code> and the posterior <code>p(z &#124; x)</code>.
S: Sum rule: <code>p(x) = 0.5·0.1 + 0.3·0.4 + 0.2·0.9 = 0.05 + 0.12 + 0.18 = 0.35</code>. Bayes' rule: <code>p(A &#124; x) = 0.05/0.35 = 0.143</code>, <code>p(B &#124; x) = 0.12/0.35 = 0.343</code>, <code>p(C &#124; x) = 0.18/0.35 = 0.514</code>; they add to 1. Code C explains x best although its prior is the smallest <span class="cite">L04 pp.15, 17</span>.

Q: [hard] Hypothetical: a mini-batch has <code>M = 2</code> images, <code>J = 2</code>. Squared-error reconstruction per image: 12 and 8. Image 1: <code>μ = (0.5, −1)</code>, <code>σ = (1, 0.5)</code> (the slide's KL example); image 2: <code>μ = (0, 0)</code>, <code>σ = (1, 1)</code>. Compute <code>loss = rec + β · kl</code> as in the training loop for <code>β = 1</code> and <code>β = 2</code>.
S: <code>rec</code> = mean over the batch = <code>(12 + 8)/2 = 10</code>. KL per image, summed over J: image 1 <code>0.125 + 0.818 = 0.943</code> (slide value), image 2 <code>0</code> (it equals the prior). <code>kl</code> = mean over the batch = <code>0.943/2 = 0.4716</code>. <code>β = 1</code>: <code>10 + 0.4716 = 10.47</code> (the negative ELBO, averaged). <code>β = 2</code>: <code>10 + 0.943 = 10.94</code> <span class="cite">L04 pp.38, 41, 45</span>.

Q: [hard] Hypothetical: <code>μ = 0.5</code>, <code>σ = 2</code>, <code>ε = 0.3</code>, and a toy loss <code>ℓ = z²</code> (target 0). Compute <code>z</code>, <code>∂ℓ/∂μ</code> and <code>∂ℓ/∂σ</code> with the chain rule. Why can the gradient reach the encoder?
S: <code>z = 0.5 + 2·0.3 = 1.1</code>. <code>∂ℓ/∂z = 2z = 2.2</code>. <code>∂z/∂μ = 1</code>, so <code>∂ℓ/∂μ = 2.2·1 = 2.2</code>. <code>∂z/∂σ = ε = 0.3</code>, so <code>∂ℓ/∂σ = 2.2·0.3 = 0.66</code>. With ε as an extra input, z is a differentiable function of μ and σ, so backpropagation reaches the encoder; a plain sample z ~ N(μ, σ²) is just a number with no such path <span class="cite">L04 pp.35–36</span>.
```

<h2 id="code">10 · Read the code</h2>

<p>Short snippets only — a few lines each. Say what they do or what is wrong, then open the answer.</p>

```code
Q: [easy] The training loop starts with <code>mu, logvar = encoder(x)</code>. What do the two outputs represent and how many values does each have per image?<pre><code>mu, logvar = encoder(x)</code></pre>
S: <code>μ<sub>φ</sub>(x)</code> and <code>log σ<sub>φ</sub>²(x)</code>, the two heads of the encoder, each with <code>J</code> values (one per latent dimension), describing <code>q<sub>φ</sub>(z &#124; x)</code> <span class="cite">L04 pp.40–41</span>.

Q: [easy] What distribution does <code>eps</code> follow, and why is it drawn outside the encoder?<pre><code>eps = torch.randn&#95;like(mu)</code></pre>
S: <code>ε ~ N(0, I)</code>, with the same shape as <code>mu</code>. It is an extra input, like the data, and does not depend on the encoder: the randomness is moved out so gradients can flow through <code>μ</code> and <code>σ</code> <span class="cite">L04 pp.36, 41</span>.

Q: [easy] Which formula is this line, and why <code>0.5 &#42; logvar</code>?<pre><code>z = mu + torch.exp(0.5 &#42; logvar) &#42; eps</code></pre>
S: The reparameterisation <code>z = μ + σ ⊙ ε</code> with <code>σ = exp(½ log σ²)</code>, which is always positive. The encoder predicts <code>log σ²</code>, so <code>exp(0.5·logvar)</code> turns it back into <code>σ</code> <span class="cite">L04 pp.40–41</span>.

Q: [easy] Which ELBO term is <code>rec</code>, and what do <code>sum(dim=(1, 2, 3))</code> and <code>.mean()</code> do?<pre><code>rec = ((x - x&#95;hat) &#42;&#42; 2).sum(dim=(1, 2, 3)).mean()</code></pre>
S: Term 1, the reconstruction loss (the autoencoder loss): squared error between <code>x</code> and the decoder output <code>x&#95;hat</code>. <code>sum(dim=(1, 2, 3))</code> adds over the channels, height and width of each image; <code>.mean()</code> averages over the mini-batch <span class="cite">L04 pp.32, 41</span>.

Q: [easy] Which formula is this line? Over what do <code>sum(1)</code> and <code>mean()</code> run?<pre><code>kl = 0.5 &#42; (mu&#42;&#42;2 + logvar.exp() - logvar - 1).sum(1).mean()</code></pre>
S: The closed-form <code>D<sub>KL</sub>(N(μ, σ²) ‖ N(0, I)) = ½ Σ<sub>j</sub>(μ<sub>j</sub>² + σ<sub>j</sub>² − log σ<sub>j</sub>² − 1)</code>, with <code>logvar.exp() = σ²</code>. <code>sum(1)</code> adds over the J latent dimensions, <code>.mean()</code> averages over the batch <span class="cite">L04 pp.38, 41</span>.

Q: [hard] What does <code>beta</code> do in this line, and what happens for <code>beta = 0</code> and for a very large <code>beta</code>?<pre><code>loss = rec + beta &#42; kl</code></pre>
S: It weights the KL regulariser. <code>beta = 1</code> is the ELBO (negative). <code>beta → 0</code>: codes spread out like a plain autoencoder, sharp reconstructions but holes in the latent space. <code>beta ≫ 1</code>: posterior collapse, <code>q ≈ p(z)</code> for every image, blurry average faces <span class="cite">L04 pp.41, 45</span>.

Q: [hard] Hypothetical change: <code>eps = torch.zeros&#95;like(mu)</code>. What does <code>z</code> become, and what is lost for training the VAE?<pre><code>eps = torch.zeros&#95;like(mu)&#10;z = mu + torch.exp(0.5 &#42; logvar) &#42; eps</code></pre>
S: <code>z = mu</code>: the sample becomes deterministic, like an autoencoder's code. The decoder is then only trained on isolated points, not on distributions that overlap, which is exactly the gap problem of the autoencoder; σ no longer enters the reconstruction term, only the KL <span class="cite">L04 pp.9, 36</span>.

Q: [hard] How can <code>loss.backward()</code> reach the encoder although <code>z</code> was random?<pre><code>z = mu + torch.exp(0.5 &#42; logvar) &#42; eps&#10;x&#95;hat = decoder(z)&#10;loss = rec + beta &#42; kl&#10;opt.zero&#95;grad(); loss.backward(); opt.step()</code></pre>
S: <code>z</code> is a differentiable function of <code>mu</code> and <code>logvar</code> (<code>∂z/∂μ = 1</code>, <code>∂z/∂σ = ε</code>), and <code>ε</code> is just an input. So the gradient flows from <code>rec</code> through the decoder and <code>z</code> into the encoder; the <code>kl</code> term reaches the encoder directly through <code>mu</code> and <code>logvar</code> <span class="cite">L04 pp.36, 41</span>.

Q: [hard] Hypothetical: the encoder returns <code>mu = 0</code> and <code>logvar = 0</code> in all J dimensions. What is <code>kl</code>, and what does this say about q?<pre><code>kl = 0.5 &#42; (mu&#42;&#42;2 + logvar.exp() - logvar - 1).sum(1).mean()</code></pre>
S: Each dimension: <code>½(0 + 1 − 0 − 1) = 0</code>, so <code>kl = 0</code>. Then <code>q = N(0, I) = p(z)</code>: the prior itself, the minimum of the KL. If this holds for every image the code carries no information about x, i.e. posterior collapse <span class="cite">L04 pp.22, 45</span>.

Q: [hard] Hypothetical: <code>mu = 0.5</code>, <code>logvar = −1.386</code> (that is <code>log 0.5²</code>), <code>eps = 0.3</code> in one dimension. Compute <code>z</code> and the KL of that dimension.<pre><code>z = mu + torch.exp(0.5 &#42; logvar) &#42; eps&#10;kl = 0.5 &#42; (mu&#42;&#42;2 + logvar.exp() - logvar - 1)</code></pre>
S: <code>σ = exp(−0.693) = 0.5</code>, so <code>z = 0.5 + 0.5·0.3 = 0.65</code>. KL: <code>σ² = 0.25</code>, so <code>½(0.25 + 0.25 + 1.386 − 1) = 0.443</code> <span class="cite">L04 pp.38, 41</span>.
```

<h2 id="exam">11 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Explain.</strong> Why can a plain autoencoder not generate new faces, and how does a VAE fix this <span class="cite">L04 pp.7, 9, 43</span>?
[easy] <strong>Name.</strong> The four distributions of the VAE (prior, likelihood, posterior, evidence), say which network each corresponds to, and write Bayes' rule <span class="cite">L04 p.11</span>.
[easy] <strong>Explain.</strong> What problem does the reparameterisation trick solve? Write <code>z = μ + σ ⊙ ε</code> and compute an example <span class="cite">L04 pp.35–36</span>.
[easy] <strong>Describe.</strong> The two terms of the ELBO, what each does to the latent space, and which network each one trains <span class="cite">L04 p.32</span>.
[easy] <strong>Describe.</strong> How a trained VAE is used to reconstruct and to generate; which parts are needed for each <span class="cite">L04 p.42</span>.
[easy] <strong>Describe.</strong> The latent variable model and its two generation steps. Which probability rule describes generating an image, and which one scores an image? Use the smile tree as an example <span class="cite">L04 pp.12, 15</span>.
[easy] <strong>Explain.</strong> Likelihood and maximum likelihood, the smile example with 3 of 5 faces smiling, and the three reasons for taking the log <span class="cite">L04 pp.13–14</span>.
[easy] <strong>Compare.</strong> Autoencoder and VAE along the five properties of the comparison table: encoder output, latent space, objective, generation, interpolation <span class="cite">L04 p.44</span>.
[easy] <strong>Explain.</strong> Latent interpolation <code>z(α) = (1 − α) μ<sub>A</sub> + α μ<sub>B</sub></code>: why does it work in a VAE, what is it used for, and why is it also a risk for face recognition (morphing attack) <span class="cite">L04 pp.43, 49</span>?
[easy] <strong>Summarise.</strong> The four questions of the summary table (how is a face made, which code explains a face, how do we train, how do we generate): equation and network for each. Where does the VAE idea live on today <span class="cite">L04 pp.50–51</span>?
[hard] <strong>Derive.</strong> Start from <code>D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code> and derive the ELBO. Justify each step, then state the lower bound and the gap <span class="cite">L04 pp.24–31, 33</span>.
[hard] <strong>Calculate and interpret.</strong> State the closed-form KL between a diagonal Gaussian and <code>N(0, I)</code>, compute it for given <code>μ, σ</code>, and explain what each of its terms does <span class="cite">L04 p.38</span>.
[hard] <strong>Explain.</strong> Why is <code>p<sub>θ</sub>(x)</code> intractable? How do variational and amortised inference with an encoder get around it <span class="cite">L04 pp.16–18</span>?
[hard] <strong>Discuss.</strong> The balance <code>L = −E<sub>q</sub>&#91;log p<sub>θ</sub>(x &#124; z)&#93; + β · D<sub>KL</sub></code>: what happens for <code>β → 0</code>, <code>β = 1</code> and <code>β ≫ 1</code>? What is posterior collapse and how do KL annealing and free bits help <span class="cite">L04 p.45</span>?
[hard] <strong>Compare.</strong> Gradients for the decoder θ and for the encoder φ. Why is the encoder hard, what is the score-function estimator, and how does reparameterisation fix it? Link to the training loop <span class="cite">L04 pp.35–36, 41</span>.
[hard] <strong>Explain.</strong> The chain of six steps from the goal “maximise log p<sub>θ</sub>(x)” to training a VAE. Why is each step forced by the previous one <span class="cite">L04 p.21</span>?
[hard] <strong>Discuss.</strong> The bound gap <code>log p<sub>θ</sub>(x) − ℒ = D<sub>KL</sub>(q<sub>φ</sub>(z &#124; x) ‖ p<sub>θ</sub>(z &#124; x))</code>: what does maximising the ELBO do for the decoder θ and for the encoder φ, and what is the price of optimising a bound <span class="cite">L04 p.33</span>?
[hard] <strong>Describe.</strong> One forward pass of the Gaussian VAE: encoder heads, sampling, decoder, loss. Why is σ computed as <code>exp(½ log σ²)</code>, and why is the KL term exact while the reconstruction term needs a sample <span class="cite">L04 pp.37–38, 40</span>?
[hard] <strong>Analyse.</strong> The training loop line by line: where do the reparameterisation, the closed-form KL and the weight β appear, what do M and L mean, and what is “doubly stochastic” <span class="cite">L04 p.41</span>?
[hard] <strong>Calculate and discuss.</strong> Compute <code>D<sub>KL</sub>(q ‖ p)</code> and <code>D<sub>KL</sub>(p ‖ q)</code> for two discrete distributions of your choice. Why is the KL not a distance, and which direction appears in the VAE loss and in the bound gap <span class="cite">L04 pp.22–23, 31, 33</span>?
```

## Read next

<p>Recommended reading <span class="cite">L04 p.54</span>: Kingma &amp; Welling, <em>Auto-Encoding Variational Bayes</em> (ICLR 2014). Tutorials: Doersch (arXiv:1606.05908), Kingma &amp; Welling, <em>An Introduction to Variational Autoencoders</em> (2019). Blogs: Weng, <em>From Autoencoder to Beta-VAE</em>; Bernstein, <em>Variational Autoencoders</em>. Optional: Higgins et al., <em>β-VAE</em> (ICLR 2017). Next lecture: generative adversarial networks; revise the ELBO, the KL term and the reparameterisation trick, and try Exercise 4 <span class="cite">L04 p.55</span>. Then review with the <a href="../reference/l04-vaes.html">L04 cheat sheet</a>.</p>
