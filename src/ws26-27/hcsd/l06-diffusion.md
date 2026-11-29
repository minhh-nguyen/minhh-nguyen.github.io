---
kind: cheat
course: HCSD
lecture: 06
topic: Diffusion models I: idea and applications
title: Diffusion models I: idea and applications
page_title: L06 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0006-l06-diffusion-keywords.html
---

<h2>Numbers to memorise</h2>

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

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>diffusion model</td><td>Destroy with noise, learn to repair, generate from noise, steer with a condition.</td><td>7–8</td></tr>
<tr><td>VAE vs GAN vs diffusion</td><td>Diffusion: stable regression loss, sharp, diverse, but many steps.</td><td>3, 8</td></tr>
<tr><td>forward process q (noising)</td><td>Fixed chain that adds Gaussian noise in T steps: x<sub>T</sub> ≈ N(0, I).</td><td>10, 12</td></tr>
<tr><td>Markov chain</td><td>Each step looks only at the previous image.</td><td>5, 11</td></tr>
<tr><td>variance (noise) schedule</td><td>Fixed list β₁…β<sub>T</sub>; DDPM: linear 10⁻⁴ → 0.02, T = 1000.</td><td>10, 12</td></tr>
<tr><td>why scale, then add noise</td><td>Scaling keeps variance 1 and erases the image; fresh noise gives a closed form.</td><td>13</td></tr>
<tr><td>ᾱ<sub>t</sub> (alpha-bar)</td><td>Product of α<sub>s</sub>: 1 at t = 0, ≈ 0 at t = T.</td><td>9, 14–15</td></tr>
<tr><td>closed form (jump to any step)</td><td>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε: any noise level in one step.</td><td>15–16</td></tr>
<tr><td>reverse process p<sub>θ</sub> (denoising)</td><td>Learned Gaussian step x<sub>t</sub> → x<sub>t−1</sub>; the network predicts the noise.</td><td>17</td></tr>
<tr><td>noising vs denoising</td><td>q: fixed, for training. p<sub>θ</sub>: learned, for generation.</td><td>18</td></tr>
<tr><td>denoiser: a U-Net that predicts noise</td><td>In: x<sub>t</sub> and t. Out: ε̂, same size. One network for all t.</td><td>19</td></tr>
<tr><td>simple loss L<sub>simple</sub></td><td>MSE between the true noise ε and ε<sub>θ</sub>(x<sub>t</sub>, t).</td><td>20</td></tr>
<tr><td>one training step</td><td>Image, random t and ε, build x<sub>t</sub>, regress ε.</td><td>20–21</td></tr>
<tr><td>sampling (ancestral sampling)</td><td>Repeat T times: predict noise, remove a bit, add fresh noise.</td><td>22</td></tr>
<tr><td>denoising step by step, coarse to fine</td><td>Predict ε̂, guess x̂₀, step part of the way, add noise.</td><td>23–25</td></tr>
<tr><td>conditional denoiser</td><td>One extra input c; it enters by addition, cross-attention or feature maps.</td><td>28</td></tr>
<tr><td>classifier-free guidance (CFG)</td><td>ε̃ = ε(∅) + w (ε(c) − ε(∅)); w = 1: no guidance.</td><td>29</td></tr>
<tr><td>condition dropout</td><td>Randomly replace c by ∅ in training; two passes per step when sampling.</td><td>29, 40</td></tr>
<tr><td>guidance trades diversity for fidelity</td><td>More w: closer to c, higher precision, lower recall.</td><td>30–31</td></tr>
<tr><td>self-attention vs cross-attention</td><td>Q from image, K and V from text: image asks, words answer.</td><td>32</td></tr>
<tr><td>cross-attention in the U-Net</td><td>softmax(QKᵀ/√d<sub>k</sub>) V; QKᵀ is N × M.</td><td>33</td></tr>
<tr><td>cross-attention step by step</td><td>Score q·k/√d<sub>k</sub>, softmax over words, weighted sum of values.</td><td>34</td></tr>
<tr><td>latent diffusion model</td><td>Diffuse in an autoencoder latent (≈ 48× fewer values), decode once.</td><td>38–39</td></tr>
<tr><td>sampling cost: steps × cost per step</td><td>Latent: cheaper step. DDIM: 20–50 steps. Distillation: 1–4. CFG: 2× passes.</td><td>40</td></tr>
<tr><td>perceptual vs semantic compression</td><td>Autoencoder drops invisible detail; diffusion learns the content.</td><td>37, 40</td></tr>
<tr><td>identity embedding as condition</td><td>Condition on an FR embedding (who); verify with another FR model.</td><td>42</td></tr>
<tr><td>IDiff-Face and contextual partial dropout (CPD)</td><td>Identity-conditioned LDM; dropout on the context trades consistency for variation.</td><td>43–44</td></tr>
</table></div>
