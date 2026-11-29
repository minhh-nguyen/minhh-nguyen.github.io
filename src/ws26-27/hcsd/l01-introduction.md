---
kind: cheat
course: HCSD
lecture: 01
topic: Why synthetic human data
title: Why synthetic human data
page_title: L01 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0001-l01-synthetic-human-data-keywords.html
---

<h2>Numbers to memorise</h2>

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

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>synthetic human data</td><td>Produced by rendering, simulation or a generative model, not captured from real people.</td><td>8</td></tr>
<tr><td>spectrum</td><td>Real · Augmented · Edited · Conditioned · Fully synthetic.</td><td>11</td></tr>
<tr><td>semi-synthetic / hybrid</td><td>Augmented, edited, conditioned: still tied to real people.</td><td>11</td></tr>
<tr><td>route 1: graphics and simulation</td><td>Rendered 3D humans: perfect labels, but a domain gap.</td><td>12</td></tr>
<tr><td>route 2: learned generative models</td><td>VAE/GAN/diffusion: realistic, but weaker control, may leak.</td><td>12</td></tr>
<tr><td>route 3: hybrid 3D + neural</td><td>3D control + learned realism; complex pipelines.</td><td>12</td></tr>
<tr><td>unconditional vs conditional generation</td><td>Unconditional: x ~ p(x). Conditional: x ~ p(x | c).</td><td>14</td></tr>
<tr><td>learning a generative model</td><td>Choose θ in M to minimise a distance between p_data and p_θ.</td><td>15</td></tr>
<tr><td>density estimation vs sampling</td><td>VAE: bound, fast. GAN: no density, fast. Diffusion: slow sampling.</td><td>16</td></tr>
<tr><td>VAE · GAN · diffusion</td><td>VAE: latent + bound. GAN: adversarial. Diffusion: denoising.</td><td>14</td></tr>
<tr><td>milestone papers</td><td>VAE/GAN 2014 → ProGAN/StyleGAN → DDPM 2020 → latent diffusion 2022.</td><td>9–10</td></tr>
<tr><td>life cycle of a real dataset</td><td>Collect · Consent · Annotate · Curate · Train · Deploy: each has a cost or risk.</td><td>18</td></tr>
<tr><td>what makes human data different</td><td>Identifies · sensitive · subjects' rights · long-tail variety.</td><td>19</td></tr>
<tr><td>GDPR Art. 9 · EU AI Act</td><td>GDPR Art. 9: biometrics need explicit consent. AI Act: no untargeted face scraping.</td><td>20</td></tr>
<tr><td>withdrawn datasets</td><td>Three famous datasets withdrawn 2019–2020 for missing consent.</td><td>20</td></tr>
<tr><td>imbalance</td><td>34.7 % vs 0.8 %; web data is skewed; balance by construction if unbiased.</td><td>21</td></tr>
<tr><td>annotation cost</td><td>Real labels cost a lot; synthetic labels are known by construction.</td><td>22</td></tr>
<tr><td>scarcity</td><td>Rare conditions, under-sampled groups, new sensors, adversarial cases.</td><td>23</td></tr>
<tr><td>applications</td><td>Faces, bodies, gait, driving/AR-VR, health, deepfake detection.</td><td>25</td></tr>
<tr><td>case study 1: synthetic face recognition</td><td>GAN → rendered → diffusion; gap narrowed, not closed.</td><td>26</td></tr>
<tr><td>case study 2: dense labels</td><td>Faces (100k) and bodies (BEDLAM): synthetic alone matches real.</td><td>28</td></tr>
<tr><td>opportunities</td><td>Dense labels, balanced data, rare scenarios.</td><td>30</td></tr>
<tr><td>domain gap</td><td>Appearance gap + content gap between synthetic and real.</td><td>32</td></tr>
<tr><td>memorisation</td><td>Generator outputs near-copies of training faces.</td><td>33</td></tr>
<tr><td>membership inference</td><td>Attacker infers if a person was in the training set.</td><td>33</td></tr>
<tr><td>reference identities</td><td>Identity-conditioned generation starts from real faces.</td><td>33</td></tr>
<tr><td>bias in, bias out</td><td>Generators inherit and amplify skew; samples are too clean.</td><td>34</td></tr>
<tr><td>model collapse</td><td>Recursive training on own samples loses the tails.</td><td>34</td></tr>
<tr><td>five quality dimensions</td><td>Realism, diversity, consistency, utility, privacy.</td><td>35</td></tr>
<tr><td>misuse and dual use</td><td>Same tech helps and harms; document, disclose, consider misuse.</td><td>36</td></tr>
<tr><td>regulatory grey areas</td><td>Personal data? Consent for the generator? Likeness? Disclosure?</td><td>37</td></tr>
</table></div>
