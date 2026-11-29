---
kind: page
section: Reference
course: HCSD
lecture: 01–06
topic: Numbers and formulas
title: Numbers and formulas to know
subtitle: Every number and formula of the six cheat sheets on one page, each with its slide.
out: reference/numbers.html
---


## 1. Lecture 01 · Why synthetic human data

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>Spectrum of real → synthetic</td><td>Real · Augmented · Edited · Conditioned · Fully synthetic</td><td>11</td></tr>
<tr><td>Routes to synthetic humans</td><td>1 graphics/simulation · 2 learned generative models · 3 hybrid 3D + neural</td><td>12</td></tr>
<tr><td>Generative objective</td><td>min<sub>θ∈M</sub> d(p<sub>data</sub>, p<sub>θ</sub>)</td><td>15</td></tr>
<tr><td>Density / sampling: VAE</td><td>lower bound / fast</td><td>16</td></tr>
<tr><td>Density / sampling: GAN</td><td>none (implicit) / fast</td><td>16</td></tr>
<tr><td>Density / sampling: diffusion</td><td>bound, or exact via ODE / slow, iterative</td><td>16</td></tr>
<tr><td>Datasets withdrawn</td><td>MS-Celeb-1M 2019 · DukeMTMC 2019 · MegaFace 2020</td><td>20</td></tr>
<tr><td>Gender-classifier error (Pilot Parliaments Benchmark)</td><td>34.7 % darker-skinned women vs 0.8 % lighter-skinned men</td><td>21</td></tr>
<tr><td>Label cost on real data</td><td>identity · attribute · 3D pose and shape — all “by design, free” when synthetic</td><td>22</td></tr>
<tr><td>Fake It Till You Make It</td><td>100,000 rendered faces with perfect landmark and segmentation labels</td><td>28</td></tr>
<tr><td>Model collapse figure</td><td>VAE retrained on its own samples for 5, 10, 20 generations</td><td>34</td></tr>
<tr><td>Five quality dimensions</td><td>Realism · Diversity · Consistency · Utility · Privacy</td><td>35</td></tr>
<tr><td>Precision / recall</td><td>precision = realism, recall = coverage</td><td>35</td></tr>
<tr><td>EU AI Act</td><td>2024: bans untargeted scraping for face databases; AI-generated content must be labelled</td><td>20, 37</td></tr>
<tr><td>Course format</td><td>12 weekly 90-minute lectures; lectures 1–3 foundations, 4–6 generative models, 7–12 applications and evaluation</td><td>2, 6</td></tr>
</table></div>

## 2. Lecture 02 · Neural network preliminaries

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>Learning problem</td><td>min<sub>W,b</sub> L(y, x, W, b) subject to y = F(x, W, b)</td><td>6</td></tr>
<tr><td>Neuron</td><td>y = σ(wᵀx + b)</td><td>7</td></tr>
<tr><td>OR with one neuron</td><td>w₁ = w₂ = 1, b = −0.5 (AND: b = −1.5)</td><td>8</td></tr>
<tr><td>Parameters of a dense net</td><td>n₀n₁ + … + n<sub>L−1</sub>n<sub>L</sub> weights + n₁ + … + n<sub>L</sub> biases</td><td>13</td></tr>
<tr><td>Examples: 3–5–5–5–1 / 784–256–10 / 784–784</td><td>86 / 203,530 / 615,440 parameters</td><td>13</td></tr>
<tr><td>Softmax</td><td>ŷ<sub>k</sub> = exp(z<sub>k</sub>) / Σ<sub>j</sub> exp(z<sub>j</sub>)</td><td>16–17</td></tr>
<tr><td>Cross-entropy</td><td>L = −Σ<sub>k</sub> y<sub>k</sub> log ŷ<sub>k</sub> = −log ŷ<sub>c</sub>; gradient w.r.t. logits ŷ − y</td><td>17–18</td></tr>
<tr><td>Softmax example z = (2.0, 1.0, 0.1)</td><td>p = (0.659, 0.242, 0.099); CE = 0.417 if class 1, 2.317 if class 3</td><td>18</td></tr>
<tr><td>Sigmoid derivative</td><td>σ′(z) = σ(z)(1 − σ(z)) ≤ 0.25; 10 layers → ≈ 10⁻⁶</td><td>22, 25</td></tr>
<tr><td>Backprop by hand (x=2, w=0.5, b=−1, y=1)</td><td>a = 0.5, L = 0.125, ∂L/∂w = −0.25, ∂L/∂b = −0.125; η = 0.1 → w = 0.525, b = −0.9875</td><td>23</td></tr>
<tr><td>Gradient descent</td><td>w ← w − η ∂L/∂w; L = (θ−3)², η = 0.1: distance shrinks ×0.8 per step</td><td>26–27</td></tr>
<tr><td>Epoch</td><td>N/B iterations; N ≈ 500,000, B = 512 → ≈ 977 updates</td><td>28</td></tr>
<tr><td>Momentum</td><td>v ← βv + ∇L; θ ← θ − ηv; β = 0.9 ≈ 10 steps of memory</td><td>30</td></tr>
<tr><td>RMSProp</td><td>s ← ρs + (1−ρ)g²; θ ← θ − ηg/(√s + ε)</td><td>32</td></tr>
<tr><td>Adam</td><td>m, v running averages + bias correction; defaults β₁ = 0.9, β₂ = 0.999, ε = 10⁻⁸</td><td>32</td></tr>
<tr><td>After 3 steps on (θ−3)², η = 0.1</td><td>SGD 1.46 · momentum 2.81 · RMSProp 0.71 · Adam 0.30</td><td>34–35</td></tr>
<tr><td>Linear scaling rule</td><td>batch size × k → learning rate × k, plus warmup</td><td>39</td></tr>
<tr><td>Conv output size</td><td>(W − K + 2P) / S + 1</td><td>44</td></tr>
<tr><td>Conv weights</td><td>64 filters of 3×3×3 = 1,728 weights</td><td>44</td></tr>
<tr><td>Residual block</td><td>y = F(x) + x; ∂y/∂x = ∂F/∂x + 1</td><td>49, 55</td></tr>
<tr><td>ImageNet top-5 error</td><td>AlexNet 15.3 % (2012) · VGG 7.3 % · GoogLeNet 6.7 % (2014) · ResNet 3.6 % (2015)</td><td>48</td></tr>
<tr><td>ResNet parameters</td><td>18: 11.7 M · 34: 21.8 M · 50: 25.6 M · 101: 44.5 M · 152: 60.2 M</td><td>51</td></tr>
<tr><td>Transposed conv output</td><td>(n − 1)s − 2p + m</td><td>53</td></tr>
<tr><td>Bias–variance</td><td>E[(y − f̂)²] = Bias² + Variance + σ²</td><td>57</td></tr>
<tr><td>Polynomial fit, train / test RMSE</td><td>r=0: 0.81/0.74 · r=1: 0.73/0.54 · r=3: 0.35/0.34 · r=9: 0.00/0.57</td><td>58</td></tr>
<tr><td>Data split example</td><td>train 70 % · validation 15 % · test 15 %, identity-disjoint</td><td>59</td></tr>
<tr><td>Initialisation</td><td>Xavier Var(w) = 2/(n<sub>in</sub> + n<sub>out</sub>) for tanh · He Var(w) = 2/n<sub>in</sub> for ReLU</td><td>64</td></tr>
<tr><td>Batch norm</td><td>x̂ = (x − μ<sub>B</sub>)/√(σ²<sub>B</sub> + ε); y = γx̂ + β</td><td>65</td></tr>
<tr><td>Starting recipe</td><td>AdamW at learning rate ≈ 3·10⁻⁴; overfit one batch first</td><td>68</td></tr>
</table></div>

## 3. Lecture 03 · Visual representation learning

<div class="table-scroll"><table>
<tr><th>What</th><th>Value</th><th>p.</th></tr>
<tr><td>Dense layer on an image</td><td>224 × 224 × 3 = 150,528 inputs × 1,000 neurons ≈ 150 M weights</td><td>L03a 6</td></tr>
<tr><td>Conv weights</td><td>64 filters of 3 × 3 × 3 = 1,728 weights</td><td>L03a 6–7</td></tr>
<tr><td>Conv output size</td><td>(W − K + 2P) / S + 1</td><td>L03a 7</td></tr>
<tr><td>Strided example</td><td>7 × 7 input, 3 × 3 kernel, s = 2 → 3 × 3 output; RGB 6 × 6 × 3 with 3 × 3 × 3 kernel → one 4 × 4 map</td><td>L03a 8</td></tr>
<tr><td>Edge filter example</td><td>kernel rows (−1, 0, 1) on the 5 × 5 input → output rows (30, 30, 0)</td><td>L03a 9</td></tr>
<tr><td>Max pooling 2 × 2</td><td>4 × 4 input → 2 × 2 output (6 5 / 3 8); halves resolution, no parameters</td><td>L03a 10</td></tr>
<tr><td>AlexNet → ResNet</td><td>top-5 error 15.3 % (2012) → 3.6 % (2015); 8 → 16–19 → 152 layers; 11 × 11 → stacks of 3 × 3</td><td>L03a 11</td></tr>
<tr><td>Residual block</td><td>y = F(x) + x; gradient factor I + ∂a/∂y stays near 1</td><td>L03a 12–13</td></tr>
<tr><td>ResNet parameters</td><td>18: 11.7 M · 34: 21.8 M · 50: 25.6 M · 101: 44.5 M · 152: 60.2 M</td><td>L03a 14</td></tr>
<tr><td>Bottleneck</td><td>1 × 1 reduce → 3 × 3 → 1 × 1 expand</td><td>L03a 14</td></tr>
<tr><td>Tokens N and numbers per patch</td><td>N = HW / P²; per patch P · P · C</td><td>L03a 18</td></tr>
<tr><td>Token examples</td><td>224², P = 16: 196 tokens, 768 numbers · 112², P = 16: 49, 768 · 112², P = 8: 196, 192</td><td>L03a 18</td></tr>
<tr><td>ViT input to block 1</td><td>z₀ = [x<sub>cls</sub>; x₁E; …; x<sub>N</sub>E] + E<sub>pos</sub>; 196 + 1 = 197 tokens × 768</td><td>L03a 19</td></tr>
<tr><td>Patch embedding in code</td><td>Conv2d(3, 768, kernel_size=16, stride=16)</td><td>L03a 19</td></tr>
<tr><td>ViT-Base/16</td><td>12 blocks × 12 heads, D = 768, ≈ 86 M parameters, 197 × 197 ≈ 39 k attention weights per head and layer</td><td>L03a 20</td></tr>
<tr><td>Encoder block</td><td>z′ = z + MSA(LN(z)); z<sub>out</sub> = z′ + MLP(LN(z′))</td><td>L03a 20</td></tr>
<tr><td>Self-attention</td><td>Attention(Q, K, V) = softmax(QKᵀ / √d<sub>k</sub>) V</td><td>L03a 21</td></tr>
<tr><td>Shapes (n tokens)</td><td>Q, K: n × d<sub>k</sub>; QKᵀ: n × n; A: n × n, rows sum to 1; Z = AV: n × d<sub>v</sub>; Y = ZW<sub>O</sub>: n × d<sub>model</sub></td><td>L03a 23</td></tr>
<tr><td>Attention example, row “cat”</td><td>scores (0, 3, 2) → ÷ √2 → (0, 2.12, 1.41) → weights (0.07, 0.62, 0.31) → z = (0.38, 0.62)</td><td>L03a 29–32</td></tr>
<tr><td>Same row without scaling</td><td>softmax (0.04, 0.71, 0.26)</td><td>L03a 30</td></tr>
<tr><td>Real ViT-Base / BERT sizes</td><td>768 instead of 6, d<sub>k</sub> = 64 instead of 2, 12 heads</td><td>L03a 33</td></tr>
<tr><td>Transposed convolution</td><td>out = (n − 1)s − 2p + m; e.g. (2 − 1)·2 + 2 = 4</td><td>L03a 36</td></tr>
<tr><td>Embedding</td><td>f(x) ∈ ℝ<sup>d</sup>, d = 512, ‖f(x)‖ = 1; same person ⇔ cos θ &gt; τ</td><td>L03b 3</td></tr>
<tr><td>Cosine example</td><td>a = (0.6, 0.8), b = (0.8, 0.6): cos θ = 0.96 &gt; τ → same person</td><td>L03b 3</td></tr>
<tr><td>Face pipeline</td><td>5 landmarks → 112 × 112 crop · head BN → dropout → FC (512) → BN · ≈ 10⁵ identities</td><td>L03b 4</td></tr>
<tr><td>Contrastive loss</td><td>L = y·d² + (1 − y)·max(0, m − d)²</td><td>L03b 6</td></tr>
<tr><td>Triplet loss</td><td>L = max(0, ‖f(a) − f(p)‖² − ‖f(a) − f(n)‖² + α); α e.g. 0.2; example 0.5 − 0.6 + 0.2 → 0.1</td><td>L03b 6</td></tr>
<tr><td>Logit of the true class</td><td>Softmax W·x + b · SphereFace ‖x‖·cos(mθ) · CosFace s·(cos θ − m), m ≈ 0.35 · ArcFace s·cos(θ + m), m = 0.5</td><td>L03b 7</td></tr>
<tr><td>ArcFace scale</td><td>s = 64: features on a hypersphere of radius s</td><td>L03b 7, 11</td></tr>
<tr><td>General margin form</td><td>z<sub>y</sub> = s(cos(m₁θ<sub>y</sub> + m₂) − m₃), z<sub>j</sub> = s·cos θ<sub>j</sub> for j ≠ y</td><td>L03b 12</td></tr>
<tr><td>InfoNCE</td><td>ℓ<sub>i,j</sub> = −log exp(sim(z<sub>i</sub>, z<sub>j</sub>)/τ) / Σ<sub>k≠i</sub> exp(sim(z<sub>i</sub>, z<sub>k</sub>)/τ)</td><td>L03b 15</td></tr>
<tr><td>SimCLR negatives</td><td>pull two views together, push the other 2N − 2 images apart</td><td>L03b 15</td></tr>
<tr><td>CLIP</td><td>400 M image–text pairs; batch N = 32,768 → N × N similarities; 76.2 % zero-shot ImageNet</td><td>L03b 18–19</td></tr>
</table></div>

## 4. Lecture 04 · Probabilistic models and VAEs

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

## 5. Lecture 05 · Generative adversarial networks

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

## 6. Lecture 06 · Diffusion models I: idea and applications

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
