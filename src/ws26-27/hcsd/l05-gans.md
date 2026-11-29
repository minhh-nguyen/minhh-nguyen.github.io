---
kind: cheat
course: HCSD
lecture: 05
topic: Generative adversarial networks
title: Generative adversarial networks
page_title: L05 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0005-l05-gans-keywords.html
---

<h2>Numbers to memorise</h2>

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

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>GAN</td><td>G maps noise to images, D outputs P(real); D is the learned loss.</td><td>3, 7</td></tr>
<tr><td>two players, two paths</td><td>D sees real + fake; G learns only through D’s gradient.</td><td>8–9</td></tr>
<tr><td>adversarial training and equilibrium</td><td>Opposite objectives; equilibrium: p<sub>g</sub> = p<sub>data</sub>, D = ½.</td><td>10</td></tr>
<tr><td>minimax objective</td><td>D maximises, G minimises; two log terms.</td><td>11</td></tr>
<tr><td>optimal discriminator</td><td>D* = p<sub>data</sub> / (p<sub>data</sub> + p<sub>g</sub>); ½ where equal.</td><td>12</td></tr>
<tr><td>JSD result</td><td>With a perfect D, G minimises JSD; optimum p<sub>g</sub> = p<sub>data</sub>, V = −log 4.</td><td>12</td></tr>
<tr><td>alternating updates</td><td>Train D, then G with D frozen; two optimisers; watch samples and FID.</td><td>13</td></tr>
<tr><td>implicit vs explicit generative model</td><td>Implicit: sample, no density. VAE stable but blurry; GAN sharp but unstable.</td><td>59</td></tr>
<tr><td>1-D example</td><td>D points the way, G follows; D ends near ½; not guaranteed in practice.</td><td>14–15</td></tr>
<tr><td>saturation and the non-saturating loss</td><td>Use −log D(G(z)): same goal, useful gradients while fakes are poor.</td><td>16, 18</td></tr>
<tr><td>mode collapse</td><td>p<sub>g</sub> covers only a few modes: good-looking but repetitive.</td><td>17</td></tr>
<tr><td>instability</td><td>Oscillation, cycling, D too strong; a game, not a descent.</td><td>17, 30</td></tr>
<tr><td>disjoint supports</td><td>No overlap → JSD = log 2, no distance signal, perfect D.</td><td>30</td></tr>
<tr><td>practitioner’s toolbox</td><td>Better G gradients; regularise D; healthy dynamics (growing, minibatch std, ADA).</td><td>31</td></tr>
<tr><td>R1 penalty</td><td>(γ/2)·E‖∇<sub>x</sub>D(x)‖² on real images; γ = 10 in StyleGAN.</td><td>31, 61</td></tr>
<tr><td>Lipschitz discriminator</td><td>‖D‖<sub>Lip</sub> ≤ 1 via gradient penalty or spectral norm.</td><td>60–62</td></tr>
<tr><td>from 2014 to StyleGAN2</td><td>48×48 → 1024×1024; same game, better architecture and tricks.</td><td>20</td></tr>
<tr><td>DCGAN</td><td>Strided conv (D), transposed conv (G), BatchNorm, ReLU/LeakyReLU.</td><td>21</td></tr>
<tr><td>progressive growing</td><td>4×4 first, add layers to G and D; coarse then fine.</td><td>22</td></tr>
<tr><td>StyleGAN</td><td>Mapping network, a style per layer via AdaIN, noise, learned constant input.</td><td>23</td></tr>
<tr><td>AdaIN</td><td>Normalise each map, then write a learned scale and bias from w.</td><td>23–24</td></tr>
<tr><td>style mixing</td><td>Early layers: pose and shape; middle: features and hair; late: colour.</td><td>25</td></tr>
<tr><td>latent spaces Z, W and W+</td><td>Z fixed Gaussian, W learned, W+ one w per layer (18 × 512).</td><td>27</td></tr>
<tr><td>StyleGAN2</td><td>Weight demodulation replaces AdaIN; no growing; path-length regulariser.</td><td>28</td></tr>
<tr><td>FFHQ and high-fidelity faces</td><td>FFHQ 70,000 faces; FID ≈ 2.8; identities uncontrolled, bias inherited.</td><td>33</td></tr>
<tr><td>controllable faces</td><td>Separate latents per attribute; 3D model or encoders give explicit control.</td><td>34–35</td></tr>
<tr><td>what face recognition needs</td><td>Separable identities, varied images per identity, no leakage, labels.</td><td>36</td></tr>
<tr><td>SynFace and USynthFace</td><td>SynFace: identity latent as label + mixup. USynthFace: contrastive, no labels.</td><td>37</td></tr>
<tr><td>SFace</td><td>One class = one synthetic identity; 634K images; LFW 99.13 % combined.</td><td>38</td></tr>
<tr><td>IDnet</td><td>G, D and an identity player ID-3 with a margin loss.</td><td>39</td></tr>
<tr><td>synthetic FR methods at a glance</td><td>From faces to identities: controllable, labelled, privacy-friendlier data.</td><td>40</td></tr>
<tr><td>opportunities and risks</td><td>Realistic but not automatically private or fair: leakage, bias, misuse.</td><td>41</td></tr>
<tr><td>latent direction</td><td>Attribute = direction n; edit z′ = z + αn.</td><td>43</td></tr>
<tr><td>GAN inversion</td><td>Find w* with G(w*) ≈ x: optimisation (slow, exact) or encoder (fast).</td><td>44–45</td></tr>
<tr><td>editing a real image in three steps</td><td>Invert to w*, move w* + αn, generate G(w′).</td><td>44, 47</td></tr>
<tr><td>InterFaceGAN</td><td>Classifier-labelled codes, linear SVM, n = hyperplane normal.</td><td>46</td></tr>
<tr><td>conditional editing</td><td>n<sub>1</sub> − (n<sub>1</sub>ᵀn<sub>2</sub>) n<sub>2</sub> edits attribute 1 only.</td><td>46</td></tr>
<tr><td>invert–move–check pipeline</td><td>Invert, move, then verify identity with FR embeddings and an attribute classifier.</td><td>27, 47</td></tr>
<tr><td>ExFaceGAN</td><td>SVM identity boundary in latent space: same person on the positive side.</td><td>48</td></tr>
<tr><td>the whole GAN recipe</td><td>Make: G(z). Judge: D(x). Train: minimax. Stabilise: Lipschitz D. Edit: invert + αn.</td><td>60</td></tr>
</table></div>
