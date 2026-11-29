---
kind: page
section: Reference
course: HCSD
lecture: 01–06
topic: Slide checklist
title: Slide checklist
subtitle: Every slide of lectures 01–06 and the lesson section that covers it. Tick a slide off when you can explain it without notes.
out: reference/slide-checklist.html
---


## 1. Lecture 01 · Why synthetic human data

| Slide | Title | Covered in |
| --- | --- | --- |
| L01 p.1 | Human centric synthetic data introduction to synthetic human data and generative AI · lecture 1 | — |
| L01 p.2 | What is the course about? | lesson 0001 §4 |
| L01 p.3 | What you'll learn | — |
| L01 p.4 | Course roadmap | — |
| L01 p.5 | Today: learning objectives | — |
| L01 p.6 | Course logistics | lesson 0001 §4 |
| L01 p.7 | What is synthetic human data? definitions · real, semi-synthetic and synthetic · historical evolution · | — |
| L01 p.8 | Working definition | lesson 0001 §1 |
| L01 p.9 | Milestone research papers in generative AI | lesson 0001 §1 |
| L01 p.10 | Milestone research papers in generative AI | lesson 0001 §1 |
| L01 p.11 | Real, semi-synthetic, synthetic | lesson 0001 §1 |
| L01 p.12 | Three routes to synthetic humans | lesson 0001 §1 |
| L01 p.13 | Three routes to synthetic humans | — |
| L01 p.14 | Generative AI in nutshell | lesson 0001 §1 |
| L01 p.15 | Learning a generative model | lesson 0001 §1 |
| L01 p.16 | What can a generative model do? | lesson 0001 §1 |
| L01 p.17 | Motivation a model of humans is only as good as the human data it learned from. | lesson 0001 §4 |
| L01 p.18 | The life cycle of a real human dataset | lesson 0001 §2 |
| L01 p.19 | What makes human data different | lesson 0001 §2 |
| L01 p.20 | Privacy: example face datasets have been withdrawn | lesson 0001 §2 |
| L01 p.21 | Imbalance: skewed data, unequal models | lesson 0001 §2 |
| L01 p.22 | Annotation: richer labels cost more | lesson 0001 §2 |
| L01 p.23 | Scarcity: the long tail is missing | lesson 0001 §2 |
| L01 p.24 | Applications faces · bodies and pose · action, gesture and gait · driving and | — |
| L01 p.25 | Where synthetic human data is used | lesson 0001 §3 |
| L01 p.26 | Case study 1: synthetic face recognition | lesson 0001 §3 |
| L01 p.27 | Case study 1: synthetic face recognition | — |
| L01 p.28 | Case study 2: dense labels | lesson 0001 §3 |
| L01 p.29 | Opportunities controllable, densely labelled data at scale · bias mitigation · rare | — |
| L01 p.30 | What synthetic data makes possible | lesson 0001 §2 |
| L01 p.31 | Challenges domain gap · identity leakage · bias · evaluation · misuse · | lesson 0001 §4 |
| L01 p.32 | Challenge 1: the domain gap | lesson 0001 §1 |
| L01 p.33 | Challenge 2: synthetic not 100% necessarily = private | lesson 0001 §1 |
| L01 p.34 | Challenge 3: bias in, bias out | lesson 0001 §1 |
| L01 p.35 | Challenge 4: is the data good? | lesson 0001 §4 |
| L01 p.36 | Challenge 5: misuse and dual use | lesson 0001 §4 |
| L01 p.37 | Challenge 6: regulatory grey areas | lesson 0001 §2 |
| L01 p.38 | Five takeaways | lesson 0001 §4 |
| L01 p.39 | Reading list | lesson 0001 §4 |
| L01 p.40 | Next time: lecture 2 | lesson 0001 §4 |

## 2. Lecture 02 · Neural network preliminaries

| Slide | Title | Covered in |
| --- | --- | --- |
| L02 p.1 | Preliminaries of neural networks | — |
| L02 p.2 | Recap of lecture 1 | — |
| L02 p.3 | From previous lecture: three routes to synthetic humans | — |
| L02 p.4 | Learning objectives | — |
| L02 p.5 | Neural network fundamentals the learning problem · the artificial neuron · activation functions · | — |
| L02 p.6 | The learning problem | lesson 0002 §1 |
| L02 p.7 | The artificial neuron | lesson 0002 §1 |
| L02 p.8 | A single neuron solves or | lesson 0002 §1 |
| L02 p.9 | Xor: why a linear model cannot solve it | lesson 0002 §1 |
| L02 p.10 | Solving xor with one hidden layer | lesson 0002 §1 |
| L02 p.11 | Activation functions | lesson 0002 §1 |
| L02 p.12 | Multilayer perceptrons | lesson 0002 §1 |
| L02 p.13 | Notation: a network as a composition of layers | lesson 0002 §1 |
| L02 p.14 | Worked example: a forward pass | lesson 0002 §1 |
| L02 p.15 | Worked example: a forward pass | lesson 0002 §1 |
| L02 p.16 | Forward pass and loss functions | lesson 0002 §1 |
| L02 p.17 | Softmax and cross- entropy | lesson 0002 §1 |
| L02 p.18 | Worked example: softmax and cross-entropy | lesson 0002 §1 |
| L02 p.19 | Backpropagation and optimisation | — |
| L02 p.20 | The problem we are trying to solve | lesson 0002 §2 |
| L02 p.21 | The chain rule, step by step | lesson 0002 §2 |
| L02 p.22 | Backpropagation | lesson 0002 §2 |
| L02 p.23 | Worked example: backpropagation by hand | lesson 0002 §2 |
| L02 p.24 | Backpropagation in pytorch: autograd | lesson 0002 §2 |
| L02 p.25 | Vanishing and exploding gradients | lesson 0002 §2 |
| L02 p.26 | Gradient descent: the idea | lesson 0002 §2 |
| L02 p.27 | Gradient descent by hand | lesson 0002 §2 |
| L02 p.28 | Stochastic and mini- batch gradient descent | lesson 0002 §2 |
| L02 p.29 | One training iteration, end to end | lesson 0002 §2 |
| L02 p.30 | Momentum | lesson 0002 §2 |
| L02 p.31 | Gradient descent vs. momentum in a ravine | lesson 0002 §2 |
| L02 p.32 | Adaptive optimisers: rmsprop and ADAM | lesson 0002 §2 |
| L02 p.33 | ADAM, step by step | lesson 0002 §2 |
| L02 p.34 | Optimisers by hand: SGD and momentum – home exercises | lesson 0002 §2 |
| L02 p.35 | Optimisers by hand: rmsprop and ADAM – home exercises | lesson 0002 §2 |
| L02 p.36 | Optimisers at a glance | lesson 0002 §2 |
| L02 p.37 | Choosing an optimiser | lesson 0002 §5 |
| L02 p.38 | Choosing the learning rate | lesson 0002 §2 |
| L02 p.39 | Learning-rate schedules and warmup | lesson 0002 §2 |
| L02 p.40 | Quiz: backpropagation and optimisation (1/2) | — |
| L02 p.41 | Quiz: backpropagation and optimisation (1/2) | lesson 0002 §2 |
| L02 p.42 | Quiz: backpropagation and optimisation (2/2) | lesson 0002 §2 |
| L02 p.43 | Core architectures for vision convolutional networks · residual networks · U-NET | — |
| L02 p.44 | Convolution | lesson 0002 §3 |
| L02 p.45 | Padding, stride and channels | lesson 0002 §3 |
| L02 p.46 | Worked example: an edge- detecting filter | — |
| L02 p.47 | Pooling | lesson 0002 §3 |
| L02 p.48 | From alexnet to resnet | lesson 0002 §3 |
| L02 p.49 | Residual networks | lesson 0002 §3 |
| L02 p.50 | Why skip connections help: the gradient | lesson 0002 §3 |
| L02 p.51 | Resnet in detail: depth and bottlenecks | lesson 0002 §3 |
| L02 p.52 | U-NET: encoder–decoder with skip connections | lesson 0002 §3 |
| L02 p.53 | Upsampling, and U-NETS in this course | lesson 0002 §3 |
| L02 p.54 | Quiz: core architectures (1/2) | lesson 0002 §3 |
| L02 p.55 | Quiz: core architectures (2/2) | lesson 0002 §3 |
| L02 p.56 | Regularisation and generalisation | — |
| L02 p.57 | Over- and underfitting | lesson 0002 §3 |
| L02 p.58 | Example: polynomial fitting | lesson 0002 §4 |
| L02 p.59 | Data splits and leakage | lesson 0002 §4 |
| L02 p.60 | Dropout | lesson 0002 §4 |
| L02 p.61 | Augmentation and label tricks for human data | lesson 0002 §4 |
| L02 p.62 | Quiz: regularisation and generalisation (1/2) | lesson 0002 §4 |
| L02 p.63 | Training practicalities weight initialisation · normalisation layers · mixed precision · | — |
| L02 p.64 | Weight initialisation | lesson 0002 §5 |
| L02 p.65 | Batch normalisation | lesson 0002 §5 |
| L02 p.66 | Normalisation layers | lesson 0002 §5 |
| L02 p.67 | Reading loss curves | lesson 0002 §5 |
| L02 p.68 | A practical training recipe | lesson 0002 §5 |
| L02 p.69 | Activity: regularisation in practice | lesson 0002 §5 |
| L02 p.70 | Quiz: training practicalities (1/2) | lesson 0002 §5 |
| L02 p.71 | Looking ahead: the same toolbox everywhere | lesson 0002 §1 |
| L02 p.72 | Key concepts | — |
| L02 p.73 | Five takeaways | lesson 0002 §5 |
| L02 p.74 | Reading list | lesson 0002 §5 |

## 3. Lecture 03 · Visual representation learning

| Slide | Title | Covered in |
| --- | --- | --- |
| L03a p.1 | Visual representation learning for human data | — |
| L03a p.2 | Today's question | — |
| L03a p.3 | Recap of lecture 2 | — |
| L03a p.4 | Learning objectives | — |
| L03a p.5 | Core architectures for vision convolutional networks · residual networks · transformers · U-NET | — |
| L03a p.6 | Why CNNS for images? | lesson 0003 §1 |
| L03a p.7 | Convolution | lesson 0003 §1 |
| L03a p.8 | Padding, stride and channels | lesson 0003 §1 |
| L03a p.9 | Worked example: an edge- detecting filter | lesson 0003 §1 |
| L03a p.10 | Pooling | lesson 0003 §1 |
| L03a p.11 | From alexnet to resnet | lesson 0003 §1 |
| L03a p.12 | Residual networks | lesson 0003 §1 |
| L03a p.13 | Why skip connections help: the gradient | lesson 0003 §1 |
| L03a p.14 | Resnet in detail: depth and bottlenecks | lesson 0003 §1 |
| L03a p.15 | Vision transformers: an idea from nlp | lesson 0003 §2 |
| L03a p.16 | From words to image patches | lesson 0003 §5 |
| L03a p.17 | Vision transformer: the big picture | lesson 0003 §2 |
| L03a p.18 | Step 1: image tokenisation | lesson 0003 §2 |
| L03a p.19 | Step 2: patch embeddings and positions | lesson 0003 §2 |
| L03a p.20 | Step 3: the transformer encoder block | lesson 0003 §2 |
| L03a p.21 | Step 4: self-attention | lesson 0003 §2 |
| L03a p.22 | Query, key and value: the intuition | lesson 0003 §2 |
| L03a p.23 | The self-attention algorithm | lesson 0003 §5 |
| L03a p.24 | Self-attention by hand: what is given | lesson 0003 §5 |
| L03a p.25 | Self-attention step 1: token embeddings | lesson 0003 §5 |
| L03a p.26 | Self-attention step 2: queries | lesson 0003 §5 |
| L03a p.27 | Self-attention step 3: keys | lesson 0003 §2 |
| L03a p.28 | Self-attention step 4: values | lesson 0003 §5 |
| L03a p.29 | Self-attention step 5: attention scores | lesson 0003 §5 |
| L03a p.30 | Self-attention step 6: scale the scores | lesson 0003 §2 |
| L03a p.31 | Self-attention step 7: softmax | lesson 0003 §2 |
| L03a p.32 | Self-attention step 8: weighted sum of values | lesson 0003 §2 |
| L03a p.33 | Self-attention: the complete picture | lesson 0003 §2 |
| L03a p.34 | Self-attention on image patches | lesson 0003 §2 |
| L03a p.35 | U-NET: encoder–decoder with skip connections | lesson 0003 §1 |
| L03a p.36 | Upsampling, and U-NETS in this course | lesson 0003 §3 |
| L03a p.37 | U-NETS and diffusion | lesson 0003 §3 |
| L03a p.38 | Quiz: core architectures (1/2) | — |
| L03a p.39 | Quiz: core architectures (2/2) | — |
| L03a p.40 | From architectures to representations | lesson 0003 §3 |
| L03b p.1 | Foundations of representation learning | — |
| L03b p.2 | From classification to recognition | lesson 0003 §3 |
| L03b p.3 | Embedding spaces and feature geometry | lesson 0003 §3 |
| L03b p.4 | Backbones for faces and bodies | lesson 0003 §3 |
| L03b p.5 | Metric learning contrastive and triplet loss · margin-based softmax: sphereface, | — |
| L03b p.6 | Contrastive and triplet loss | lesson 0003 §4 |
| L03b p.7 | Margin-based softmax losses | lesson 0003 §4 |
| L03b p.8 | Margin loss step 1: cross-entropy | lesson 0003 §4 |
| L03b p.9 | Margin loss step 2: the logit as an angle | lesson 0003 §4 |
| L03b p.10 | Margin loss step 3: normalise | lesson 0003 §4 |
| L03b p.11 | Margin loss step 4: scale by s | lesson 0003 §4 |
| L03b p.12 | Margin loss step 5: add a margin | lesson 0003 §4 |
| L03b p.13 | What the margin does to the embedding | lesson 0003 §4 |
| L03b p.14 | Self-supervised and contrastive pretraining | — |
| L03b p.15 | SIMCLR: learning by comparing views | lesson 0003 §5 |
| L03b p.16 | Augmentations decide what "the same" means | lesson 0003 §5 |
| L03b p.17 | MOCO and DINO | lesson 0003 §5 |
| L03b p.18 | CLIP: language–image pretraining | lesson 0003 §5 |
| L03b p.19 | CLIP in practice: zero- shot and uses | lesson 0003 §5 |
| L03b p.20 | What emerges, and why it matters for human data | lesson 0003 §5 |
| L03b p.21 | Key concepts | — |
| L03b p.22 | Five takeaways | lesson 0003 §5 |
| L03b p.23 | Reading list | lesson 0003 §5 |
| L03b p.24 | Next time: lecture 4 | lesson 0003 §5 |

## 4. Lecture 04 · Probabilistic models and VAEs

| Slide | Title | Covered in |
| --- | --- | --- |
| L04 p.1 | Probabilistic models and variational autoencoders | — |
| L04 p.2 | Today's question | — |
| L04 p.3 | Recap of lecture 3 | — |
| L04 p.4 | Learning objectives | — |
| L04 p.5 | Autoencoders autoencoder · denoising autoencoder · why autoencoders cannot | — |
| L04 p.6 | Notation | lesson 0004 §1 |
| L04 p.7 | The autoencoder | lesson 0004 §1 |
| L04 p.8 | Denoising autoencoder | lesson 0004 §1 |
| L04 p.9 | Why an autoencoder cannot generate | lesson 0004 §1 |
| L04 p.10 | VAE: variational autoencoder a distribution per face · generation · maximum likelihood · the | — |
| L04 p.11 | From a fixed code to a distribution: bayes' rule | lesson 0004 §2 |
| L04 p.12 | How the model generates data | lesson 0004 §2 |
| L04 p.13 | Likelihood: how well does θ explain the data? | lesson 0004 §2 |
| L04 p.14 | From product to sum: maximum log-likelihood | lesson 0004 §2 |
| L04 p.15 | Product rule and sum rule | lesson 0004 §2 |
| L04 p.16 | The likelihood of a face is an integral | lesson 0004 §2 |
| L04 p.17 | Which codes explain this face? the posterior | lesson 0004 §2 |
| L04 p.18 | The way out: an encoder guesses the posterior | lesson 0004 §2 |
| L04 p.19 | The VAE as a graphical model | lesson 0004 §2 |
| L04 p.20 | Loss function: ELBO the chain · KL divergence · definition · derivation · loss and lower | — |
| L04 p.21 | How the pieces connect | lesson 0004 §3 |
| L04 p.22 | Kullback-leibler (KL) divergence: how far is a guess from the truth? | lesson 0004 §3 |
| L04 p.23 | Definition: KL divergence | lesson 0004 §3 |
| L04 p.24 | Deriving the ELBO, step by step | lesson 0004 §3 |
| L04 p.25 | Deriving the ELBO, step by step | lesson 0004 §3 |
| L04 p.26 | Deriving the ELBO, step by step | lesson 0004 §3 |
| L04 p.27 | Deriving the ELBO, step by step | lesson 0004 §3 |
| L04 p.28 | Deriving the ELBO, step by step | lesson 0004 §3 |
| L04 p.29 | Deriving the ELBO, step by step | lesson 0004 §3 |
| L04 p.30 | Deriving the ELBO, step by step | lesson 0004 §3 |
| L04 p.31 | The VAE loss and the lower bound | lesson 0004 §3 |
| L04 p.32 | From the ELBO to the VAE, term by term | lesson 0004 §1 |
| L04 p.33 | Maximising the ELBO | lesson 0004 §3 |
| L04 p.34 | Reparameterization trick why sampling blocks gradients · the trick · the gaussian VAE · KL | — |
| L04 p.35 | Analysing the ELBO gradient | lesson 0004 §4 |
| L04 p.36 | The reparameterization trick | lesson 0004 §4 |
| L04 p.37 | The VAE with a gaussian assumption | lesson 0004 §4 |
| L04 p.38 | The KL term in closed form: how KL is implemented? | lesson 0004 §5 |
| L04 p.39 | The VAE in practice architecture · training loop · generation · the latent space · balance | — |
| L04 p.40 | VAE architecture | lesson 0004 §5 |
| L04 p.41 | Training a VAE: the loop | lesson 0004 §5 |
| L04 p.42 | Generation after training | lesson 0004 §2 |
| L04 p.43 | What the KL does to the latent space | lesson 0004 §5 |
| L04 p.44 | Autoencoder vs. VAE | lesson 0004 §1 |
| L04 p.45 | Balance of losses | lesson 0004 §5 |
| L04 p.46 | Quiz: variational autoencoders (1/2) | lesson 0004 §1 |
| L04 p.47 | Quiz: variational autoencoders (2/2) | lesson 0004 §4 |
| L04 p.48 | Exploring the latent space latent space interpolation | — |
| L04 p.49 | Latent space interpolation | lesson 0004 §5 |
| L04 p.50 | VAES today | lesson 0004 §5 |
| L04 p.51 | Putting it all together | lesson 0004 §5 |
| L04 p.52 | Key concepts | lesson 0004 §5 |
| L04 p.53 | Five takeaways | lesson 0004 §1 |
| L04 p.54 | Reading list | lesson 0004 §5 |
| L04 p.55 | Next time: lecture 5 | lesson 0004 §5 |

## 5. Lecture 05 · Generative adversarial networks

| Slide | Title | Covered in |
| --- | --- | --- |
| L05 p.1 | Generative adversarial networks | — |
| L05 p.2 | Today's question | — |
| L05 p.3 | Recap of lecture 4 | lesson 0005 §1 |
| L05 p.4 | Learning objectives | — |
| L05 p.5 | Notation | lesson 0005 §1 |
| L05 p.6 | The adversarial game from VAE to GAN · the GAN at a glance · minimax objective · | — |
| L05 p.7 | From VAE to GAN: learn the loss | lesson 0005 §1 |
| L05 p.8 | The GAN at a glance | lesson 0005 §1 |
| L05 p.9 | The GAN at a glance | lesson 0005 §1 |
| L05 p.10 | The counterfeiter and the police | lesson 0005 §1 |
| L05 p.11 | The minimax objective | lesson 0005 §1 |
| L05 p.12 | What the game optimises | lesson 0005 §1 |
| L05 p.13 | Training: alternate two updates | lesson 0005 §1 |
| L05 p.14 | Watching a GAN learn: a 1-d example | lesson 0005 §2 |
| L05 p.15 | Watching a GAN learn: a 1-d example | lesson 0005 §2 |
| L05 p.16 | The non-saturating generator loss | lesson 0005 §2 |
| L05 p.17 | Training dynamics: mode collapse and instability | lesson 0005 §2 |
| L05 p.18 | Quiz: the adversarial game | lesson 0005 §2 |
| L05 p.19 | Evolution of GAN architectures timeline · dcgan · progressive GAN · STYLEGAN · w and w+ · | — |
| L05 p.20 | From 2014 to 2021: GAN faces at a glance | lesson 0005 §3 |
| L05 p.21 | Dcgan: convolutional GANS that train | lesson 0005 §3 |
| L05 p.22 | Progressive GAN: grow the resolution | lesson 0005 §2 |
| L05 p.23 | STYLEGAN: a style-based generator | lesson 0005 §3 |
| L05 p.24 | Adain: how a style enters a layer | lesson 0005 §3 |
| L05 p.25 | Style mixing: coarse, middle and fine styles | lesson 0005 §3 |
| L05 p.26 | Style mixing: coarse, middle and fine styles | lesson 0005 §5 |
| L05 p.27 | The latent spaces z, w and w+ | lesson 0005 §3 |
| L05 p.28 | Stylegan2: removing the artifacts | lesson 0005 §3 |
| L05 p.29 | Stabilizing GAN training why it is unstable · the xy game · three concepts: gradients, | — |
| L05 p.30 | Why GAN training is unstable | lesson 0005 §2 |
| L05 p.31 | The practitioner's toolbox | lesson 0005 §2 |
| L05 p.32 | Human-centric GAN applications high-fidelity faces · controllable faces · synthetic data for face | — |
| L05 p.33 | High-fidelity face generation | lesson 0005 §4 |
| L05 p.34 | Example: discofacegan: faces guided by a 3D model | lesson 0005 §4 |
| L05 p.35 | Example: gan-control: explicit face control | lesson 0005 §4 |
| L05 p.36 | Example: synthetic faces for face recognition | lesson 0005 §4 |
| L05 p.37 | Example: learning from GAN faces: synface and usynthface | lesson 0005 §4 |
| L05 p.38 | SFACE: a class- conditional GAN | lesson 0005 §3 |
| L05 p.39 | Idnet: a third player for identity | lesson 0005 §3 |
| L05 p.40 | Gan-based synthetic face data at a glance | lesson 0005 §4 |
| L05 p.41 | GAN humans: opportunities and risks | lesson 0005 §4 |
| L05 p.42 | Latent space manipulation latent arithmetic · GAN inversion · interfacegan · the pipeline | — |
| L05 p.43 | Latent arithmetic: a first hint | lesson 0005 §5 |
| L05 p.44 | Editing a real image in three steps | lesson 0005 §5 |
| L05 p.45 | GAN inversion: find the code of a real face | lesson 0005 §5 |
| L05 p.46 | Semantic editing directions: interfacegan | lesson 0005 §5 |
| L05 p.47 | The editing pipeline: invert, move, generate | lesson 0005 §5 |
| L05 p.48 | Exfacegan: identity directions in a GAN | lesson 0005 §5 |
| L05 p.49 | GAN latent space manipulation | — |
| L05 p.50 | GAN latent space manipulation | — |
| L05 p.51 | GAN latent space manipulation | — |
| L05 p.52 | GAN latent space manipulation | — |
| L05 p.53 | GAN latent space manipulation | — |
| L05 p.54 | GAN latent space manipulation | — |
| L05 p.55 | GAN latent space manipulation | — |
| L05 p.56 | GAN latent space manipulation | — |
| L05 p.57 | GAN latent space manipulation | — |
| L05 p.58 | GAN latent space manipulation | — |
| L05 p.59 | VAE vs. GAN | lesson 0005 §1 |
| L05 p.60 | Putting it all together | lesson 0005 §2 |
| L05 p.61 | Key concepts | lesson 0005 §2 |
| L05 p.62 | Five takeaways | lesson 0005 §1 |
| L05 p.63 | Reading list | lesson 0005 §5 |
| L05 p.64 | Next time: lecture 6 | lesson 0005 §5 |

## 6. Lecture 06 · Diffusion models I: idea and applications

| Slide | Title | Covered in |
| --- | --- | --- |
| L06 p.1 | Diffusion models I: idea and applications | — |
| L06 p.2 | Today's question | — |
| L06 p.3 | Recap of lecture 5 | lesson 0006 §1 |
| L06 p.4 | Learning objectives | — |
| L06 p.5 | Notation | lesson 0006 §1 |
| L06 p.6 | The idea of diffusion models the big picture · noising step by step · closed form · reverse process | — |
| L06 p.7 | Diffusion models: the big picture | lesson 0006 §1 |
| L06 p.8 | Three ways to turn noise into data | lesson 0006 §1 |
| L06 p.9 | The idea: destroy, then learn to repair | lesson 0006 §1 |
| L06 p.10 | The forward process, defined | lesson 0006 §1 |
| L06 p.11 | The diffusion process is a markov chain | lesson 0006 §1 |
| L06 p.12 | Forward process: a little noise per step | lesson 0006 §1 |
| L06 p.13 | Why scale, then add noise? | lesson 0006 §1 |
| L06 p.14 | Noising step by step | lesson 0006 §1 |
| L06 p.15 | From many steps to one: two steps | lesson 0006 §1 |
| L06 p.16 | Jump to any step in one go | lesson 0006 §1 |
| L06 p.17 | Reverse process: learn to remove noise | lesson 0006 §2 |
| L06 p.18 | Noising and denoising, side by side | lesson 0006 §1 |
| L06 p.19 | The denoiser: a U-NET that predicts noise | lesson 0006 §2 |
| L06 p.20 | Training: predict the noise | lesson 0006 §2 |
| L06 p.21 | Training step by step | lesson 0006 §2 |
| L06 p.22 | Sampling: from noise to a face | lesson 0006 §2 |
| L06 p.23 | Sampling: coarse to fine | lesson 0006 §2 |
| L06 p.24 | Denoising step by step | lesson 0006 §2 |
| L06 p.25 | Watching diffusion work: a 2-d example | lesson 0006 §2 |
| L06 p.26 | Quiz: diffusion basics | lesson 0006 §2 |
| L06 p.27 | Text-to-image generation conditioning the denoiser · classifier-free guidance · diversity vs. | — |
| L06 p.28 | Conditioning the denoiser | lesson 0006 §3 |
| L06 p.29 | Classifier-free guidance | lesson 0006 §3 |
| L06 p.30 | Classifier-free guidance: the malamute example | lesson 0006 §3 |
| L06 p.31 | Guidance trades diversity for fidelity | lesson 0006 §3 |
| L06 p.32 | Cross-attention: the idea | lesson 0006 §4 |
| L06 p.33 | Text conditioning: cross- attention | lesson 0006 §4 |
| L06 p.34 | Cross-attention step by step | lesson 0006 §4 |
| L06 p.35 | Text-to-image samples | lesson 0006 §3 |
| L06 p.36 | Quiz: guidance | lesson 0006 §3 |
| L06 p.37 | Latent diffusion diffuse in a compressed latent · the architecture · perceptual vs. | lesson 0006 §5 |
| L06 p.38 | Latent diffusion: diffuse in a compressed latent | lesson 0006 §5 |
| L06 p.39 | Latent diffusion: the architecture | lesson 0006 §5 |
| L06 p.40 | Why latent: perceptual vs. semantic compression | lesson 0006 §2 |
| L06 p.41 | Identity-conditioned diffusion for face recognition | — |
| L06 p.42 | Why text is not enough for identity | lesson 0006 §5 |
| L06 p.43 | Idiff-face: synthetic identities for fr | lesson 0006 §5 |
| L06 p.44 | Idiff-face: pipeline and samples | lesson 0006 §5 |
| L06 p.45 | Quiz: identity control | lesson 0006 §5 |
| L06 p.46 | Putting it all together | — |
| L06 p.47 | Key concepts | — |
| L06 p.48 | Five takeaways | lesson 0006 §5 |
| L06 p.49 | Reading list | lesson 0006 §5 |
| L06 p.50 | Next time: lecture 7 | lesson 0006 §5 |
