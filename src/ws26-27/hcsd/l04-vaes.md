---
kind: cheat
course: HCSD
lecture: 04
topic: Probabilistic models and VAEs
title: Probabilistic models and VAEs
page_title: L04 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0004-l04-vaes-keywords.html
---

<h2>Numbers to memorise</h2>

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

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>notation: φ, θ, z, x′</td><td>φ encoder, θ decoder; q = guess, p = model; z ∈ ℝ<sup>J</sup>, J ≪ D.</td><td>6</td></tr>
<tr><td>autoencoder</td><td>Compress to z (J ≪ D), reconstruct x′; trained by reconstruction error.</td><td>7</td></tr>
<tr><td>denoising autoencoder</td><td>Corrupt x, reconstruct clean x: robust features, still no prior.</td><td>8</td></tr>
<tr><td>why an autoencoder cannot generate</td><td>AE codes are isolated points, no prior; VAE pulls q(z|x) to N(0, I).</td><td>9</td></tr>
<tr><td>prior, likelihood, posterior, evidence</td><td>Prior p(z); likelihood = decoder; posterior = encoder; evidence p(x).</td><td>11</td></tr>
<tr><td>latent variable model and generation</td><td>Sample z ~ N(0, I), then decode; p(x, z) = p(x | z) p(z).</td><td>12</td></tr>
<tr><td>likelihood and maximum likelihood</td><td>Pick θ that makes the observed data most probable.</td><td>13</td></tr>
<tr><td>log-likelihood and NLL</td><td>Max likelihood = max log-likelihood = min NLL.</td><td>14</td></tr>
<tr><td>product rule and sum rule</td><td>Generate = one path, multiply; score = all paths, add.</td><td>15</td></tr>
<tr><td>marginal likelihood is intractable</td><td>∫ over all codes; no closed form; only a tiny region of z explains a face.</td><td>16</td></tr>
<tr><td>the posterior and Bayes' rule</td><td>Posterior = likelihood × prior / evidence; needs p(x), so intractable.</td><td>17</td></tr>
<tr><td>variational inference and amortised inference</td><td>Encoder = learned guess q(z|x) ≈ p(z|x); one network for all faces.</td><td>18</td></tr>
<tr><td>the VAE as a graphical model</td><td>Generative model (decoder) + inference model (encoder), one objective.</td><td>19</td></tr>
<tr><td>how the pieces connect</td><td>likelihood → integral → posterior → encoder guess → KL → ELBO → VAE.</td><td>21</td></tr>
<tr><td>KL divergence</td><td>E<sub>q</sub>[log q − log p] ≥ 0, = 0 iff q = p, not symmetric.</td><td>22–23</td></tr>
<tr><td>deriving the ELBO</td><td>KL(q‖p(z|x)) = log p(x) + KL(q‖p(z)) − E<sub>q</sub>[log p(x|z)].</td><td>24–30</td></tr>
<tr><td>ELBO and the VAE loss</td><td>ELBO = E<sub>q</sub>[log p(x|z)] − KL(q‖p(z)) ≤ log p(x); loss = −ELBO.</td><td>31</td></tr>
<tr><td>ELBO term by term</td><td>Term 1 reconstruction (AE loss), term 2 KL to the prior.</td><td>32</td></tr>
<tr><td>maximising the ELBO: the bound gap</td><td>log p(x) − ELBO = KL(q‖p(z|x)) ≥ 0; ELBO up closes the gap.</td><td>33</td></tr>
<tr><td>gradient of the ELBO: decoder easy, encoder hard</td><td>θ: sample and backprop. φ: the sampling distribution depends on φ.</td><td>35</td></tr>
<tr><td>reparameterisation trick</td><td>Randomness into ε; z = μ + σ ⊙ ε is differentiable in μ, σ.</td><td>36</td></tr>
<tr><td>the Gaussian VAE</td><td>Encode to (μ, σ), sample z = μ + σ ⊙ ε, decode; loss = rec + KL.</td><td>37</td></tr>
<tr><td>closed-form KL for Gaussians</td><td>½ Σ (μ² + σ² − log σ² − 1): 0 at μ = 0, σ = 1.</td><td>22, 38</td></tr>
<tr><td>VAE architecture</td><td>CNN → (μ, log σ²) → z → decoder → pixel distribution; loss = rec + KL.</td><td>40</td></tr>
<tr><td>training loop (AEVB)</td><td>Encode, sample ε, reparameterise, decode, rec + β·KL, backprop.</td><td>41</td></tr>
<tr><td>generation after training</td><td>z ~ N(0, I) → decoder; encoder not needed; τ &lt; 1 = quality over diversity.</td><td>42</td></tr>
<tr><td>what the KL does to the latent space</td><td>KL makes codes fill the prior region; in-between codes decode well.</td><td>43</td></tr>
<tr><td>autoencoder vs VAE</td><td>AE: point, unstructured, rec only; VAE: (μ, σ), N(0, I), rec + KL.</td><td>44</td></tr>
<tr><td>balance of losses: β and posterior collapse</td><td>β → 0: holes; β = 1: ELBO; β ≫ 1: posterior collapse.</td><td>45</td></tr>
<tr><td>latent interpolation and morphing attacks</td><td>Line between μ<sub>A</sub> and μ<sub>B</sub>; smooth morph; morphing attack risk.</td><td>49</td></tr>
<tr><td>VAEs today</td><td>Latent diffusion uses a VAE-style autoencoder; VQ-VAE = discrete codes.</td><td>50–51</td></tr>
</table></div>
