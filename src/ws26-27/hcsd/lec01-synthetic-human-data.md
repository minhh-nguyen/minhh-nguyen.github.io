---
kind: page
section: Lectures
course: HCSD
lecture: 01
topic: Why synthetic human data
title: Lecture 01 — Why synthetic human data
subtitle: The deck in slide order: every keyword where the slides introduce it, with its page.
win: You can explain the 31 keywords, place any dataset on the real → fully synthetic spectrum, name the limits of real human data and the six challenges of synthetic data, and judge “is it private?” and “is it good?” with the five-dimension check.
out: lectures/01-synthetic-human-data.html
---

## 1. What synthetic human data is

### 1.1 Working definition (L01 p.8)

**synthetic human data**: “Data depicting or describing people that is produced by a computational process (rendering, simulation or a learned generative model) instead of being captured directly from real individuals.” It covers images and video, 3D shape and motion, behavioural signals, labels and metadata. <span class="cite">L01 p.8</span>

*Why it matters:* This is the definition to quote. It talks about how the data is produced, not about privacy. “None of these people exist” is an aim, not a guarantee <span class="cite">p.33</span>.

### 1.2 Milestone research papers in generative AI (L01 p.9)

**milestone papers** (2014 → 2023): 2014 VAE and GAN · 2015 diffusion idea · 2016 DCGAN · 2018 Progressive GAN (first megapixel faces) · 2019 StyleGAN (FFHQ) · 2020 DDPM · 2021 CLIP · 2022 latent diffusion · 2023 ControlNet. <span class="cite">L01 pp.9–10</span>

*Why it matters:* Know the order and the family: VAE, GAN, diffusion, multimodal. Faces became sharp with Progressive GAN and StyleGAN.

### 1.3 Real, semi-synthetic, synthetic (L01 p.11)

```figure
The spectrum from real to synthetic: moving right adds control and potentially privacy [[p.11]]
flowchart LR
  R["Real: captured or scraped"] --> A["Augmented: flips, crops, jitter, occlusions"] --> E["Edited: real people, changed age, pose, light"] --> C["Conditioned: new images from a real reference identity"] --> F["Fully synthetic"]
```

**spectrum** (real → synthetic): Five stages: <strong>Real</strong> (captured or scraped images of subjects), <strong>Augmented</strong> (flips, crops, colour jitter, synthetic occlusions), <strong>Edited</strong> (real people with changed age, pose, expression or lighting), <strong>Conditioned</strong> (new images generated from a real reference identity), <strong>Fully synthetic</strong> (identities that, ideally, match no real person). <span class="cite">L01 p.11</span>

*Why it matters:* “Moving right induces control and potentially privacy.” Exam question: place an example on the spectrum.

**semi-synthetic / hybrid** (between real and fully synthetic): Everything between “Real” and “Fully synthetic” still starts from something real: augmented real images, real people edited (age, pose, expression, lighting), or new images generated from a real reference identity. The slide groups the five stages under the headers REAL, SEMI-SYNTHETIC / HYBRID and SYNTHETIC (check in the PDF exactly which stages sit under which header). <span class="cite">L01 p.11</span>

*Why it matters:* Not fully synthetic, so privacy questions remain. Conditioned generation “starts from real faces or their embeddings” <span class="cite">p.33</span>.

### 1.4 Three routes to synthetic humans (L01 p.12)

```figure
Three routes to synthetic humans [[p.12]]
flowchart TB
  G["synthetic humans"] --> R1["1: graphics and simulation: parametric 3D models, perfect labels, domain gap"]
  G --> R2["2: learned generative models: VAEs, GANs, diffusion"]
  G --> R3["3: hybrid 3D + neural: 3D control with learned realism"]
```

**route 1: graphics and simulation**: Parametric 3D face and body models, rendered with controlled pose, light and camera. Pro: perfect labels, full control. Con: visible domain gap, costly assets. Example: Varol et al., <em>Learning from Synthetic Humans</em>, CVPR 2017. <span class="cite">L01 p.12</span>

*Why it matters:* Perfect labels is the strength; the domain gap is the price <span class="cite">p.32</span>.

**route 2: learned generative models**: VAEs, GANs and diffusion models learn the data distribution from real images. Pro: photorealism. Con: weaker label control; may inherit or leak training data. Example: DCFace, Kim et al., CVPR 2023. <span class="cite">L01 p.12</span>

*Why it matters:* The realism comes from real data, so privacy and bias come with it <span class="cite">pp.33–34</span>.

**route 3: hybrid 3D + neural**: Combine 3D model control with learned realism, e.g. 3D-guided GANs or diffusion. Pro: control and realism together. Con: complex pipelines, harder to analyse. Example: DiscoFaceGAN, Deng et al., CVPR 2020. <span class="cite">L01 p.12</span>

*Why it matters:* It takes the best of routes 1 and 2, at the cost of complexity.

### 1.5 Generative AI in nutshell (L01 p.14)

**unconditional vs conditional generation**: Unconditional: learn <code>p<sub>θ</sub>(x) ≈ p<sub>data</sub>(x)</code>, then sample <code>x ~ p<sub>θ</sub>(x)</code>. Conditional: sample <code>x ~ p<sub>θ</sub>(x &#124; c)</code> where <code>c</code> is identity, age, pose, text … <span class="cite">L01 p.14</span>

*Why it matters:* Conditioning is how you get control: identity-conditioned GANs (SFace) and diffusion (IDiff-Face) are the slide's examples.

**VAE · GAN · diffusion** (three families): <strong>VAE</strong>: encode to a latent space, decode back, trained with a likelihood bound (lecture 4). <strong>GAN</strong>: a generator fools a discriminator; sharp but harder to train (lecture 5). <strong>Diffusion</strong>: learn to remove noise step by step; strong quality and control (lecture 6). <span class="cite">L01 p.14</span>

*Why it matters:* One sentence each is enough for a first exam answer. Details follow in lectures 4–6.

### 1.6 Learning a generative model (L01 p.15)

```figure
Learning a generative model: min over θ of d(p_data, p_θ) [[p.15]]
flowchart LR
  D["data D: samples from p_data"] --> M["model family M, parameters θ"] --> P["p_θ close to p_data under a distance d"]
  Q["three questions: representation, objective, optimisation"] -.-> M
```

**learning a generative model** (min<sub>θ</sub> d(p<sub>data</sub>, p<sub>θ</sub>)): Data <code>D</code> is a finite set of samples from <code>p<sub>data</sub></code>. Pick parameters <code>θ</code> in a model family <code>M</code> so that <code>p<sub>θ</sub></code> is close to <code>p<sub>data</sub></code>, where <code>d(·,·)</code> is a distance between distributions. Three questions: <strong>representation</strong> (how is <code>M</code> parameterised?), <strong>objective</strong> (which <code>d</code>?), <strong>optimisation</strong> (how to minimise it?). <span class="cite">L01 p.15</span>

*Why it matters:* VAEs, GANs and diffusion models answer these three questions differently (lectures 4–6). This is the frame for the whole course.

### 1.7 What can a generative model do? (L01 p.16)

**density estimation vs sampling** (two queries): Density estimation: how likely is <code>x</code> under the model (high for real-looking samples). Sampling: generate <code>x<sub>new</sub> ~ p<sub>θ</sub>(x)</code>. VAE: lower bound / fast. GAN: none (implicit) / fast. Diffusion: bound or exact via ODE / slow, iterative. <span class="cite">L01 p.16</span>

*Why it matters:* “No model family is best at two queries”, hence the variety of approaches. Sampling is “the core of this course”.

## 2. Why real human data is not enough

### 2.1 The life cycle of a real human dataset (L01 p.18)

**life cycle of a real dataset** (6 stages): Collect (web scraping or costly capture) → Consent (often missing, unclear or withdrawn later) → Annotate (slow, expensive, noisy, subjective) → Curate (skews are hard to fix after collection) → Train (models can memorize training subjects) → Deploy. <span class="cite">L01 p.18</span>

*Why it matters:* “Every stage carries a cost or a risk.” Synthetic data attacks several at once, “but … it might introduce new ones”.

### 2.2 What makes human data different (L01 p.19)

**what makes human data different** (4 properties): 1 It <strong>identifies</strong> people (a face, voice or walking style is a biometric trait, often for life). 2 It <strong>reveals sensitive attributes</strong> (age, gender, ethnicity, health can be inferred). 3 Its subjects have <strong>rights</strong> (consent, purpose limitation, right to erasure). 4 It is <strong>enormously varied</strong> (pose, expression, age, lighting, accessories form a long tail). <span class="cite">L01 p.19</span>

*Why it matters:* These four are the reason the course exists. Data and privacy framing is graded content, not small talk.

### 2.3 Privacy: example face datasets have been withdrawn (L01 p.20)

**GDPR Art. 9 · EU AI Act**: GDPR Art. 9: biometric data processed to uniquely identify a person is a special category; it needs explicit consent or another narrow legal basis. EU AI Act (2024): prohibits building facial recognition databases through untargeted scraping of facial images from the internet or CCTV. <span class="cite">L01 p.20</span>

*Why it matters:* Name both with their one-line content. The AI Act also requires deepfakes and AI-generated content to be labelled <span class="cite">p.37</span>.

**withdrawn datasets** (MS-Celeb-1M · DukeMTMC · MegaFace): MS-Celeb-1M (face recognition) 2019, DukeMTMC (person re-ID) 2019, MegaFace (face recognition) 2020. “Web-crawled datasets were assembled without the informed consent of the people depicted.” Papers using the originals and their derivatives kept growing after withdrawal (Peng et al., NeurIPS D&amp;B 2021). <span class="cite">L01 p.20</span>

*Why it matters:* A withdrawn dataset still lives on in derivatives. Consent problems do not go away with a takedown.

### 2.4 Imbalance: skewed data, unequal models (L01 p.21)

**imbalance** (skewed data, unequal models): Buolamwini &amp; Gebru (FAT&#42; 2018), Pilot Parliaments Benchmark, balanced by skin type and gender: commercial gender classifiers had error up to <strong>34.7 %</strong> for darker-skinned women and <strong>0.8 %</strong> for lighter-skinned men. Why: web data mirrors who is photographed and posted online. Why hard to fix: targeted collection is slow, costly and raises its own consent issues. <span class="cite">L01 p.21</span>

*Why it matters:* The synthetic idea: “generate balanced data by construction, <em>if the generator itself is unbiased</em>.” That condition is the exam trap <span class="cite">p.34</span>.

### 2.5 Annotation: richer labels cost more (L01 p.22)

**annotation cost** (richer labels cost more): Identity: cheap per image but very costly or noisy at large scale. Attribute: manual or semi-automated, very costly. 3D body pose and shape: needs motion capture or multi-view rigs. From a synthetic pipeline all three are “by design, free”. <span class="cite">L01 p.22</span>

*Why it matters:* “When you generate the data, you know the ground truth.” Labels are a by-product of generation.

### 2.6 Scarcity: the long tail is missing (L01 p.23)

**scarcity** (the long tail is missing): “The data you need most is often the data you have least.” Four kinds: <strong>rare conditions</strong> (extreme pose, heavy occlusion, low light, motion blur, large age gaps), <strong>under-sampled groups</strong> (children, older adults), <strong>new sensors</strong> (near-infrared, thermal, depth, event cameras), <strong>adversarial cases</strong> (attacks, morphs, deepfakes evolve faster than datasets). <span class="cite">L01 p.23</span>

*Why it matters:* Do not mix it up with imbalance: imbalance is skew in what exists, scarcity is what barely exists at all.

## 3. Where it is used and what it makes possible

### 3.1 Where synthetic human data is used (L01 p.25)

**applications** (6 areas): Face recognition and verification (training without scraped identities); body and pose estimation (2D/3D pose, human mesh recovery); action, gesture and gait; driving and AR/VR (pedestrian models, avatars); healthcare (research data without exposing patients); deepfake and attack detection (training detectors on generated forgeries). <span class="cite">L01 p.25</span>

*Why it matters:* Be ready to name three with one reason each. Example dataset: FRCSyn challenge, WACV 2024.

### 3.2 Case study 1: synthetic face recognition (L01 p.26)

**case study 1: synthetic face recognition** (2021 → 2026): SynFace 2021 (GAN) · SFace 2022 (conditional StyleGAN) · DigiFace-1M 2023 (rendered) · DCFace and IDiff-Face 2023 (diffusion) · UIFace 2025 (diffusion) · IDPerturb 2026 (diffusion). Trend: the accuracy gap to training on large real datasets has narrowed considerably with each generation. Still open: a gap remains on hard benchmarks. <span class="cite">L01 p.26</span>

*Why it matters:* The route changes with time: GAN → rendering → diffusion. The honest conclusion is “narrowed, not closed”.

### 3.3 Case study 2: dense labels (L01 p.28)

**case study 2: dense labels** (faces and bodies): <em>Fake It Till You Make It</em> (Wood et al., ICCV 2021): 100,000 rendered faces with perfect landmark and segmentation labels; trained on synthetic data alone, models matched real-data training. <em>BEDLAM</em> (Black et al., CVPR 2023): rendered videos of diverse bodies; 3D pose and shape regressors trained only on it reached state-of-the-art accuracy on real benchmarks. <span class="cite">L01 p.28</span>

*Why it matters:* Lesson: “the more expensive the label, the stronger the case for synthetic data.” Dense labels are where rendering shines.

### 3.4 What synthetic data makes possible (L01 p.30)

**opportunities** (3 things it makes possible): 1 <strong>Controllable, densely labelled data at scale</strong>: every label known by construction; vary pose, age or lighting while identity stays fixed. 2 <strong>Generating data from under-representative samples</strong>: generate balanced data. 3 <strong>Rare scenarios “without” safety or privacy risk</strong>: generate data without collecting them from real people. <span class="cite">L01 p.30</span>

*Why it matters:* The slide puts “without” in quotation marks on purpose: the risk is reduced, not removed <span class="cite">p.33</span>.

## 4. Challenges: six ways it can go wrong

### 4.1 Challenge 1: the domain gap (L01 p.32)

**domain gap** (challenge 1): Synthetic data differs from real data in two ways. <strong>Appearance gap</strong>: textures, skin, hair, body shape, movement and lighting look slightly “off”; generator artefacts. <strong>Content gap</strong>: poses, ages, backgrounds and identities differ from testing data. “Only part of the real distribution is covered by the synthetic one.” <span class="cite">L01 p.32</span>

*Why it matters:* It is the price of route 1 (rendering) and the reason utility on real test data matters <span class="cite">p.35</span>.

### 4.2 Challenge 2: synthetic not 100% necessarily = private (L01 p.33)

**memorisation** (challenge 2a): Generators can reproduce images that closely resemble people in their training set. Figure: real FFHQ training faces (top) and the closest StyleGAN2 samples (bottom), Tinsley et al., WACV 2021. <span class="cite">L01 p.33</span>

*Why it matters:* Synthetic does not mean “nobody's face”. A generator can copy.

**membership inference** (challenge 2b): An attacker may infer whether a person's images were used to train the generator. <span class="cite">L01 p.33</span>

*Why it matters:* Even without a copy, the model can reveal who was in the training set.

**reference identities** (challenge 2c): Some identity-conditioned generation starts from real faces or their embeddings. <span class="cite">L01 p.33</span>

*Why it matters:* That is the “Conditioned” stage of the spectrum: real people are still the input <span class="cite">p.11</span>.

### 4.3 Challenge 3: bias in, bias out (L01 p.34)

**bias in, bias out** (challenge 3a, 3b): <strong>Inherited bias</strong>: a generator trained on skewed data reproduces, and can amplify, that skew. “Balanced labels do not guarantee balanced quality.” <strong>Too little variation</strong>: samples are often “too clean” (frontal, well lit, few occlusions); mode collapse narrows diversity further. <span class="cite">L01 p.34</span>

*Why it matters:* This is why “balanced by construction” needs the condition “if the generator itself is unbiased” <span class="cite">p.21</span>.

**model collapse** (challenge 3c): Training generators recursively on generated data makes them lose the tails of the distribution (Shumailov et al., Nature 2024). Figure: a VAE retrained on its own samples for 5, 10, 20 generations loses diversity. <span class="cite">L01 p.34</span>

*Why it matters:* Rare cases vanish first, and those are exactly the cases we wanted synthetic data for.

### 4.4 Challenge 4: is the data good? (L01 p.35)

**five quality dimensions** (challenge 4): <strong>Realism</strong> (looks like real data? FID, human studies). <strong>Diversity</strong> (covers the variation needed? precision / recall of distributions). <strong>Consistency</strong> (sample matches its label or identity? identity similarity, attribute classifiers). <strong>Utility</strong> (a model trained on it works on real data? downstream accuracy on real test sets). <strong>Privacy</strong> (reveals training subjects? identity matching against training data). <span class="cite">L01 p.35</span>

*Why it matters:* “No single number captures all five. Utility on real test data is the final arbiter, but not the only one.” Precision = realism, recall = coverage. Lecture 12 goes deeper.

### 4.5 Challenge 5: misuse and dual use (L01 p.36)

**misuse and dual use** (challenge 5): Beneficial: privacy-preserving training and benchmark data, fairer models through targeted coverage, safe testing of rare scenarios, training data for deepfake and attack detectors. Harmful: deepfakes for fraud and disinformation, non-consensual intimate imagery, impersonation attacks on biometric systems, erosion of trust in genuine images. Responsibility: document datasets (<em>Datasheets for Datasets</em>, Gebru et al. 2021), disclose synthetic content, consider misuse before release. <span class="cite">L01 p.36</span>

*Why it matters:* The same technology sits on both lists. Deepfake detectors need generated forgeries to train on.

### 4.6 Challenge 6: regulatory grey areas (L01 p.37)

**regulatory grey areas** (challenge 6): Four open questions. Is a synthetic image personal data? Not if it matches no one, but generators trained on real faces might reproduce real identities. Who consented to the generator? Training on real human data is itself processing and needs a legal basis. Whose likeness? Identity-conditioned generation and face swapping use real appearance as input. What must be disclosed? The EU AI Act requires deepfakes and AI-generated content to be labelled. <span class="cite">L01 p.37</span>

*Why it matters:* Synthetic is not a legal free pass. The legal basis question moves from the images to the generator's training data.

## 5. Numbers to memorise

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

## 6. Exercises

Answer before you open the lesson; bring your answers to the chat.

```exam
[easy] <strong>Define.</strong> What is synthetic human data? Name four kinds of it and say how it differs from data captured from real individuals <span class="cite">L01 pp.8, 11</span>.
[easy] <strong>List.</strong> Give the five stages of the real → fully synthetic spectrum with one example each <span class="cite">L01 p.11</span>.
[hard] <strong>Explain.</strong> Why does the lecture say “the more expensive the label, the stronger the case for synthetic data”? Use Fake It Till You Make It and BEDLAM, and say what limits remain <span class="cite">L01 pp.28, 32</span>.
[hard] <strong>Discuss.</strong> Pick three stages of the real-data life cycle. For each, say how synthetic data helps and which new risk it can introduce <span class="cite">L01 pp.18, 33–34</span>.
```

## 7. Quick check

```mcq
Q: [easy] Which sentence matches the lecture's working definition of synthetic human data?
- Data about people captured from consenting subjects and then anonymised
- Data about people produced by a computational process, not captured from real individuals
- Any human dataset without names or other direct identifiers
A: 2
Why: Rendering, simulation or a learned generative model, instead of capture from real individuals <span class="cite">L01 p.8</span>.

Q: [easy] Which stage of the spectrum generates new images from a real reference identity?
- Conditioned
- Augmented
- Edited
A: 1
Why: Augmented = flips, crops, jitter. Edited = real people with changed age, pose, expression or lighting. Conditioned = new images from a reference identity <span class="cite">L01 p.11</span>.

Q: [hard] A team renders 3D face models with controlled pose, light and camera. Which trade-off do they accept?
- Weak label control, but photorealistic output
- Realistic images, but identity leakage from training
- Perfect labels, but a visible domain gap
A: 3
Why: Route 1: perfect labels and full control, but a visible domain gap and costly assets <span class="cite">L01 p.12</span>.
```

## 8. Further reading

Slides: lecture 01. Lesson <a href="../lessons/0001-l01-synthetic-human-data-keywords.html">0001</a> · cheat sheet <a href="../cheat-sheets/l01-introduction.html">L01</a>.
