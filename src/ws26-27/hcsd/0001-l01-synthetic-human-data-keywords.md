---
kind: lesson
course: HCSD
lecture: 01
topic: Why synthetic human data
deck: L01
lesson: 0001
title: Why synthetic human data, in 31 keywords
page_title: 0001 · Why synthetic human data in keywords
subtitle: Real human data is limited by privacy, imbalance, annotation cost and scarcity. Synthetic data attacks all four, but brings risks of its own.
win: You can explain the 31 keywords, place any dataset on the real → fully synthetic spectrum, name the limits of real human data and the six challenges of synthetic data, and judge “is it private?” and “is it good?” with the five-dimension check. About 40 minutes.
cheat: l01-introduction.html
slides: ../../slides/HCSD_Lecture01_Introduction_v1.pdf
footer: <p>Something unclear? Ask me in chat. Say “I don't get X” and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0002-l02-neural-network-preliminaries-keywords.html">0002 · Neural network preliminaries</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
progress: yes
bank: 20
---

## 1 · What synthetic human data is

```keywords
synth | synthetic human data |  | “Data depicting or describing people that is produced by a computational process (rendering, simulation or a learned generative model) instead of being captured directly from real individuals.” It covers images and video, 3D shape and motion, behavioural signals, labels and metadata. <span class="cite">L01 p.8</span> | This is the definition to quote. It talks about how the data is produced, not about privacy. “None of these people exist” is an aim, not a guarantee <span class="cite">p.33</span>.
spectrum | spectrum | real → synthetic | Five stages: <strong>Real</strong> (captured or scraped images of subjects), <strong>Augmented</strong> (flips, crops, colour jitter, synthetic occlusions), <strong>Edited</strong> (real people with changed age, pose, expression or lighting), <strong>Conditioned</strong> (new images generated from a real reference identity), <strong>Fully synthetic</strong> (identities that, ideally, match no real person). <span class="cite">L01 p.11</span> | “Moving right induces control and potentially privacy.” Exam question: place an example on the spectrum.
semi | semi-synthetic / hybrid | between real and fully synthetic | Everything between “Real” and “Fully synthetic” still starts from something real: augmented real images, real people edited (age, pose, expression, lighting), or new images generated from a real reference identity. The slide groups the five stages under the headers REAL, SEMI-SYNTHETIC / HYBRID and SYNTHETIC (check in the PDF exactly which stages sit under which header). <span class="cite">L01 p.11</span> | Not fully synthetic, so privacy questions remain. Conditioned generation “starts from real faces or their embeddings” <span class="cite">p.33</span>.
r_graphics | route 1: graphics and simulation |  | Parametric 3D face and body models, rendered with controlled pose, light and camera. Pro: perfect labels, full control. Con: visible domain gap, costly assets. Example: Varol et al., <em>Learning from Synthetic Humans</em>, CVPR 2017. <span class="cite">L01 p.12</span> | Perfect labels is the strength; the domain gap is the price <span class="cite">p.32</span>.
r_learned | route 2: learned generative models |  | VAEs, GANs and diffusion models learn the data distribution from real images. Pro: photorealism. Con: weaker label control; may inherit or leak training data. Example: DCFace, Kim et al., CVPR 2023. <span class="cite">L01 p.12</span> | The realism comes from real data, so privacy and bias come with it <span class="cite">pp.33–34</span>.
r_hybrid | route 3: hybrid 3D + neural |  | Combine 3D model control with learned realism, e.g. 3D-guided GANs or diffusion. Pro: control and realism together. Con: complex pipelines, harder to analyse. Example: DiscoFaceGAN, Deng et al., CVPR 2020. <span class="cite">L01 p.12</span> | It takes the best of routes 1 and 2, at the cost of complexity.
condgen | unconditional vs conditional generation |  | Unconditional: learn <code>p<sub>θ</sub>(x) ≈ p<sub>data</sub>(x)</code>, then sample <code>x ~ p<sub>θ</sub>(x)</code>. Conditional: sample <code>x ~ p<sub>θ</sub>(x &#124; c)</code> where <code>c</code> is identity, age, pose, text … <span class="cite">L01 p.14</span> | Conditioning is how you get control: identity-conditioned GANs (SFace) and diffusion (IDiff-Face) are the slide's examples.
objective | learning a generative model | min<sub>θ</sub> d(p<sub>data</sub>, p<sub>θ</sub>) | Data <code>D</code> is a finite set of samples from <code>p<sub>data</sub></code>. Pick parameters <code>θ</code> in a model family <code>M</code> so that <code>p<sub>θ</sub></code> is close to <code>p<sub>data</sub></code>, where <code>d(·,·)</code> is a distance between distributions. Three questions: <strong>representation</strong> (how is <code>M</code> parameterised?), <strong>objective</strong> (which <code>d</code>?), <strong>optimisation</strong> (how to minimise it?). <span class="cite">L01 p.15</span> | VAEs, GANs and diffusion models answer these three questions differently (lectures 4–6). This is the frame for the whole course.
queries | density estimation vs sampling | two queries | Density estimation: how likely is <code>x</code> under the model (high for real-looking samples). Sampling: generate <code>x<sub>new</sub> ~ p<sub>θ</sub>(x)</code>. VAE: lower bound / fast. GAN: none (implicit) / fast. Diffusion: bound or exact via ODE / slow, iterative. <span class="cite">L01 p.16</span> | “No model family is best at two queries”, hence the variety of approaches. Sampling is “the core of this course”.
families | VAE · GAN · diffusion | three families | <strong>VAE</strong>: encode to a latent space, decode back, trained with a likelihood bound (lecture 4). <strong>GAN</strong>: a generator fools a discriminator; sharp but harder to train (lecture 5). <strong>Diffusion</strong>: learn to remove noise step by step; strong quality and control (lecture 6). <span class="cite">L01 p.14</span> | One sentence each is enough for a first exam answer. Details follow in lectures 4–6.
milestones | milestone papers | 2014 → 2023 | 2014 VAE and GAN · 2015 diffusion idea · 2016 DCGAN · 2018 Progressive GAN (first megapixel faces) · 2019 StyleGAN (FFHQ) · 2020 DDPM · 2021 CLIP · 2022 latent diffusion · 2023 ControlNet. <span class="cite">L01 pp.9–10</span> | Know the order and the family: VAE, GAN, diffusion, multimodal. Faces became sharp with Progressive GAN and StyleGAN.
```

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

Q: [easy] Which model family does the lecture describe as “a generator fools a discriminator; sharp but harder to train”?
- Diffusion model
- VAE
- GAN
A: 3
Why: GAN: a generator fools a discriminator (lecture 5). VAE: encode to a latent space, decode back, likelihood bound. Diffusion: learn to remove noise step by step <span class="cite">L01 p.14</span>.

Q: [easy] Among the milestone papers, what did CLIP (2021) contribute?
- Joint image–text embeddings
- Diffusion in latent space
- Spatial control of diffusion
A: 1
Why: CLIP: joint image–text embeddings. Latent diffusion (2022) is diffusion in latent space; ControlNet (2023) is spatial control of diffusion <span class="cite">L01 p.9</span>.

Q: [hard] A project needs fast sampling and at least a lower bound on the density. Which family fits best?
- GAN
- VAE
- Diffusion model
A: 2
Why: VAE: lower bound, fast sampling. GAN: no explicit density (implicit). Diffusion: bound or exact via ODE, but slow, iterative sampling <span class="cite">L01 p.16</span>.
```

## 2 · Why real human data is not enough

```keywords
lifecycle | life cycle of a real dataset | 6 stages | Collect (web scraping or costly capture) → Consent (often missing, unclear or withdrawn later) → Annotate (slow, expensive, noisy, subjective) → Curate (skews are hard to fix after collection) → Train (models can memorize training subjects) → Deploy. <span class="cite">L01 p.18</span> | “Every stage carries a cost or a risk.” Synthetic data attacks several at once, “but … it might introduce new ones”.
human | what makes human data different | 4 properties | 1 It <strong>identifies</strong> people (a face, voice or walking style is a biometric trait, often for life). 2 It <strong>reveals sensitive attributes</strong> (age, gender, ethnicity, health can be inferred). 3 Its subjects have <strong>rights</strong> (consent, purpose limitation, right to erasure). 4 It is <strong>enormously varied</strong> (pose, expression, age, lighting, accessories form a long tail). <span class="cite">L01 p.19</span> | These four are the reason the course exists. Data and privacy framing is graded content, not small talk.
law | GDPR Art. 9 · EU AI Act |  | GDPR Art. 9: biometric data processed to uniquely identify a person is a special category; it needs explicit consent or another narrow legal basis. EU AI Act (2024): prohibits building facial recognition databases through untargeted scraping of facial images from the internet or CCTV. <span class="cite">L01 p.20</span> | Name both with their one-line content. The AI Act also requires deepfakes and AI-generated content to be labelled <span class="cite">p.37</span>.
withdrawn | withdrawn datasets | MS-Celeb-1M · DukeMTMC · MegaFace | MS-Celeb-1M (face recognition) 2019, DukeMTMC (person re-ID) 2019, MegaFace (face recognition) 2020. “Web-crawled datasets were assembled without the informed consent of the people depicted.” Papers using the originals and their derivatives kept growing after withdrawal (Peng et al., NeurIPS D&amp;B 2021). <span class="cite">L01 p.20</span> | A withdrawn dataset still lives on in derivatives. Consent problems do not go away with a takedown.
imbalance | imbalance | skewed data, unequal models | Buolamwini &amp; Gebru (FAT&#42; 2018), Pilot Parliaments Benchmark, balanced by skin type and gender: commercial gender classifiers had error up to <strong>34.7 %</strong> for darker-skinned women and <strong>0.8 %</strong> for lighter-skinned men. Why: web data mirrors who is photographed and posted online. Why hard to fix: targeted collection is slow, costly and raises its own consent issues. <span class="cite">L01 p.21</span> | The synthetic idea: “generate balanced data by construction, <em>if the generator itself is unbiased</em>.” That condition is the exam trap <span class="cite">p.34</span>.
annotation | annotation cost | richer labels cost more | Identity: cheap per image but very costly or noisy at large scale. Attribute: manual or semi-automated, very costly. 3D body pose and shape: needs motion capture or multi-view rigs. From a synthetic pipeline all three are “by design, free”. <span class="cite">L01 p.22</span> | “When you generate the data, you know the ground truth.” Labels are a by-product of generation.
scarcity | scarcity | the long tail is missing | “The data you need most is often the data you have least.” Four kinds: <strong>rare conditions</strong> (extreme pose, heavy occlusion, low light, motion blur, large age gaps), <strong>under-sampled groups</strong> (children, older adults), <strong>new sensors</strong> (near-infrared, thermal, depth, event cameras), <strong>adversarial cases</strong> (attacks, morphs, deepfakes evolve faster than datasets). <span class="cite">L01 p.23</span> | Do not mix it up with imbalance: imbalance is skew in what exists, scarcity is what barely exists at all.
```

```mcq
Q: [easy] What do the withdrawals of MS-Celeb-1M, DukeMTMC and MegaFace illustrate?
- They were assembled without informed consent
- Synthetic data had already replaced them
- Their annotations were too noisy to use
A: 1
Why: Web-crawled datasets lacked informed consent of the people depicted <span class="cite">L01 p.20</span>.

Q: [hard] Why is the 34.7 % vs 0.8 % error gap hard to fix by collecting more real data?
- Classifiers cannot be retrained on balanced data
- Targeted collection is slow, costly and raises its own consent issues
- Vendors never publish their error rates
A: 2
Why: That is the slide's reason; web data also mirrors who is photographed and posted <span class="cite">L01 p.21</span>.

Q: [hard] Children and older adults are under-sampled in a face dataset. Which problem is this, and what is the synthetic idea?
- Imbalance; nothing synthetic can help here
- Consent; remove the subjects from the dataset
- Scarcity; generate data for the under-sampled groups
A: 3
Why: “Under-sampled groups” is one of the four scarcity items <span class="cite">L01 p.23</span>. Generating balanced data is the synthetic idea <span class="cite">p.30</span>.

Q: [easy] At which stage of the life cycle of a real human dataset is the problem “often missing, unclear or withdrawn later”?
- Annotate
- Curate
- Consent
A: 3
Why: Consent. Annotate = slow, expensive, noisy, subjective. Curate = skews are hard to fix after collection <span class="cite">L01 p.18</span>.

Q: [hard] A model infers a person's health status from face images, possibly without the person knowing. Which property of human data is this?
- It identifies people
- It reveals sensitive attributes
- Its subjects have rights
A: 2
Why: Property 2: age, gender, ethnicity or health status can be inferred, sometimes without the subject's awareness <span class="cite">L01 p.19</span>. Property 1 is about a biometric trait singling out an individual.
```

## 3 · Where it is used and what it makes possible

```keywords
apps | applications | 6 areas | Face recognition and verification (training without scraped identities); body and pose estimation (2D/3D pose, human mesh recovery); action, gesture and gait; driving and AR/VR (pedestrian models, avatars); healthcare (research data without exposing patients); deepfake and attack detection (training detectors on generated forgeries). <span class="cite">L01 p.25</span> | Be ready to name three with one reason each. Example dataset: FRCSyn challenge, WACV 2024.
case_fr | case study 1: synthetic face recognition | 2021 → 2026 | SynFace 2021 (GAN) · SFace 2022 (conditional StyleGAN) · DigiFace-1M 2023 (rendered) · DCFace and IDiff-Face 2023 (diffusion) · UIFace 2025 (diffusion) · IDPerturb 2026 (diffusion). Trend: the accuracy gap to training on large real datasets has narrowed considerably with each generation. Still open: a gap remains on hard benchmarks. <span class="cite">L01 p.26</span> | The route changes with time: GAN → rendering → diffusion. The honest conclusion is “narrowed, not closed”.
case_dense | case study 2: dense labels | faces and bodies | <em>Fake It Till You Make It</em> (Wood et al., ICCV 2021): 100,000 rendered faces with perfect landmark and segmentation labels; trained on synthetic data alone, models matched real-data training. <em>BEDLAM</em> (Black et al., CVPR 2023): rendered videos of diverse bodies; 3D pose and shape regressors trained only on it reached state-of-the-art accuracy on real benchmarks. <span class="cite">L01 p.28</span> | Lesson: “the more expensive the label, the stronger the case for synthetic data.” Dense labels are where rendering shines.
opps | opportunities | 3 things it makes possible | 1 <strong>Controllable, densely labelled data at scale</strong>: every label known by construction; vary pose, age or lighting while identity stays fixed. 2 <strong>Generating data from under-representative samples</strong>: generate balanced data. 3 <strong>Rare scenarios “without” safety or privacy risk</strong>: generate data without collecting them from real people. <span class="cite">L01 p.30</span> | The slide puts “without” in quotation marks on purpose: the risk is reduced, not removed <span class="cite">p.33</span>.
```

```mcq
Q: [easy] Which tasks did models reach real-data quality on when trained on 100,000 rendered faces (Fake It Till You Make It)?
- Landmark localisation and face parsing
- Gait recognition from video
- Deepfake detection
A: 1
Why: Models trained on synthetic data alone matched real-data training on in-the-wild landmarks and face parsing <span class="cite">L01 p.28</span>.

Q: [hard] What does the lecture conclude from the synthetic face-recognition timeline (2021–2026)?
- Synthetic data closed the gap on every benchmark
- The gap narrowed each generation, but hard benchmarks remain
- Synthetic data cannot approach real-data accuracy
A: 2
Why: “Narrowed considerably” and “still open: a gap remains on hard benchmarks” <span class="cite">L01 p.26</span>.

Q: [easy] What did 3D pose and shape regressors trained only on BEDLAM (rendered videos of diverse bodies) achieve?
- State-of-the-art accuracy on real benchmarks
- Accuracy only on synthetic test sets
- Lower accuracy than any real-data model
A: 1
Why: They reached state-of-the-art accuracy on real benchmarks <span class="cite">L01 p.28</span>.

Q: [hard] A team renders one identity under many poses, ages and lighting set-ups, with every label known. Which opportunity are they using?
- Rare scenarios without safety or privacy risk
- Generating data from under-representative samples
- Controllable, densely labelled data at scale
A: 3
Why: Opportunity 1: every label is known by construction; pose, age or lighting vary while identity stays fixed <span class="cite">L01 p.30</span>.
```

## 4 · Challenges: six ways it can go wrong

```keywords
gap | domain gap | challenge 1 | Synthetic data differs from real data in two ways. <strong>Appearance gap</strong>: textures, skin, hair, body shape, movement and lighting look slightly “off”; generator artefacts. <strong>Content gap</strong>: poses, ages, backgrounds and identities differ from testing data. “Only part of the real distribution is covered by the synthetic one.” <span class="cite">L01 p.32</span> | It is the price of route 1 (rendering) and the reason utility on real test data matters <span class="cite">p.35</span>.
memo | memorisation | challenge 2a | Generators can reproduce images that closely resemble people in their training set. Figure: real FFHQ training faces (top) and the closest StyleGAN2 samples (bottom), Tinsley et al., WACV 2021. <span class="cite">L01 p.33</span> | Synthetic does not mean “nobody's face”. A generator can copy.
member | membership inference | challenge 2b | An attacker may infer whether a person's images were used to train the generator. <span class="cite">L01 p.33</span> | Even without a copy, the model can reveal who was in the training set.
refid | reference identities | challenge 2c | Some identity-conditioned generation starts from real faces or their embeddings. <span class="cite">L01 p.33</span> | That is the “Conditioned” stage of the spectrum: real people are still the input <span class="cite">p.11</span>.
bias | bias in, bias out | challenge 3a, 3b | <strong>Inherited bias</strong>: a generator trained on skewed data reproduces, and can amplify, that skew. “Balanced labels do not guarantee balanced quality.” <strong>Too little variation</strong>: samples are often “too clean” (frontal, well lit, few occlusions); mode collapse narrows diversity further. <span class="cite">L01 p.34</span> | This is why “balanced by construction” needs the condition “if the generator itself is unbiased” <span class="cite">p.21</span>.
collapse | model collapse | challenge 3c | Training generators recursively on generated data makes them lose the tails of the distribution (Shumailov et al., Nature 2024). Figure: a VAE retrained on its own samples for 5, 10, 20 generations loses diversity. <span class="cite">L01 p.34</span> | Rare cases vanish first, and those are exactly the cases we wanted synthetic data for.
quality | five quality dimensions | challenge 4 | <strong>Realism</strong> (looks like real data? FID, human studies). <strong>Diversity</strong> (covers the variation needed? precision / recall of distributions). <strong>Consistency</strong> (sample matches its label or identity? identity similarity, attribute classifiers). <strong>Utility</strong> (a model trained on it works on real data? downstream accuracy on real test sets). <strong>Privacy</strong> (reveals training subjects? identity matching against training data). <span class="cite">L01 p.35</span> | “No single number captures all five. Utility on real test data is the final arbiter, but not the only one.” Precision = realism, recall = coverage. Lecture 12 goes deeper.
dual | misuse and dual use | challenge 5 | Beneficial: privacy-preserving training and benchmark data, fairer models through targeted coverage, safe testing of rare scenarios, training data for deepfake and attack detectors. Harmful: deepfakes for fraud and disinformation, non-consensual intimate imagery, impersonation attacks on biometric systems, erosion of trust in genuine images. Responsibility: document datasets (<em>Datasheets for Datasets</em>, Gebru et al. 2021), disclose synthetic content, consider misuse before release. <span class="cite">L01 p.36</span> | The same technology sits on both lists. Deepfake detectors need generated forgeries to train on.
regul | regulatory grey areas | challenge 6 | Four open questions. Is a synthetic image personal data? Not if it matches no one, but generators trained on real faces might reproduce real identities. Who consented to the generator? Training on real human data is itself processing and needs a legal basis. Whose likeness? Identity-conditioned generation and face swapping use real appearance as input. What must be disclosed? The EU AI Act requires deepfakes and AI-generated content to be labelled. <span class="cite">L01 p.37</span> | Synthetic is not a legal free pass. The legal basis question moves from the images to the generator's training data.
```

<div class="key"><strong>Five takeaways</strong> <span class="cite">L01 p.38</span><br/>1 Synthetic human data is produced by rendering, generative models or both, from semi-synthetic to fully synthetic.<br/>2 Real human data is limited by privacy, imbalance, annotation cost and scarcity.<br/>3 It is used for faces, bodies, motion, driving, AR/VR, health and security.<br/>4 It offers controllable dense labels, bias mitigation and rare scenarios at scale.<br/>5 Domain gap, leakage, misuse and regulation are open: “privacy and fairness are claims to be measured”.</div>

```mcq
Q: [easy] What does the domain gap mean?
- Real data comes without labels
- Generators are slower than classifiers
- Synthetic data differs from real test data in look or content
A: 3
Why: Appearance gap (textures, lighting, artefacts) and content gap (poses, ages, backgrounds) <span class="cite">L01 p.32</span>.

Q: [hard] A generator is retrained on its own samples for 20 generations. What happens?
- It sharpens, because tails get more training
- It loses the tails of the distribution
- It stays unchanged, since all the data is synthetic
A: 2
Why: Model collapse: recursive training loses the tails and diversity <span class="cite">L01 p.34</span>.

Q: [easy] Which example measure goes with the privacy dimension of synthetic data quality?
- Identity matching against training data
- FID and human studies
- Downstream accuracy on real test sets
A: 1
Why: Privacy: does it reveal training subjects? Identity matching against training data. FID and human studies measure realism; downstream accuracy on real test sets measures utility <span class="cite">L01 p.35</span>.

Q: [hard] A generator makes realistic faces, but they cover only a small part of the real variation. Which precision / recall pair describes it?
- Low precision, high recall
- Low precision, low recall
- High precision, low recall
A: 3
Why: Precision = realism, recall = coverage. Realistic but narrow means high precision, low recall <span class="cite">L01 p.35</span>.

Q: [hard] In a synthetic dataset, images labelled as one identity look like different people. Which quality dimension fails?
- Realism
- Consistency
- Privacy
A: 2
Why: Consistency asks: does each sample match its label or identity? Measured by identity similarity and attribute classifiers <span class="cite">L01 p.35</span>.
```

<h2 id="recall">5 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
synthetic human data | Produced by rendering, simulation or a generative model, not captured from real people.
spectrum | Real · Augmented · Edited · Conditioned · Fully synthetic.
semi-synthetic / hybrid | Augmented, edited, conditioned: still tied to real people.
route 1: graphics and simulation | Rendered 3D humans: perfect labels, but a domain gap.
route 2: learned generative models | VAE/GAN/diffusion: realistic, but weaker control, may leak.
route 3: hybrid 3D + neural | 3D control + learned realism; complex pipelines.
unconditional vs conditional generation | Unconditional: x ~ p(x). Conditional: x ~ p(x &#124; c).
learning a generative model | Choose θ in M to minimise a distance between p&#95;data and p&#95;θ.
density estimation vs sampling | VAE: bound, fast. GAN: no density, fast. Diffusion: slow sampling.
VAE · GAN · diffusion | VAE: latent + bound. GAN: adversarial. Diffusion: denoising.
milestone papers | VAE/GAN 2014 → ProGAN/StyleGAN → DDPM 2020 → latent diffusion 2022.
life cycle of a real dataset | Collect · Consent · Annotate · Curate · Train · Deploy: each has a cost or risk.
what makes human data different | Identifies · sensitive · subjects' rights · long-tail variety.
GDPR Art. 9 · EU AI Act | GDPR Art. 9: biometrics need explicit consent. AI Act: no untargeted face scraping.
withdrawn datasets | Three famous datasets withdrawn 2019–2020 for missing consent.
imbalance | 34.7 % vs 0.8 %; web data is skewed; balance by construction if unbiased.
annotation cost | Real labels cost a lot; synthetic labels are known by construction.
scarcity | Rare conditions, under-sampled groups, new sensors, adversarial cases.
applications | Faces, bodies, gait, driving/AR-VR, health, deepfake detection.
case study 1: synthetic face recognition | GAN → rendered → diffusion; gap narrowed, not closed.
case study 2: dense labels | Faces (100k) and bodies (BEDLAM): synthetic alone matches real.
opportunities | Dense labels, balanced data, rare scenarios.
domain gap | Appearance gap + content gap between synthetic and real.
memorisation | Generator outputs near-copies of training faces.
membership inference | Attacker infers if a person was in the training set.
reference identities | Identity-conditioned generation starts from real faces.
bias in, bias out | Generators inherit and amplify skew; samples are too clean.
model collapse | Recursive training on own samples loses the tails.
five quality dimensions | Realism, diversity, consistency, utility, privacy.
misuse and dual use | Same tech helps and harms; document, disclose, consider misuse.
regulatory grey areas | Personal data? Consent for the generator? Likeness? Disclosure?
```

<h2 id="tf">6 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
T | [easy] Synthetic human data can include labels and metadata, not only images. | True. The four kinds are images and video, 3D shape and motion, behavioural signals, labels and metadata <span class="cite">L01 p.8</span>.
T | [easy] In the ideal case, fully synthetic identities match no real person. | True. That is the right end of the spectrum <span class="cite">L01 p.11</span>.
F | [easy] Flipping and cropping real images makes a dataset fully synthetic. | False. That is augmentation of real images, the second stage of the spectrum; only identities that, ideally, match no real person are fully synthetic <span class="cite">L01 p.11</span>.
F | [easy] A GAN gives an explicit density estimate of x. | False. The slide lists GAN density as “None (implicit)”, so there is no explicit density estimate <span class="cite">L01 p.16</span>.
F | [easy] Synthetic data is automatically private. | False. Memorisation, membership inference and reference identities can leak <span class="cite">L01 p.33</span>.
T | [easy] Moving right on the real → fully synthetic spectrum induces control and potentially privacy. | True. That is the slide's own annotation of the spectrum <span class="cite">L01 p.11</span>.
T | [easy] A face, a voice or a walking style can be a biometric trait that singles out an individual. | True. Property 1 of human data: it identifies people, “often for life” <span class="cite">L01 p.19</span>.
T | [easy] CLIP (2021) is listed among the milestone papers for joint image–text embeddings. | True. Radford et al., ICML 2021 <span class="cite">L01 p.9</span>.
F | [easy] GDPR Art. 9 prohibits building facial recognition databases by untargeted scraping, while the EU AI Act makes biometric data a special category. | False. Swapped. GDPR Art. 9: biometric data processed to identify a person is a special category. EU AI Act (2024): prohibits untargeted scraping of facial images from the internet or CCTV <span class="cite">L01 p.20</span>.
F | [easy] On real data, identity labels need motion capture or multi-view rigs. | False. That is the 3D body pose and shape label. Identity is cheap per image, but very costly or noisy at large scale <span class="cite">L01 p.22</span>.
F | [hard] Diffusion models sample fast, while GANs sample slowly and iteratively. | False. Reversed: GANs sample fast, diffusion is slow and iterative <span class="cite">L01 p.16</span>.
T | [hard] Graphics-based rendering gives perfect labels but suffers a visible domain gap. | True. Route 1 pros and cons <span class="cite">L01 p.12</span>.
F | [hard] If a synthetic dataset has balanced labels, balanced quality is guaranteed. | False. “Balanced labels do not guarantee balanced quality” <span class="cite">L01 p.34</span>.
T | [hard] Training a generator on real human data needs a legal basis, even if its outputs are synthetic. | True. Training is itself processing of real human data <span class="cite">L01 p.37</span>.
F | [hard] Utility on real test data is the only measure needed to judge synthetic data. | False. It is the final arbiter, “but not the only one”; there are five dimensions <span class="cite">L01 p.35</span>.
T | [hard] A VAE gives a lower bound on the density and samples fast; diffusion gives a bound or exact density via ODE, but samples slowly. | True. Table of the two queries <span class="cite">L01 p.16</span>.
F | [hard] Model collapse appears when a generator is trained once on real data; recursion on generated data is not needed. | False. Collapse comes from training generators recursively on generated data, which loses the tails of the distribution <span class="cite">L01 p.34</span>.
T | [hard] Synthetic data attacks several stages of the real-data life cycle at once, but it may introduce new risks. | True. “Every stage carries a cost or a risk. Synthetic data attacks several of them at once, but … it might introduce new ones” <span class="cite">L01 p.18</span>.
F | [hard] Hybrid 3D + neural pipelines combine control with realism and are simpler to analyse than learned models. | False. Their con is the opposite: complex pipelines, harder to analyse <span class="cite">L01 p.12</span>.
T | [hard] A synthetic image that matches no one is not personal data, but a generator trained on real faces might still reproduce real identities. | True. Both halves are on the regulatory slide: “Not if it matches no one, but …” <span class="cite">L01 p.37</span>.
```

<h2 id="whatis">7 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] synthetic human data? | Data depicting or describing people that is produced by a computational process (rendering, simulation or a learned generative model) instead of being captured directly from real individuals. It covers images and video, 3D shape and motion, behavioural signals, labels and metadata <span class="cite">L01 p.8</span>.
[easy] the spectrum from real to fully synthetic? | Real → Augmented → Edited → Conditioned → Fully synthetic. Augmented: flips, crops, jitter. Edited: real people with changed age, pose, expression, lighting. Conditioned: new images from a real reference identity. Moving right induces control and potentially privacy <span class="cite">L01 p.11</span>.
[easy] the domain gap? | The difference between synthetic and real data: an appearance gap (textures, skin, hair, lighting look “off”, artefacts) and a content gap (poses, ages, backgrounds, identities differ from test data) <span class="cite">L01 p.32</span>.
[easy] model collapse? | Training generators recursively on generated data makes them lose the tails of the distribution and diversity (Shumailov et al., Nature 2024) <span class="cite">L01 p.34</span>.
[easy] the difference between unconditional and conditional generation? | Unconditional: sample <code>x ~ p<sub>θ</sub>(x)</code>. Conditional: sample <code>x ~ p<sub>θ</sub>(x &#124; c)</code>, where c is identity, age, pose, text … <span class="cite">L01 p.14</span>.
[easy] scarcity of real human data, and its four kinds? | “The data you need most is often the data you have least.” 1 Rare conditions (extreme pose, heavy occlusion, low light, motion blur, large age gaps). 2 Under-sampled groups (children, older adults, rare facial or body characteristics). 3 New sensors (near-infrared, thermal, depth, event cameras with little public data). 4 Adversarial cases (attacks, morphs and deepfakes evolve faster than datasets) <span class="cite">L01 p.23</span>.
[easy] the three things synthetic data makes possible? | 1 Controllable, densely labelled data at scale: every label is known by construction; vary pose, age or lighting while identity stays fixed. 2 Generating data from under-representative samples: generate balanced data. 3 Rare scenarios “without” safety or privacy risk: generate data without collecting them from real people <span class="cite">L01 p.30</span>.
[easy] the difference between density estimation and sampling? | Density estimation: how likely is x under the model, <code>p<sub>θ</sub>(x)</code>; high for real-looking samples, low for anything else. Sampling: generate new data <code>x<sub>new</sub> ~ p<sub>θ</sub>(x)</code>, “the core of this course”. VAE: lower bound / fast. GAN: none (implicit) / fast. Diffusion: bound or exact via ODE / slow, iterative <span class="cite">L01 p.16</span>.
[easy] the structure of the course in three blocks? | Lectures 1–3 foundations (why synthetic human data, deep learning refresher, visual representation learning for humans). Lectures 4–6 generative models (VAEs, GANs, diffusion and controllable, identity-conditioned generation). Lectures 7–12 applications and evaluation (model development, foundation models, deepfakes, synthetic behavioural data, evaluation) <span class="cite">L01 pp.2, 4</span>.
[easy] the life cycle of a real human dataset? | Collect (web scraping or costly capture campaigns) → Consent (often missing, unclear or withdrawn later) → Annotate (slow, expensive, noisy, subjective) → Curate (skews are hard to fix after collection) → Train (models can memorize training subjects) → Deploy. “Every stage carries a cost or a risk” <span class="cite">L01 p.18</span>.
[hard] the difference between memorisation, membership inference and reference identities? | Memorisation: the generator reproduces images close to training people. Membership inference: an attacker infers whether a person's images were in the training set. Reference identities: identity-conditioned generation starts from real faces or their embeddings. All three show that synthetic is not automatically private <span class="cite">L01 p.33</span>.
[hard] the training objective of a generative model, and its three design questions? | <code>min<sub>θ∈M</sub> d(p<sub>data</sub>, p<sub>θ</sub>)</code>: choose parameters in a model family so that the model distribution is close to the data distribution. Questions: how is M parameterised (representation), which distance d (objective), how to minimise it (optimisation) <span class="cite">L01 p.15</span>.
[hard] the five dimensions of synthetic data quality, with one measure each? | Realism (FID, human studies), diversity (precision / recall), consistency (identity similarity, attribute classifiers), utility (downstream accuracy on real test sets), privacy (identity matching against training data). No single number captures all five <span class="cite">L01 p.35</span>.
[hard] the claim “labels come for free” in a synthetic pipeline, and where is the case strongest? | When you generate data you know the ground truth, so identity, attributes and 3D pose and shape are known by design. The more expensive the label on real data (e.g. dense landmarks, 3D pose), the stronger the case <span class="cite">L01 pp.22, 28</span>.
[hard] dual use in synthetic human data, and what is our responsibility? | The same technology enables beneficial uses (privacy-preserving data, fairer models, detector training) and harmful ones (deepfakes, non-consensual imagery, impersonation). Responsibility: document datasets (Datasheets for Datasets), disclose synthetic content, consider misuse before release <span class="cite">L01 p.36</span>.
[hard] the difference between “too clean” samples and model collapse (challenge 3)? | Too little variation: synthetic samples are often “too clean” (frontal, well lit, few occlusions); mode collapse narrows diversity further. Model collapse: training generators recursively on generated data makes them lose the tails of the distribution. Both reduce diversity, but collapse is caused by recursion on generated data <span class="cite">L01 p.34</span>.
[hard] the four regulatory grey-area questions, with the lecture's answer to each? | Is a synthetic human image personal data? Not if it matches no one, but generators trained on real faces might reproduce real identities. Who consented to the generator? Training on real human data is itself processing and needs a legal basis. Whose likeness is it? Identity-conditioned generation and face swapping use real people's appearance as input. What must be disclosed? The EU AI Act requires deepfakes and AI-generated content to be labelled <span class="cite">L01 p.37</span>.
[hard] the four limits of real human data, the synthetic response to each, and the caveat? | Privacy: generate rare scenarios without collecting people (caveat: memorisation, membership inference and reference identities, so not automatically private). Imbalance: generate balanced data by construction (caveat: only if the generator itself is unbiased; balanced labels do not guarantee balanced quality). Annotation cost: identity, attribute, 3D pose labels are known by design. Scarcity: rare conditions on demand, e.g. one synthetic identity with different accessories <span class="cite">L01 pp.17, 21–23, 30, 33–34</span>.
[hard] the roles of precision, recall and utility in judging synthetic data? | Precision = realism, recall = coverage (diversity), both measured on distributions. Utility = does a model trained on it work on real data, measured by downstream accuracy on real test sets. “No single number captures all five” dimensions. Utility on real test data is the final arbiter, but not the only one <span class="cite">L01 p.35</span>.
[hard] the lecture's reading of the synthetic face-recognition timeline? | SynFace 2021 (GAN) → SFace 2022 (conditional StyleGAN) → DigiFace-1M 2023 (rendered) → DCFace and IDiff-Face 2023 (diffusion) → UIFace 2025 and IDPerturb 2026 (diffusion). Trend: the accuracy gap to training on large real datasets has narrowed considerably with each generation of generators. Still open: a gap remains on hard benchmarks <span class="cite">L01 p.26</span>.
```

<h2 id="calc">8 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] Error rates 34.7 % (darker-skinned women) and 0.8 % (lighter-skinned men). Gap in percentage points, and the ratio?
S: <code>34.7 − 0.8 = 33.9</code> points; <code>34.7 / 0.8 ≈ 43</code>, so about 43 times higher <span class="cite">L01 p.21</span>.

Q: [easy] The course has 12 weekly lectures of 90 minutes. Total lecture time in hours?
S: <code>12 × 90 = 1,080</code> min <code>= 18</code> hours <span class="cite">L01 p.6</span>.

Q: [easy] Hypothetical: a scraped set has 9,000 images of group A and 1,000 of group B. How many synthetic images of B balance it?
S: <code>9,000 − 1,000 = 8,000</code>. This only helps if the generator is itself unbiased <span class="cite">L01 pp.21, 30</span>.

Q: [easy] Hypothetical: three candidate models have distances <code>d(p<sub>data</sub>, p<sub>θ</sub>) = 0.90, 0.35, 0.60</code>. Which does the objective choose?
S: The one with <code>0.35</code>, because the objective is <code>min d(p<sub>data</sub>, p<sub>θ</sub>)</code> <span class="cite">L01 p.15</span>.

Q: [easy] Hypothetical: hand-labelling landmarks takes 2 minutes per face. How long for 100,000 faces?
S: <code>100,000 × 2 = 200,000</code> min <code>≈ 3,333</code> h, about 83 working weeks of 40 h. Rendered faces carry the labels for free <span class="cite">L01 pp.22, 28</span>.

Q: [easy] Milestone years: GAN 2014, DDPM 2020, ControlNet 2023. How many years from GAN to DDPM, and from DDPM to ControlNet?
S: <code>2020 − 2014 = 6</code> years; <code>2023 − 2020 = 3</code> years <span class="cite">L01 p.9</span>.

Q: [easy] Lectures 4–6 cover generative models, 90 minutes each. How many minutes and hours is that?
S: <code>3 × 90 = 270</code> min <code>= 4.5</code> hours <span class="cite">L01 pp.2, 6</span>.

Q: [easy] Hypothetical: a face dataset has 50,000 images and 2 % show older adults. How many images show older adults, and how many do not?
S: <code>50,000 × 0.02 = 1,000</code> older-adult images; <code>50,000 − 1,000 = 49,000</code> others. Older adults are an under-sampled group <span class="cite">L01 p.23</span>.

Q: [easy] Hypothetical: a GAN needs 1 network pass per sample; a diffusion model needs 50 denoising steps, one pass each. How many passes for 10,000 samples, and what is the ratio?
S: GAN: <code>10,000 × 1 = 10,000</code> passes. Diffusion: <code>10,000 × 50 = 500,000</code> passes. Ratio <code>50 : 1</code>. Fast sampling for GANs, slow and iterative for diffusion <span class="cite">L01 p.16</span>.

Q: [easy] The face-recognition timeline lists 7 systems (SynFace, SFace, DigiFace-1M, DCFace, IDiff-Face, UIFace, IDPerturb). How many use diffusion, and what share?
S: DCFace, IDiff-Face, UIFace and IDPerturb: <code>4</code> of 7. Share <code>4/7 ≈ 57 %</code>. SynFace is a GAN, SFace a conditional StyleGAN, DigiFace-1M rendered <span class="cite">L01 p.26</span>.

Q: [hard] Hypothetical model-collapse toy: each generation keeps only the central 90 % of the probability mass. What mass is left after 5 and after 20 generations?
S: <code>0.9<sup>5</sup> ≈ 0.59</code> and <code>0.9<sup>20</sup> ≈ 0.12</code>. Tails vanish quickly under recursive training <span class="cite">L01 p.34</span>.

Q: [hard] Hypothetical: 100 generated samples: 80 lie inside the real data manifold. Of 200 real samples, 50 are covered by the generated ones. Precision and recall?
S: Precision <code>80/100 = 0.8</code> (realism). Recall <code>50/200 = 0.25</code> (coverage). Realistic but narrow: a typical “too clean” generator <span class="cite">L01 pp.34–35</span>.

Q: [hard] Hypothetical: variation factors: 5 poses × 4 expressions × 3 ages × 3 lighting set-ups. How many combinations? How many images per combination with 1,000 uniformly spread images?
S: <code>5·4·3·3 = 180</code> combinations; <code>1,000/180 ≈ 5.6</code> images each. Real data is not uniform, so many cells stay nearly empty: the long tail <span class="cite">L01 p.19</span>.

Q: [hard] Hypothetical: groups A, B, C have 7,000, 2,000, 1,000 images. You add synthetic images until all groups reach 7,000. How many are added, and what share of the final set is synthetic?
S: Added: <code>5,000 + 6,000 = 11,000</code>. Final size <code>21,000</code>; synthetic share <code>11,000/21,000 ≈ 52 %</code>. Over half the data now depends on the generator being unbiased <span class="cite">L01 pp.21, 34</span>.

Q: [hard] Hypothetical: a test set has 50 % lighter-skinned men (0.8 % error) and 50 % darker-skinned women (34.7 % error). What is the average error, and what does it hide?
S: <code>(0.8 + 34.7)/2 = 17.75 %</code>. The average hides a gap of 33.9 points between groups, which is why balanced benchmarks matter <span class="cite">L01 p.21</span>.

Q: [hard] Hypothetical: a dataset has 50,000 faces, 1,000 of them older adults (2 %). How many synthetic older-adult faces must you add so that older adults make up 10 % of the final set?
S: Solve <code>(1,000 + x)/(50,000 + x) = 0.10</code>. <code>1,000 + x = 5,000 + 0.1x</code>, so <code>0.9x = 4,000</code>, <code>x ≈ 4,444.4</code>, round up to <code>4,445</code>. Check: <code>5,445 / 54,445 ≈ 10.0 %</code>. About 8 % of the final set is synthetic, so its fairness depends on an unbiased generator <span class="cite">L01 pp.21, 23</span>.

Q: [hard] Hypothetical: of 10,000 generated faces, 30 are near-copies of training faces (as in Tinsley et al.). What is the copy rate, and how many near-copies in a release of 2,000,000 faces at the same rate?
S: Rate <code>30/10,000 = 0.3 %</code>. Release: <code>2,000,000 × 0.003 = 6,000</code> near-copies of real people. Memorisation makes “synthetic” not automatically private <span class="cite">L01 p.33</span>.

Q: [hard] Hypothetical: an extreme pose occurs in 0.1 % of scraped images. How many images must you scrape to get 5,000 examples, and how many examples are in a 200,000-image set? How many synthetic ones fill the gap?
S: Scrape: <code>5,000 / 0.001 = 5,000,000</code> images. In 200,000: <code>200,000 × 0.001 = 200</code> examples, so <code>5,000 − 200 = 4,800</code> must be synthetic. This is scarcity of rare conditions; synthetic data can make them on demand <span class="cite">L01 pp.23, 30</span>.

Q: [hard] Hypothetical: for the privacy check, 5,000 synthetic faces are each matched against 100,000 training faces, and 2 synthetic faces match a training identity. How many comparisons, and what share of synthetic faces is flagged?
S: Comparisons <code>5,000 × 100,000 = 500,000,000</code>. Flagged share <code>2/5,000 = 0.04 %</code>. Privacy is one of five dimensions (identity matching against training data); a low share does not replace the other four checks <span class="cite">L01 p.35</span>.

Q: [hard] Hypothetical: each of the 6 life-cycle stages is free of problems with probability 0.9, independently. What is the chance that a real dataset has no problem at any stage?
S: <code>0.9<sup>6</sup> ≈ 0.53</code>, so about 47 % of datasets have at least one cost or risk. Illustrates “every stage carries a cost or a risk” <span class="cite">L01 p.18</span>.
```

<h2 id="exam">9 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Define.</strong> What is synthetic human data? Name four kinds of it and say how it differs from data captured from real individuals <span class="cite">L01 pp.8, 11</span>.
[easy] <strong>List.</strong> Give the five stages of the real → fully synthetic spectrum with one example each <span class="cite">L01 p.11</span>.
[easy] <strong>List.</strong> Name four limitations of real human datasets and give an example for each <span class="cite">L01 pp.17–23</span>.
[easy] <strong>Explain.</strong> What makes human data different from other data? Give the four properties <span class="cite">L01 p.19</span>.
[easy] <strong>List.</strong> Name the five quality dimensions of synthetic data and one example measure for each <span class="cite">L01 p.35</span>.
[easy] <strong>Explain.</strong> What do GDPR Art. 9 and the EU AI Act (2024) say about biometric and face data? Name two datasets withdrawn for missing consent <span class="cite">L01 p.20</span>.
[easy] <strong>List.</strong> Name the six areas where synthetic human data is used, with one reason each <span class="cite">L01 p.25</span>.
[easy] <strong>Describe.</strong> Give one sentence each on VAEs, GANs and diffusion models, and say what unconditional and conditional generation mean <span class="cite">L01 p.14</span>.
[easy] <strong>List.</strong> Name the six challenges of synthetic human data and say in one sentence what each is about <span class="cite">L01 pp.31–37</span>.
[easy] <strong>Explain.</strong> For identity, attribute and 3D body pose and shape labels, compare the effort on real data with a synthetic pipeline <span class="cite">L01 p.22</span>.
[hard] <strong>Compare.</strong> Contrast the three routes to synthetic humans: pros, cons and one example paper each <span class="cite">L01 p.12</span>.
[hard] <strong>Argue.</strong> “Synthetic data solves the privacy problem.” Evaluate this with memorisation, membership inference and reference identities <span class="cite">L01 p.33</span>.
[hard] <strong>Explain.</strong> Using the numbers of Buolamwini &amp; Gebru, explain the imbalance problem, the synthetic idea and the condition it depends on <span class="cite">L01 pp.21, 34</span>.
[hard] <strong>Explain.</strong> What do “bias in, bias out” and model collapse mean, and why is a generator not an automatic fix for bias <span class="cite">L01 p.34</span>?
[hard] <strong>Design.</strong> You must train a face-recognition model without scraped identities. Choose a route, name the five checks you would run on the data, and name two legal or ethical risks <span class="cite">L01 pp.12, 35–37</span>.
[hard] <strong>Derive and compare.</strong> State the generative-model objective and its three design questions. Then compare VAEs, GANs and diffusion models on density estimation and sampling, and explain why no family is best at both <span class="cite">L01 pp.15–16</span>.
[hard] <strong>Plan.</strong> A lab wants to release a synthetic face dataset publicly. What must it document and disclose, which privacy leaks must it check, and which legal questions remain open <span class="cite">L01 pp.33, 36–37</span>.
[hard] <strong>Design.</strong> You must train a 3D pose and shape regressor without motion-capture data. Choose a route, say which labels you get for free, and name the domain-gap and evaluation issues you expect <span class="cite">L01 pp.12, 22, 28, 32, 35</span>.
[hard] <strong>Explain.</strong> Why does the lecture say “the more expensive the label, the stronger the case for synthetic data”? Use Fake It Till You Make It and BEDLAM, and say what limits remain <span class="cite">L01 pp.28, 32</span>.
[hard] <strong>Discuss.</strong> Pick three stages of the real-data life cycle. For each, say how synthetic data helps and which new risk it can introduce <span class="cite">L01 pp.18, 33–34</span>.
```

## Read next

<p>Reading list from the lecture <span class="cite">L01 p.39</span>: Boutros et al., <em>Synthetic data for face recognition</em> (2023); Wood et al., <em>Fake It Till You Make It</em> (ICCV 2021); Tinsley et al., <em>This face does not exist… but it might be yours!</em> (WACV 2021); Shumailov et al., <em>AI models collapse when trained on recursively generated data</em> (Nature 2024). Next lecture: neural network preliminaries <span class="cite">L01 p.40</span>. Then review with the <a href="../reference/l01-introduction.html">L01 cheat sheet</a>.</p>
