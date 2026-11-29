---
kind: page
section: Lectures
course: HCSD
lecture: 02
topic: Neural network preliminaries
title: Lecture 02 — Neural network preliminaries
subtitle: The deck in slide order: every keyword where the slides introduce it, with its page.
win: You can explain the 39 keywords, run a forward pass and a backprop step by hand, compare SGD, momentum, RMSProp and Adam, and say why convolutions, skip connections, dropout and normalisation make deep networks trainable.
out: lectures/02-neural-network-preliminaries.html
---

## 1. Neurons, layers and losses

### 1.1 The learning problem (L02 p.6)

**the learning problem** (min L(y, x, W, b)): “Machine learning: algorithms infer from data how to perform a task, without being explicitly programmed for it (A. Samuel, 1959).” Minimise a loss <code>L</code> over the weights <code>W</code> and biases <code>b</code> subject to <code>y = F(x, W, b)</code>. <strong>Supervised</strong>: data with labels (classification, regression, structured output). <strong>Unsupervised</strong>: only data (clustering, dimensionality reduction, generative modelling). <span class="cite">L02 p.6</span>

*Why it matters:* Generative modelling is the unsupervised case: learn <code>p(x)</code> itself (lectures 4–6).

### 1.2 The artificial neuron (L02 p.7)

```figure
The artificial neuron: y = σ(wᵀx + b) [[p.7]]
flowchart LR
  X1["x₁"] -->|w₁| S["Σ wᵢxᵢ + b"]
  X2["x₂"] -->|w₂| S
  XN["xₙ"] -->|wₙ| S
  S --> A["activation σ"] --> Y["y"]
```

**artificial neuron** (perceptron): <code>y = σ(wᵀx + b)</code>: weighted sum, plus bias, then an activation. Perceptron (Rosenblatt, 1958): step activation, linear decision boundary. One neuron = one straight line (hyperplane), a linear classifier. It solves OR (<code>w₁ = w₂ = 1, b = −0.5</code>) and AND (<code>b = −1.5</code>). <span class="cite">L02 pp.7–8</span>

*Why it matters:* Every layer in every network of this course is built from this unit.

### 1.3 Xor: why a linear model cannot solve it (L02 p.9)

**XOR and the hidden layer** (Minsky &amp; Papert 1969): One neuron cannot solve XOR: no straight line separates the classes (proof by contradiction on the four rows). More <em>linear</em> layers do not help: <code>W₂(W₁x + b₁) + b₂ = W′x + b′</code> is still linear. Remedy: a hidden layer with non-linear activations makes the problem linearly separable. <span class="cite">L02 pp.9–10</span>

*Why it matters:* This is the reason for non-linear activations. Classic exam question.

### 1.4 Activation functions (L02 p.11)

**activation functions**: Sigmoid (0, 1): binary output, gates. tanh (−1, 1): RNNs, GAN generator. ReLU <code>max(0, z)</code>: CNNs, ResNets. Leaky ReLU: GAN discriminators. ELU: deep CNNs. GELU: Transformers (ViT, BERT). SiLU / Swish <code>z·σ(z)</code>: diffusion U-Nets. Softmax: a whole vector, sums to 1; classification output, attention. <span class="cite">L02 p.11</span>

*Why it matters:* Know range and typical use. Later lectures reuse them: ReLU variants in GANs, SiLU in diffusion.

### 1.5 Multilayer perceptrons (L02 p.12)

```figure
A multilayer perceptron [[p.12]]
flowchart LR
  X["x"] --> H1["h₁ = σ(W₁x + b₁)"] --> H2["h₂ = σ(W₂h₁ + b₂)"] --> Y["ŷ = W₃h₂ + b₃"]
```

**multilayer perceptron** (universal approximation): Fully connected layers: <code>h₁ = σ(W₁x + b₁)</code>, <code>h₂ = σ(W₂h₁ + b₂)</code>, <code>ŷ = W₃h₂ + b₃</code>. Universal approximation: one hidden layer can approximate any continuous function given enough units. In practice deeper networks reach the same accuracy with far fewer parameters. “Universal approximation guarantees existence, not trainability.” <span class="cite">L02 pp.12–13</span>

*Why it matters:* The last layer is often linear, only to reach the output dimension. Depth <code>L</code> counts layers with weights; deep = at least two hidden layers.

### 1.6 Notation: a network as a composition of layers (L02 p.13)

**parameter count** (weights + biases): For widths <code>n₀, …, n<sub>L</sub></code>: <code>n₀n₁ + … + n<sub>L−1</sub>n<sub>L</sub></code> weights plus <code>n₁ + … + n<sub>L</sub></code> biases. 3–5–5–5–1: 70 + 16 = 86. 784–256–10: 203,530. One dense 784–784 layer: 615,440. <span class="cite">L02 p.13</span>

*Why it matters:* “Every parameter is one optimisation variable”: this is why images are not fed to dense layers.

### 1.7 Worked example: a forward pass (L02 p.14)

**forward pass** (worked example): Compute layer by layer: pre-activations <code>z = W₁x + b₁</code>, activation <code>h = ReLU(z)</code>, output <code>ŷ = w₂ᵀh + b₂</code>. Slide example with <code>x = (1, 2)</code>: <code>z = (−1.5, 1.0, 1.0)</code>, <code>h = (0, 1, 1)</code>, <code>ŷ = 1·0 − 1·1 + 2·1 + 0.5 = 1.5</code>. <span class="cite">L02 pp.14–15</span>

*Why it matters:* Be able to do this on paper in the exam.

### 1.8 Forward pass and loss functions (L02 p.16)

**loss functions** (MSE · BCE · CE): Regression: linear output, <code>MSE = 1/N Σ (y − ŷ)²</code> (age from a face). Binary classification: sigmoid output, <code>BCE = −&#91;y log ŷ + (1−y) log(1−ŷ)&#93;</code> (real vs deepfake). Multi-class: softmax output, <code>CE = −Σ y<sub>k</sub> log ŷ<sub>k</sub></code> (identity classification). Training minimises the average loss over the training set, the <strong>empirical risk</strong>. <span class="cite">L02 p.16</span>

*Why it matters:* The loss defines what “good” means. What changes from lecture to lecture is mostly the loss <span class="cite">p.71</span>.

### 1.9 Softmax and cross- entropy (L02 p.17)

**softmax and cross-entropy**: Softmax: exponentiate every score, add them up, divide: probabilities in (0, 1) summing to 1. Cross-entropy: take the predicted probability of the true class <code>c</code>, take the log, change the sign: <code>L = −log ŷ<sub>c</sub></code>. Close to 1 → loss ≈ 0; close to 0 → large loss. Example <code>z = (2.0, 1.0, 0.1)</code> → <code>(0.659, 0.242, 0.099)</code>; true class 1: CE = 0.417; true class 3: CE = 2.317. The gradient w.r.t. the logits is <code>ŷ − y</code>. <span class="cite">L02 pp.17–18</span>

*Why it matters:* “Simple, well-scaled, and the reason softmax + CE is the default for classification.”

## 2. Backpropagation and optimisers

### 2.1 The problem we are trying to solve (L02 p.20)

**expected vs empirical risk**: Given data <code>D = {(x<sub>i</sub>, y<sub>i</sub>)}</code> and a network <code>f<sub>θ</sub></code> with <code>P ≈ 10⁵–10⁹</code> parameters. What we want: expected risk <code>R(θ) = E&#91;ℓ(f<sub>θ</sub>(x), y)&#93;</code> under the unknown <code>p<sub>data</sub></code>. What we can compute: empirical risk <code>L(θ) = 1/N Σ ℓ(f<sub>θ</sub>(x<sub>i</sub>), y<sub>i</sub>) + λΩ(θ)</code>. <span class="cite">L02 p.20</span>

*Why it matters:* The gap between the two is the generalisation problem of section 4. Four steps: minimise <code>L</code>, get the gradient (backprop), update rule (GD, SGD, momentum, Adam), step size (learning rate).

### 2.2 The chain rule, step by step (L02 p.21)

**chain rule**: <code>d/dx f(g(x)) = f′(g(x))·g′(x)</code>. Slide example <code>x = 3, t = 4, w = 2</code>: <code>u = wx − t = 2</code>, <code>L = u² = 4</code>, <code>dL/dw = (dL/du)(du/dw) = 4·3 = 12</code>. Several paths: contributions add (<code>f = xy + x ⇒ ∂f/∂x = y + 1</code>). <span class="cite">L02 p.21</span>

*Why it matters:* Each node needs only its local derivative; the rest arrives from upstream.

### 2.3 Backpropagation (L02 p.22)

**backpropagation** (loss.backward()): Forward: compute and store values. Backward: multiply local derivatives (chain rule) from the loss back to every weight. Local derivatives: sigmoid <code>σ′ = σ(1−σ) ≤ 0.25</code>; ReLU <code>1 if z &gt; 0 else 0</code>; tanh <code>1 − tanh²</code>. The gradient for millions of parameters costs about one extra forward pass. <span class="cite">L02 p.22</span>

*Why it matters:* Backprop only <em>computes</em> gradients. The optimiser (SGD, Adam …) then uses them to update the weights <span class="cite">p.41</span>.

### 2.4 Worked example: backpropagation by hand (L02 p.23)

**backprop by hand** (x=2, w=0.5, b=−1): <code>z = wx + b = 0</code>, <code>a = σ(z) = 0.5</code>, <code>L = ½(a − y)² = 0.125</code> with <code>y = 1</code>. Backward: <code>∂L/∂a = a − y = −0.5</code>, <code>σ′(z) = 0.25</code>, <code>∂L/∂z = −0.125</code>, <code>∂L/∂w = −0.125·x = −0.25</code>, <code>∂L/∂b = −0.125</code>. Update with <code>η = 0.1</code>: <code>w = 0.525</code>, <code>b = −0.9875</code>. <span class="cite">L02 p.23</span>

*Why it matters:* Both parameters move the output towards <code>y = 1</code>. PyTorch autograd gives the same −0.25 and −0.125 <span class="cite">p.24</span>.

### 2.5 Vanishing and exploding gradients (L02 p.25)

**vanishing and exploding gradients**: Sigmoid: <code>σ′(z) ≤ 0.25</code>, so 10 layers can shrink the gradient by about <code>10⁻⁶</code>. Symptoms: early layers stop learning (vanishing) or the loss becomes NaN (exploding). Remedies: ReLU, initialisation, normalisation, residual connections, gradient clipping. <span class="cite">L02 p.25</span>

*Why it matters:* This one problem motivates ReLU, He initialisation, batch norm and skip connections in sections 3–5.

### 2.6 Gradient descent: the idea (L02 p.26)

**gradient descent** (w ← w − η ∂L/∂w): Start with random weights near 0, compute the loss, step against the gradient, repeat until the loss stops decreasing. For <code>L(θ) = (θ−3)²</code>, <code>θ₀ = 0</code>, <code>η = 0.1</code>: <code>θ = 0.6, 1.08, 1.464 …</code>; the distance to the minimum shrinks by 0.8 each step. <code>η = 1</code> oscillates 0 ↔ 6; <code>η = 1.1</code> diverges. <span class="cite">L02 pp.26–27</span>

*Why it matters:* Step size is the one number you must get right: see learning rate below.

### 2.7 Stochastic and mini- batch gradient descent (L02 p.28)

**mini-batch SGD** (epoch): Use <code>B</code> random examples per step: <code>g<sub>B</sub> = 1/B Σ ∇ℓ<sub>i</sub></code>. Right on average but noisy; the smaller <code>B</code>, the noisier. Batch GD: cost per step <code>N</code>, no noise, rarely used. SGD <code>B = 1</code>: poor GPU parallelism. Mini-batch: moderate cost, standard. <strong>1 epoch = N/B iterations</strong>; <code>N ≈ 500,000, B = 512</code> → ≈ 977 updates. <span class="cite">L02 p.28</span>

*Why it matters:* Mini-batch SGD is “the standard way to train networks”.

### 2.8 One training iteration, end to end (L02 p.29)

```figure
One training iteration, end to end [[p.29]]
flowchart LR
  A["1: sample a mini-batch"] --> B["2: forward ŷ = f_θ(x)"] --> C["3: loss"] --> D["4: zero_grad()"] --> E["5: backward(): fills p.grad"] --> F["6: step(): θ ← θ − η∇L"]
  F --> A
```

**one training iteration** (6 steps): 1 sample a mini-batch · 2 forward <code>ŷ = f<sub>θ</sub>(x)</code> · 3 loss · 4 <code>zero&#95;grad()</code> · 5 <code>backward()</code> (fills <code>p.grad</code>) · 6 <code>step()</code> (<code>θ ← θ − η∇L</code>). Backprop computes the direction; the optimiser decides the step. SGD → Adam changes only step 6. <span class="cite">L02 p.29</span>

*Why it matters:* Pitfalls: gradients accumulate, so call <code>zero&#95;grad()</code> every step; wrap evaluation in <code>torch.no&#95;grad()</code> <span class="cite">p.24</span>.

### 2.9 Momentum (L02 p.30)

**momentum** (direction): <code>v ← βv + ∇L</code>, <code>θ ← θ − ηv</code>. A heavy ball keeps its speed: pushes in one direction add up, zig-zags are reduced. <code>β = 0.9</code> averages over about 10 steps. In a ravine plain SGD oscillates across and crawls along; momentum cancels the oscillation and builds speed along the valley. <span class="cite">L02 pp.30–31</span>

*Why it matters:* Common for ResNets and face-recognition backbones. Memory trick: momentum = direction.

### 2.10 Adaptive optimisers: rmsprop and ADAM (L02 p.32)

**RMSProp** (step size): <code>s ← ρs + (1 − ρ)g²</code>, <code>θ ← θ − ηg/(√s + ε)</code>. Adapts each parameter's step to the recent size of its gradients, so the step no longer depends on the gradient's scale. Typical use: RNNs, reinforcement learning. <span class="cite">L02 pp.32, 35, 37</span>

*Why it matters:* Memory trick: RMSProp = step size.

**Adam** (momentum + RMSProp): <code>m ← β₁m + (1−β₁)g</code>, <code>v ← β₂v + (1−β₂)g²</code>, bias correction <code>m̂ = m/(1−β₁ᵗ)</code>, <code>v̂ = v/(1−β₂ᵗ)</code>, <code>θ ← θ − η m̂/(√v̂ + ε)</code>. Defaults <code>β₁ = 0.9, β₂ = 0.999, ε = 10⁻⁸</code>. Consistent gradients of any size give steps ≈ <code>η</code>; noisy directions shrink the step about 20×. Needs 2× params extra memory. <span class="cite">L02 pp.32–33, 37</span>

*Why it matters:* One learning rate works for layers with very different gradient scales. Bias correction makes the first step exact. AdamW = Adam + decoupled weight decay (Transformers, diffusion).

### 2.11 Optimisers by hand: SGD and momentum – home exercises (L02 p.34)

**optimisers by hand** (after 3 steps): Same problem <code>L(θ) = (θ−3)²</code>, <code>θ₀ = 0</code>, <code>η = 0.1</code>: SGD <code>θ₃ = 1.46</code>; momentum (<code>β = 0.9</code>) <code>θ₃ = 2.81</code>, then overshoots (<code>θ₅ ≈ 4.7</code>) and settles at 3; RMSProp <code>θ₃ = 0.71</code>; Adam <code>θ₃ = 0.30</code> (every step ≈ <code>η</code>). <span class="cite">L02 pp.34–35</span>

*Why it matters:* “Momentum decides where to go, RMSProp decides how far, Adam does both.” <span class="cite">p.36</span>

### 2.12 Choosing the learning rate (L02 p.38)

**learning rate and schedules** (η): Too small: steady but slow. Too large: overshoots, oscillates, diverges to NaN. LR range test: increase <code>η</code> step by step and pick a value just below where the loss blows up. Schedules: step decay, cosine, warmup + cosine. Linear scaling rule: multiply the batch size by <code>k</code>, multiply the learning rate by <code>k</code>, and warm up gradually. <span class="cite">L02 pp.38–39</span>

*Why it matters:* Quiz answer: loss NaN with Adam at <code>η = 0.1</code> → lower <code>η</code> (≈ 10⁻³) and add warmup <span class="cite">p.42</span>.

## 3. Core architectures for vision

### 3.1 Convolution (L02 p.44)

**convolution** (local + shared): Local connectivity and weight sharing give few parameters and translation equivariance. Output size <code>(W − K + 2P)/S + 1</code> with input <code>W</code>, kernel <code>K</code>, padding <code>P</code>, stride <code>S</code>. 64 filters of 3×3×3 = 1,728 weights, versus about 150 M for a dense layer on a 224×224×3 image. <span class="cite">L02 p.44</span>

*Why it matters:* The reason convolutions, not dense layers, process images.

### 3.2 Padding, stride and channels (L02 p.45)

**padding, stride, channels**: Padding <code>p</code>: zeros around the input. Stride <code>s</code>: step of the kernel (7×7 input, 3×3 kernel, <code>s = 2</code> → 3×3 output). A kernel spans all <code>C<sub>in</sub></code> input channels (<code>m × m × C<sub>in</sub></code>); <code>M</code> filters give <code>M</code> output channels. An RGB 6×6×3 input with a 3×3×3 kernel gives one 4×4 map. <span class="cite">L02 p.45</span>

*Why it matters:* Weights per conv layer: <code>C<sub>in</sub>·K²·M</code> (without biases).

### 3.3 Pooling (L02 p.47)

**pooling**: Max pooling 2×2 takes the largest value in each window; average pooling takes the mean (it blurs). Pooling halves the resolution and adds robustness to small shifts. Pooling layers have no learnable parameters. <span class="cite">L02 p.47</span>

*Why it matters:* The U-Net encoder uses it to go down in resolution <span class="cite">p.52</span>.

### 3.4 From alexnet to resnet (L02 p.48)

**from AlexNet to ResNet** (ILSVRC): Top-5 error: AlexNet 15.3 % (2012), VGG-16/19 7.3 % and GoogLeNet 6.7 % (2014), ResNet 3.6 % (2015). Trends: deeper (8 → 16–19 → 152 layers), smaller filters (11×11 → stacks of 3×3), easier to optimise (ReLU, batch norm, skip connections). <span class="cite">L02 p.48</span>

*Why it matters:* A short history for dates and trends. AlexNet’s first layer learns edges, colours and frequencies <span class="cite">p.44</span>.

### 3.5 Residual networks (L02 p.49)

```figure
Residual block: y = F(x) + x [[p.49]]
flowchart LR
  X["x"] --> F["weight layers F(x)"] --> P(("+")) --> Y["y"]
  X -->|"identity shortcut"| P
```

**residual network** (skip connection): Residual block <code>y = F(x) + x</code>. Plain deeper networks have higher training and test error: <strong>degradation, not overfitting</strong>, because they are harder to optimise. Fix: learn a residual <code>F(x)</code>; the identity shortcut makes the identity easy and lets gradients flow. Gradient: <code>∂y/∂x = ∂F/∂x + 1</code>, so each factor is <code>I + ∂a/∂y</code>, near 1: no vanishing gradient; exploding is still possible. <span class="cite">L02 pp.49–50, 55</span>

*Why it matters:* Used in Transformers, diffusion U-Nets and face-recognition backbones.

### 3.6 Resnet in detail: depth and bottlenecks (L02 p.51)

**bottleneck block** (ResNet depth): 1×1 reduce → 3×3 → 1×1 expand keeps deep networks affordable. Parameters: ResNet-18 11.7 M, ResNet-34 21.8 M, ResNet-50 25.6 M, ResNet-101 44.5 M, ResNet-152 60.2 M. ResNet-50/100 variants are common face-recognition backbones. <span class="cite">L02 p.51</span>

*Why it matters:* These backbones come back in lecture 3.

### 3.7 U-NET: encoder–decoder with skip connections (L02 p.52)

```figure
U-Net: encoder–decoder with skip connections [[p.52]]
flowchart LR
  E1["enc: 64 ch"] -->|pool| E2["enc: 128"] -->|pool| E3["… 1024 ch, lowest resolution"]
  E3 -->|"up-conv"| D2["dec: 128"] -->|"up-conv"| D1["dec: 64"] --> O["1×1 conv: one prediction per pixel"]
  E2 -.->|"skip: concatenate"| D2
  E1 -.->|"skip: concatenate"| D1
```

**U-Net** (encoder–decoder + skips): Encoder (contracting): conv, conv, pool; channels double (64 → 1024), resolution halves, captures context. Decoder (expanding): up-convolutions halve channels and double resolution. <strong>Skip connections</strong> concatenate encoder features with the decoder, restoring detail lost by pooling. Output: a 1×1 conv gives one prediction per pixel: segmentation, or the noise in a diffusion model. <span class="cite">L02 p.52</span>

*Why it matters:* Backbone of image-to-image and diffusion models; Stable Diffusion uses a latent-space U-Net with cross-attention to text <span class="cite">p.53</span>.

### 3.8 Upsampling, and U-NETS in this course (L02 p.53)

**transposed convolution** (upsampling): Each input pixel paints a learned kernel into a larger output: <code>out = (n − 1)s − 2p + m</code>, e.g. <code>(2 − 1)·2 + 2 = 4</code>. Alternative: nearest-neighbour upsampling + convolution avoids checkerboard artefacts (Odena et al.). <span class="cite">L02 p.53</span>

*Why it matters:* It is how decoders (U-Net, VAE, GAN generators) grow the image back.

## 4. Regularisation and generalisation

### 4.1 Over- and underfitting (L02 p.57)

**overfitting and underfitting** (bias and variance): <code>E&#91;(y − f̂)²&#93; = Bias² + Variance + σ²</code>. <strong>Underfitting</strong>: high train and validation error (high bias): bigger model, train longer. <strong>Overfitting</strong>: low train, high validation error (high variance): regularise, add data. Early stopping: stop where the validation loss is lowest. Polynomial fit: degree 9 has train RMSE 0.00 but test RMSE 0.57; degree 3 is the good fit (0.35 / 0.34). <span class="cite">L02 pp.57–58</span>

*Why it matters:* “More data is the strongest regulariser: one reason for synthetic data.” A growing train–validation gap means overfitting <span class="cite">p.62</span>.

### 4.2 Example: polynomial fitting (L02 p.58)

**weight decay** (L2 penalty): <code>L<sub>λ</sub>(θ) = L(θ) + λ‖θ‖²</code> pushes most coefficients towards zero. Choose <code>λ</code> (and model size) on validation data. AdamW uses <em>decoupled</em> weight decay. <span class="cite">L02 pp.58, 37</span>

*Why it matters:* A penalty instead of choosing the polynomial degree by hand.

### 4.3 Data splits and leakage (L02 p.59)

**data splits and leakage** (identity-disjoint): Training (e.g. 70 %) fits the parameters; validation (15 %) tunes and early-stops; test (15 %) is reported once. 1 <strong>Identity-disjoint splits</strong>: the same person never appears in both training and test, otherwise accuracy is inflated. 2 No tuning on the test set. 3 Per-group evaluation, with enough test samples per demographic group. Small dataset: k-fold cross-validation, still identity-disjoint. <span class="cite">L02 p.59</span>

*Why it matters:* Typical exam trap for human data. The same rule applies to subjects in gait and behaviour data (lectures 10–11).

### 4.4 Dropout (L02 p.60)

**dropout**: Training: randomly drop each unit, a new mask for every mini-batch. Test: use all units; inverted dropout rescales during training so nothing changes. Why it works: no unit can rely on another; an implicit ensemble of thinned networks. In practice <code>nn.Dropout(p)</code>, <code>p</code> = drop rate (e.g. 0.5 in dense layers); <code>model.eval()</code> switches it off. <span class="cite">L02 p.60</span>

*Why it matters:* One of the four regularisers the quiz names: more data, augmentation, dropout, weight decay.

### 4.5 Augmentation and label tricks for human data (L02 p.61)

**augmentation for human data**: Flip (swap left/right landmark labels), random crop/scale (keep faces aligned), colour jitter (strong hue shifts can alter apparent skin tone), blur/noise/JPEG (match deployment cameras), random erasing (simulates masks, glasses), mixup (“a blend of two people is not an identity”), label smoothing (soft targets, e.g. 0.9 / 0.1). Rule: only use transformations that preserve the label you care about, and check their effect on every demographic group. <span class="cite">L02 p.61</span>

*Why it matters:* Connects back to lecture 1: augmentation is the first semi-synthetic stage <span class="cite">L01 p.11</span>.

## 5. Training practicalities

### 5.1 Weight initialisation (L02 p.64)

**weight initialisation** (Xavier · He): All-zero (constant) weights: every unit gets the same gradient, symmetry is never broken (biases may start at 0). Random but badly scaled: std 0.01 → gradients vanish with depth, std 0.2 → they explode or saturate. <strong>Xavier</strong> (tanh): <code>Var(w) = 2/(n<sub>in</sub> + n<sub>out</sub>)</code>. <strong>He</strong> (ReLU): <code>Var(w) = 2/n<sub>in</sub></code>. In a 30-layer ReLU net, He converges and Xavier stalls. <span class="cite">L02 p.64</span>

*Why it matters:* Good initialisation breaks symmetry and keeps activations and gradients from becoming too large or too small.

### 5.2 Batch normalisation (L02 p.65)

**batch normalisation**: Per channel over a mini-batch: <code>x̂ = (x − μ<sub>B</sub>)/√(σ²<sub>B</sub> + ε)</code>, <code>y = γx̂ + β</code> with learned <code>γ, β</code>. Effect: higher learning rates, faster and more stable training. Train vs test: batch statistics in training, running averages at test time: call <code>model.eval()</code>. <span class="cite">L02 p.65</span>

*Why it matters:* Quiz answer: after <code>eval()</code> a prediction does not depend on the other images in the batch <span class="cite">p.70</span>.

### 5.3 Normalisation layers (L02 p.66)

**normalisation variants** (BN · LN · IN · GN): Batch norm: averages over batch and space, per channel; CNNs with large batches. Layer norm: all channels of one example; Transformers. Instance / group norm: one channel (or channel group) of one example; style transfer, AdaIN in StyleGAN, small batches. <span class="cite">L02 p.66</span>

*Why it matters:* Which statistic is averaged over is the whole difference.

### 5.4 Reading loss curves (L02 p.67)

**reading loss curves and a training recipe**: Healthy: smooth decrease, then a plateau. LR too high: noisy, spiky, maybe NaN. LR too low: barely moving. Stuck at <code>ln 10</code>: uniform guessing, look for a bug. First diagnostic: <strong>overfit one small batch</strong>; if the loss does not go to ≈ 0 there is a bug. Recipe: 1 look at the data · 2 start simple (known architecture, AdamW, ≈ 3·10⁻⁴) · 3 overfit one batch · 4 add regularisation · 5 tune and schedule · 6 log everything. <span class="cite">L02 pp.67–68</span>

*Why it matters:* Use it as a checklist in the exercise notebooks.

## 6. Numbers to memorise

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

## 7. Exercises

Answer before you open the lesson; bring your answers to the chat.

```exam
[easy] <strong>Explain.</strong> Why can a single neuron not solve XOR, and how does a hidden layer fix it <span class="cite">L02 pp.9–10</span>?
[easy] <strong>List.</strong> Name five activation functions with their range and one typical use each <span class="cite">L02 p.11</span>.
[hard] <strong>Discuss.</strong> Augmentation and label tricks for human data: for flip, colour jitter, mixup and random erasing say what each does and its caveat. State the rule of thumb and how to check demographic effects <span class="cite">L02 p.61</span>.
[hard] <strong>Analyse.</strong> The bias–variance decomposition and the polynomial fits <code>r = 0, 1, 3, 9</code>: diagnose each, name remedies for under- and overfitting, and explain the roles of weight decay, early stopping and validation data <span class="cite">L02 pp.57–59</span>.
```

## 8. Quick check

```mcq
Q: [easy] What does a single artificial neuron compute?
- σ(wᵀx + b): a weighted sum plus bias, then an activation
- max(x₁, …, x<sub>n</sub>): the largest of its inputs
- Wx without any bias or activation
A: 1
Why: Weighted sum, bias, activation <span class="cite">L02 p.7</span>.

Q: [hard] Why can two stacked linear layers without an activation not solve XOR?
- Two layers have too few weights for four points
- Their composition W₂(W₁x + b₁) + b₂ is again a linear map
- Linear layers cannot have biases
A: 2
Why: The composition is <code>W′x + b′</code>, still one straight line <span class="cite">L02 p.9</span>. A non-linear activation is needed <span class="cite">p.10</span>.

Q: [easy] Binary classification, e.g. real versus deepfake: which output layer and loss does the lecture pair?
- Softmax output with the MSE loss
- Linear output with the cross-entropy loss
- Sigmoid output with the BCE loss
A: 3
Why: Binary classification: sigmoid and BCE. Regression: linear and MSE. Multi-class: softmax and CE <span class="cite">L02 p.16</span>.
```

## 9. Further reading

Slides: lecture 02. Lesson <a href="../lessons/0002-l02-neural-network-preliminaries-keywords.html">0002</a> · cheat sheet <a href="../cheat-sheets/l02-neural-networks.html">L02</a>.
