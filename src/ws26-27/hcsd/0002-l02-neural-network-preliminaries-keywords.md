---
kind: lesson
course: HCSD
lecture: 02
topic: Neural network preliminaries
deck: L02
lesson: 0002
title: Neural network preliminaries, in 39 keywords
page_title: 0002 · Neural network preliminaries in keywords
subtitle: Every recogniser and every generator in this course is a deep neural network. This lecture is the shared toolbox.
win: You can explain the 39 keywords, run a forward pass and a backprop step by hand, compare SGD, momentum, RMSProp and Adam, and say why convolutions, skip connections, dropout and normalisation make deep networks trainable. About 60 minutes.
cheat: l02-neural-networks.html
slides: ../../slides/HCSD_Lecture02_Neural_Network_Preliminaries.pdf
prev: 0001-l01-synthetic-human-data-keywords.html
prev_title: 0001 · Why synthetic human data
footer: <p>Something unclear? Ask me in chat. Say “I don't get X” and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0003-l03-representation-learning-keywords.html">0003 · Representation learning</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
progress: yes
bank: 20
---

## 1 · Neurons, layers and losses

```keywords
learning | the learning problem | min L(y, x, W, b) | “Machine learning: algorithms infer from data how to perform a task, without being explicitly programmed for it (A. Samuel, 1959).” Minimise a loss <code>L</code> over the weights <code>W</code> and biases <code>b</code> subject to <code>y = F(x, W, b)</code>. <strong>Supervised</strong>: data with labels (classification, regression, structured output). <strong>Unsupervised</strong>: only data (clustering, dimensionality reduction, generative modelling). <span class="cite">L02 p.6</span> | Generative modelling is the unsupervised case: learn <code>p(x)</code> itself (lectures 4–6).
neuron | artificial neuron | perceptron | <code>y = σ(wᵀx + b)</code>: weighted sum, plus bias, then an activation. Perceptron (Rosenblatt, 1958): step activation, linear decision boundary. One neuron = one straight line (hyperplane), a linear classifier. It solves OR (<code>w₁ = w₂ = 1, b = −0.5</code>) and AND (<code>b = −1.5</code>). <span class="cite">L02 pp.7–8</span> | Every layer in every network of this course is built from this unit.
xor | XOR and the hidden layer | Minsky &amp; Papert 1969 | One neuron cannot solve XOR: no straight line separates the classes (proof by contradiction on the four rows). More <em>linear</em> layers do not help: <code>W₂(W₁x + b₁) + b₂ = W′x + b′</code> is still linear. Remedy: a hidden layer with non-linear activations makes the problem linearly separable. <span class="cite">L02 pp.9–10</span> | This is the reason for non-linear activations. Classic exam question.
activation | activation functions |  | Sigmoid (0, 1): binary output, gates. tanh (−1, 1): RNNs, GAN generator. ReLU <code>max(0, z)</code>: CNNs, ResNets. Leaky ReLU: GAN discriminators. ELU: deep CNNs. GELU: Transformers (ViT, BERT). SiLU / Swish <code>z·σ(z)</code>: diffusion U-Nets. Softmax: a whole vector, sums to 1; classification output, attention. <span class="cite">L02 p.11</span> | Know range and typical use. Later lectures reuse them: ReLU variants in GANs, SiLU in diffusion.
mlp | multilayer perceptron | universal approximation | Fully connected layers: <code>h₁ = σ(W₁x + b₁)</code>, <code>h₂ = σ(W₂h₁ + b₂)</code>, <code>ŷ = W₃h₂ + b₃</code>. Universal approximation: one hidden layer can approximate any continuous function given enough units. In practice deeper networks reach the same accuracy with far fewer parameters. “Universal approximation guarantees existence, not trainability.” <span class="cite">L02 pp.12–13</span> | The last layer is often linear, only to reach the output dimension. Depth <code>L</code> counts layers with weights; deep = at least two hidden layers.
params | parameter count | weights + biases | For widths <code>n₀, …, n<sub>L</sub></code>: <code>n₀n₁ + … + n<sub>L−1</sub>n<sub>L</sub></code> weights plus <code>n₁ + … + n<sub>L</sub></code> biases. 3–5–5–5–1: 70 + 16 = 86. 784–256–10: 203,530. One dense 784–784 layer: 615,440. <span class="cite">L02 p.13</span> | “Every parameter is one optimisation variable”: this is why images are not fed to dense layers.
forward | forward pass | worked example | Compute layer by layer: pre-activations <code>z = W₁x + b₁</code>, activation <code>h = ReLU(z)</code>, output <code>ŷ = w₂ᵀh + b₂</code>. Slide example with <code>x = (1, 2)</code>: <code>z = (−1.5, 1.0, 1.0)</code>, <code>h = (0, 1, 1)</code>, <code>ŷ = 1·0 − 1·1 + 2·1 + 0.5 = 1.5</code>. <span class="cite">L02 pp.14–15</span> | Be able to do this on paper in the exam.
loss | loss functions | MSE · BCE · CE | Regression: linear output, <code>MSE = 1/N Σ (y − ŷ)²</code> (age from a face). Binary classification: sigmoid output, <code>BCE = −&#91;y log ŷ + (1−y) log(1−ŷ)&#93;</code> (real vs deepfake). Multi-class: softmax output, <code>CE = −Σ y<sub>k</sub> log ŷ<sub>k</sub></code> (identity classification). Training minimises the average loss over the training set, the <strong>empirical risk</strong>. <span class="cite">L02 p.16</span> | The loss defines what “good” means. What changes from lecture to lecture is mostly the loss <span class="cite">p.71</span>.
softmax | softmax and cross-entropy |  | Softmax: exponentiate every score, add them up, divide: probabilities in (0, 1) summing to 1. Cross-entropy: take the predicted probability of the true class <code>c</code>, take the log, change the sign: <code>L = −log ŷ<sub>c</sub></code>. Close to 1 → loss ≈ 0; close to 0 → large loss. Example <code>z = (2.0, 1.0, 0.1)</code> → <code>(0.659, 0.242, 0.099)</code>; true class 1: CE = 0.417; true class 3: CE = 2.317. The gradient w.r.t. the logits is <code>ŷ − y</code>. <span class="cite">L02 pp.17–18</span> | “Simple, well-scaled, and the reason softmax + CE is the default for classification.”
```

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

Q: [hard] One hidden layer can approximate any continuous function. Why are deeper networks still preferred?
- A single hidden layer cannot represent any non-linear function
- The theorem holds only for networks without an activation function
- Existence is guaranteed, not trainability; shallow nets may need exponentially many units
A: 3
Why: Universal approximation guarantees existence, not trainability; in practice deeper networks reach the same accuracy with far fewer parameters <span class="cite">L02 pp.12–13</span>.
```

## 2 · Backpropagation and optimisers

```keywords
risk | expected vs empirical risk |  | Given data <code>D = {(x<sub>i</sub>, y<sub>i</sub>)}</code> and a network <code>f<sub>θ</sub></code> with <code>P ≈ 10⁵–10⁹</code> parameters. What we want: expected risk <code>R(θ) = E&#91;ℓ(f<sub>θ</sub>(x), y)&#93;</code> under the unknown <code>p<sub>data</sub></code>. What we can compute: empirical risk <code>L(θ) = 1/N Σ ℓ(f<sub>θ</sub>(x<sub>i</sub>), y<sub>i</sub>) + λΩ(θ)</code>. <span class="cite">L02 p.20</span> | The gap between the two is the generalisation problem of section 4. Four steps: minimise <code>L</code>, get the gradient (backprop), update rule (GD, SGD, momentum, Adam), step size (learning rate).
chain | chain rule |  | <code>d/dx f(g(x)) = f′(g(x))·g′(x)</code>. Slide example <code>x = 3, t = 4, w = 2</code>: <code>u = wx − t = 2</code>, <code>L = u² = 4</code>, <code>dL/dw = (dL/du)(du/dw) = 4·3 = 12</code>. Several paths: contributions add (<code>f = xy + x ⇒ ∂f/∂x = y + 1</code>). <span class="cite">L02 p.21</span> | Each node needs only its local derivative; the rest arrives from upstream.
backprop | backpropagation | loss.backward() | Forward: compute and store values. Backward: multiply local derivatives (chain rule) from the loss back to every weight. Local derivatives: sigmoid <code>σ′ = σ(1−σ) ≤ 0.25</code>; ReLU <code>1 if z &gt; 0 else 0</code>; tanh <code>1 − tanh²</code>. The gradient for millions of parameters costs about one extra forward pass. <span class="cite">L02 p.22</span> | Backprop only <em>computes</em> gradients. The optimiser (SGD, Adam …) then uses them to update the weights <span class="cite">p.41</span>.
byhand | backprop by hand | x=2, w=0.5, b=−1 | <code>z = wx + b = 0</code>, <code>a = σ(z) = 0.5</code>, <code>L = ½(a − y)² = 0.125</code> with <code>y = 1</code>. Backward: <code>∂L/∂a = a − y = −0.5</code>, <code>σ′(z) = 0.25</code>, <code>∂L/∂z = −0.125</code>, <code>∂L/∂w = −0.125·x = −0.25</code>, <code>∂L/∂b = −0.125</code>. Update with <code>η = 0.1</code>: <code>w = 0.525</code>, <code>b = −0.9875</code>. <span class="cite">L02 p.23</span> | Both parameters move the output towards <code>y = 1</code>. PyTorch autograd gives the same −0.25 and −0.125 <span class="cite">p.24</span>.
vanish | vanishing and exploding gradients |  | Sigmoid: <code>σ′(z) ≤ 0.25</code>, so 10 layers can shrink the gradient by about <code>10⁻⁶</code>. Symptoms: early layers stop learning (vanishing) or the loss becomes NaN (exploding). Remedies: ReLU, initialisation, normalisation, residual connections, gradient clipping. <span class="cite">L02 p.25</span> | This one problem motivates ReLU, He initialisation, batch norm and skip connections in sections 3–5.
gd | gradient descent | w ← w − η ∂L/∂w | Start with random weights near 0, compute the loss, step against the gradient, repeat until the loss stops decreasing. For <code>L(θ) = (θ−3)²</code>, <code>θ₀ = 0</code>, <code>η = 0.1</code>: <code>θ = 0.6, 1.08, 1.464 …</code>; the distance to the minimum shrinks by 0.8 each step. <code>η = 1</code> oscillates 0 ↔ 6; <code>η = 1.1</code> diverges. <span class="cite">L02 pp.26–27</span> | Step size is the one number you must get right: see learning rate below.
sgd | mini-batch SGD | epoch | Use <code>B</code> random examples per step: <code>g<sub>B</sub> = 1/B Σ ∇ℓ<sub>i</sub></code>. Right on average but noisy; the smaller <code>B</code>, the noisier. Batch GD: cost per step <code>N</code>, no noise, rarely used. SGD <code>B = 1</code>: poor GPU parallelism. Mini-batch: moderate cost, standard. <strong>1 epoch = N/B iterations</strong>; <code>N ≈ 500,000, B = 512</code> → ≈ 977 updates. <span class="cite">L02 p.28</span> | Mini-batch SGD is “the standard way to train networks”.
iteration | one training iteration | 6 steps | 1 sample a mini-batch · 2 forward <code>ŷ = f<sub>θ</sub>(x)</code> · 3 loss · 4 <code>zero&#95;grad()</code> · 5 <code>backward()</code> (fills <code>p.grad</code>) · 6 <code>step()</code> (<code>θ ← θ − η∇L</code>). Backprop computes the direction; the optimiser decides the step. SGD → Adam changes only step 6. <span class="cite">L02 p.29</span> | Pitfalls: gradients accumulate, so call <code>zero&#95;grad()</code> every step; wrap evaluation in <code>torch.no&#95;grad()</code> <span class="cite">p.24</span>.
momentum | momentum | direction | <code>v ← βv + ∇L</code>, <code>θ ← θ − ηv</code>. A heavy ball keeps its speed: pushes in one direction add up, zig-zags are reduced. <code>β = 0.9</code> averages over about 10 steps. In a ravine plain SGD oscillates across and crawls along; momentum cancels the oscillation and builds speed along the valley. <span class="cite">L02 pp.30–31</span> | Common for ResNets and face-recognition backbones. Memory trick: momentum = direction.
rmsprop | RMSProp | step size | <code>s ← ρs + (1 − ρ)g²</code>, <code>θ ← θ − ηg/(√s + ε)</code>. Adapts each parameter's step to the recent size of its gradients, so the step no longer depends on the gradient's scale. Typical use: RNNs, reinforcement learning. <span class="cite">L02 pp.32, 35, 37</span> | Memory trick: RMSProp = step size.
adam | Adam | momentum + RMSProp | <code>m ← β₁m + (1−β₁)g</code>, <code>v ← β₂v + (1−β₂)g²</code>, bias correction <code>m̂ = m/(1−β₁ᵗ)</code>, <code>v̂ = v/(1−β₂ᵗ)</code>, <code>θ ← θ − η m̂/(√v̂ + ε)</code>. Defaults <code>β₁ = 0.9, β₂ = 0.999, ε = 10⁻⁸</code>. Consistent gradients of any size give steps ≈ <code>η</code>; noisy directions shrink the step about 20×. Needs 2× params extra memory. <span class="cite">L02 pp.32–33, 37</span> | One learning rate works for layers with very different gradient scales. Bias correction makes the first step exact. AdamW = Adam + decoupled weight decay (Transformers, diffusion).
byhand2 | optimisers by hand | after 3 steps | Same problem <code>L(θ) = (θ−3)²</code>, <code>θ₀ = 0</code>, <code>η = 0.1</code>: SGD <code>θ₃ = 1.46</code>; momentum (<code>β = 0.9</code>) <code>θ₃ = 2.81</code>, then overshoots (<code>θ₅ ≈ 4.7</code>) and settles at 3; RMSProp <code>θ₃ = 0.71</code>; Adam <code>θ₃ = 0.30</code> (every step ≈ <code>η</code>). <span class="cite">L02 pp.34–35</span> | “Momentum decides where to go, RMSProp decides how far, Adam does both.” <span class="cite">p.36</span>
lr | learning rate and schedules | η | Too small: steady but slow. Too large: overshoots, oscillates, diverges to NaN. LR range test: increase <code>η</code> step by step and pick a value just below where the loss blows up. Schedules: step decay, cosine, warmup + cosine. Linear scaling rule: multiply the batch size by <code>k</code>, multiply the learning rate by <code>k</code>, and warm up gradually. <span class="cite">L02 pp.38–39</span> | Quiz answer: loss NaN with Adam at <code>η = 0.1</code> → lower <code>η</code> (≈ 10⁻³) and add warmup <span class="cite">p.42</span>.
```

```mcq
Q: [easy] What does backpropagation compute?
- The new weights after a training step
- The gradient of the loss with respect to every weight
- The best learning rate for each layer
A: 2
Why: Backprop only computes gradients, efficiently with the chain rule. The optimiser updates the weights <span class="cite">L02 p.41</span>.

Q: [easy] Which default values does the lecture give for Adam?
- β₁ = 0.999, β₂ = 0.9, ε = 10⁻³
- β₁ = 0.5, β₂ = 0.9, ε = 10⁻⁸
- β₁ = 0.9, β₂ = 0.999, ε = 10⁻⁸
A: 3
Why: Defaults β₁ = 0.9, β₂ = 0.999, ε = 10⁻⁸ <span class="cite">L02 p.32</span>.

Q: [hard] You train with Adam at η = 0.1 and after a few iterations the loss shoots up to NaN. What is the best first fix?
- Lower η (e.g. 10⁻³) and add a warmup
- Train for more epochs
- Remove the bias terms
A: 1
Why: A diverging loss means the steps are too large; Adam typically uses η ≈ 10⁻³–10⁻⁴ <span class="cite">L02 p.42</span>.

Q: [hard] Adam receives a gradient that alternates between +1 and −1 (noise). Why does its step shrink by about 20×?
- Bias correction divides every step by 20 after the first iteration
- m averages out to about 0.05 while v stays about 1, so m̂/√v̂ is small
- ε = 10⁻⁸ dominates the denominator and cancels the step
A: 2
Why: For noisy directions m averages out (≈ 0.05) and v stays ≈ 1, so steps shrink about 20× <span class="cite">L02 p.33</span>.
```

## 3 · Core architectures for vision

```keywords
conv | convolution | local + shared | Local connectivity and weight sharing give few parameters and translation equivariance. Output size <code>(W − K + 2P)/S + 1</code> with input <code>W</code>, kernel <code>K</code>, padding <code>P</code>, stride <code>S</code>. 64 filters of 3×3×3 = 1,728 weights, versus about 150 M for a dense layer on a 224×224×3 image. <span class="cite">L02 p.44</span> | The reason convolutions, not dense layers, process images.
pad | padding, stride, channels |  | Padding <code>p</code>: zeros around the input. Stride <code>s</code>: step of the kernel (7×7 input, 3×3 kernel, <code>s = 2</code> → 3×3 output). A kernel spans all <code>C<sub>in</sub></code> input channels (<code>m × m × C<sub>in</sub></code>); <code>M</code> filters give <code>M</code> output channels. An RGB 6×6×3 input with a 3×3×3 kernel gives one 4×4 map. <span class="cite">L02 p.45</span> | Weights per conv layer: <code>C<sub>in</sub>·K²·M</code> (without biases).
pool | pooling |  | Max pooling 2×2 takes the largest value in each window; average pooling takes the mean (it blurs). Pooling halves the resolution and adds robustness to small shifts. Pooling layers have no learnable parameters. <span class="cite">L02 p.47</span> | The U-Net encoder uses it to go down in resolution <span class="cite">p.52</span>.
alexnet | from AlexNet to ResNet | ILSVRC | Top-5 error: AlexNet 15.3 % (2012), VGG-16/19 7.3 % and GoogLeNet 6.7 % (2014), ResNet 3.6 % (2015). Trends: deeper (8 → 16–19 → 152 layers), smaller filters (11×11 → stacks of 3×3), easier to optimise (ReLU, batch norm, skip connections). <span class="cite">L02 p.48</span> | A short history for dates and trends. AlexNet’s first layer learns edges, colours and frequencies <span class="cite">p.44</span>.
resnet | residual network | skip connection | Residual block <code>y = F(x) + x</code>. Plain deeper networks have higher training and test error: <strong>degradation, not overfitting</strong>, because they are harder to optimise. Fix: learn a residual <code>F(x)</code>; the identity shortcut makes the identity easy and lets gradients flow. Gradient: <code>∂y/∂x = ∂F/∂x + 1</code>, so each factor is <code>I + ∂a/∂y</code>, near 1: no vanishing gradient; exploding is still possible. <span class="cite">L02 pp.49–50, 55</span> | Used in Transformers, diffusion U-Nets and face-recognition backbones.
bottle | bottleneck block | ResNet depth | 1×1 reduce → 3×3 → 1×1 expand keeps deep networks affordable. Parameters: ResNet-18 11.7 M, ResNet-34 21.8 M, ResNet-50 25.6 M, ResNet-101 44.5 M, ResNet-152 60.2 M. ResNet-50/100 variants are common face-recognition backbones. <span class="cite">L02 p.51</span> | These backbones come back in lecture 3.
unet | U-Net | encoder–decoder + skips | Encoder (contracting): conv, conv, pool; channels double (64 → 1024), resolution halves, captures context. Decoder (expanding): up-convolutions halve channels and double resolution. <strong>Skip connections</strong> concatenate encoder features with the decoder, restoring detail lost by pooling. Output: a 1×1 conv gives one prediction per pixel: segmentation, or the noise in a diffusion model. <span class="cite">L02 p.52</span> | Backbone of image-to-image and diffusion models; Stable Diffusion uses a latent-space U-Net with cross-attention to text <span class="cite">p.53</span>.
transp | transposed convolution | upsampling | Each input pixel paints a learned kernel into a larger output: <code>out = (n − 1)s − 2p + m</code>, e.g. <code>(2 − 1)·2 + 2 = 4</code>. Alternative: nearest-neighbour upsampling + convolution avoids checkerboard artefacts (Odena et al.). <span class="cite">L02 p.53</span> | It is how decoders (U-Net, VAE, GAN generators) grow the image back.
```

```mcq
Q: [easy] Why use convolutional layers rather than fully connected layers for images?
- Local, shared weights: few parameters, pattern found anywhere
- Convolutions do not need to be trained
- Dense layers cannot process colour images
A: 1
Why: Each filter looks at a small neighbourhood and is reused at every position: few parameters and translation equivariance <span class="cite">L02 p.54</span>.

Q: [easy] What do the skip connections of a U-Net do?
- They randomly drop encoder features during training
- They concatenate encoder features with the decoder, restoring detail lost by pooling
- They replace pooling by a 1×1 convolution at every scale
A: 2
Why: Skip connections concatenate the encoder features at each scale with the decoder, restoring the detail lost by pooling <span class="cite">L02 p.52</span>.

Q: [hard] A residual block computes y = F(x) + x. Why does this let us train networks with 100+ layers?
- It has fewer parameters than a plain block
- It removes all non-linearities
- The identity path adds 1: ∂y/∂x = ∂F/∂x + 1
A: 3
Why: The +1 lets the gradient flow back unchanged even when ∂F/∂x is tiny <span class="cite">L02 p.55</span>.

Q: [hard] A deeper plain network has higher training and higher test error than a shallower one. How does the lecture classify this?
- Degradation, not overfitting: deeper plain networks are harder to optimise
- Overfitting: the deeper network memorises the training set
- Exploding gradients, which only ever show up at test time
A: 1
Why: Overfitting means low training error <span class="cite">L02 p.57</span>, but here training error is higher too: degradation, fixed by learning a residual <code>F(x)</code> <span class="cite">p.49</span>.
```

## 4 · Regularisation and generalisation

```keywords
fit | overfitting and underfitting | bias and variance | <code>E&#91;(y − f̂)²&#93; = Bias² + Variance + σ²</code>. <strong>Underfitting</strong>: high train and validation error (high bias): bigger model, train longer. <strong>Overfitting</strong>: low train, high validation error (high variance): regularise, add data. Early stopping: stop where the validation loss is lowest. Polynomial fit: degree 9 has train RMSE 0.00 but test RMSE 0.57; degree 3 is the good fit (0.35 / 0.34). <span class="cite">L02 pp.57–58</span> | “More data is the strongest regulariser: one reason for synthetic data.” A growing train–validation gap means overfitting <span class="cite">p.62</span>.
wd | weight decay | L2 penalty | <code>L<sub>λ</sub>(θ) = L(θ) + λ‖θ‖²</code> pushes most coefficients towards zero. Choose <code>λ</code> (and model size) on validation data. AdamW uses <em>decoupled</em> weight decay. <span class="cite">L02 pp.58, 37</span> | A penalty instead of choosing the polynomial degree by hand.
splits | data splits and leakage | identity-disjoint | Training (e.g. 70 %) fits the parameters; validation (15 %) tunes and early-stops; test (15 %) is reported once. 1 <strong>Identity-disjoint splits</strong>: the same person never appears in both training and test, otherwise accuracy is inflated. 2 No tuning on the test set. 3 Per-group evaluation, with enough test samples per demographic group. Small dataset: k-fold cross-validation, still identity-disjoint. <span class="cite">L02 p.59</span> | Typical exam trap for human data. The same rule applies to subjects in gait and behaviour data (lectures 10–11).
dropout | dropout |  | Training: randomly drop each unit, a new mask for every mini-batch. Test: use all units; inverted dropout rescales during training so nothing changes. Why it works: no unit can rely on another; an implicit ensemble of thinned networks. In practice <code>nn.Dropout(p)</code>, <code>p</code> = drop rate (e.g. 0.5 in dense layers); <code>model.eval()</code> switches it off. <span class="cite">L02 p.60</span> | One of the four regularisers the quiz names: more data, augmentation, dropout, weight decay.
augment | augmentation for human data |  | Flip (swap left/right landmark labels), random crop/scale (keep faces aligned), colour jitter (strong hue shifts can alter apparent skin tone), blur/noise/JPEG (match deployment cameras), random erasing (simulates masks, glasses), mixup (“a blend of two people is not an identity”), label smoothing (soft targets, e.g. 0.9 / 0.1). Rule: only use transformations that preserve the label you care about, and check their effect on every demographic group. <span class="cite">L02 p.61</span> | Connects back to lecture 1: augmentation is the first semi-synthetic stage <span class="cite">L01 p.11</span>.
```

```mcq
Q: [easy] Training accuracy is 99 %, validation accuracy 70 %, and the gap keeps growing. What is happening?
- Underfitting: use a bigger model
- Overfitting: more data, augmentation, dropout or weight decay
- The learning rate is too low
A: 2
Why: A large and growing train–validation gap is overfitting <span class="cite">L02 p.62</span>.

Q: [easy] According to the lecture, where do you stop with early stopping?
- Where the training loss reaches zero
- After a fixed number of epochs, whatever the curves show
- Where the validation loss is lowest
A: 3
Why: Early stopping: stop where the validation loss is lowest (≈ epoch 25 on the slide) <span class="cite">L02 p.57</span>.

Q: [hard] Which split practice avoids inflated accuracy on face data?
- Random image-level splits
- Tuning hyperparameters on the test set
- Identity-disjoint training and test sets
A: 3
Why: If the same person appears in both, accuracy is inflated <span class="cite">L02 p.59</span>.

Q: [hard] Why is mixup (blending two images and their labels) a questionable augmentation for face recognition?
- A blend of two people is not an identity: the label is not preserved
- It makes faces brighter and can shift the apparent skin tone
- It requires the left/right landmark labels to be swapped
A: 1
Why: Caveat for mixup: a blend of two people is not an identity; only use transformations that preserve the label <span class="cite">L02 p.61</span>. The other two options are the caveats of colour jitter and horizontal flip.
```

## 5 · Training practicalities

```keywords
init | weight initialisation | Xavier · He | All-zero (constant) weights: every unit gets the same gradient, symmetry is never broken (biases may start at 0). Random but badly scaled: std 0.01 → gradients vanish with depth, std 0.2 → they explode or saturate. <strong>Xavier</strong> (tanh): <code>Var(w) = 2/(n<sub>in</sub> + n<sub>out</sub>)</code>. <strong>He</strong> (ReLU): <code>Var(w) = 2/n<sub>in</sub></code>. In a 30-layer ReLU net, He converges and Xavier stalls. <span class="cite">L02 p.64</span> | Good initialisation breaks symmetry and keeps activations and gradients from becoming too large or too small.
bn | batch normalisation |  | Per channel over a mini-batch: <code>x̂ = (x − μ<sub>B</sub>)/√(σ²<sub>B</sub> + ε)</code>, <code>y = γx̂ + β</code> with learned <code>γ, β</code>. Effect: higher learning rates, faster and more stable training. Train vs test: batch statistics in training, running averages at test time: call <code>model.eval()</code>. <span class="cite">L02 p.65</span> | Quiz answer: after <code>eval()</code> a prediction does not depend on the other images in the batch <span class="cite">p.70</span>.
norms | normalisation variants | BN · LN · IN · GN | Batch norm: averages over batch and space, per channel; CNNs with large batches. Layer norm: all channels of one example; Transformers. Instance / group norm: one channel (or channel group) of one example; style transfer, AdaIN in StyleGAN, small batches. <span class="cite">L02 p.66</span> | Which statistic is averaged over is the whole difference.
debug | reading loss curves and a training recipe |  | Healthy: smooth decrease, then a plateau. LR too high: noisy, spiky, maybe NaN. LR too low: barely moving. Stuck at <code>ln 10</code>: uniform guessing, look for a bug. First diagnostic: <strong>overfit one small batch</strong>; if the loss does not go to ≈ 0 there is a bug. Recipe: 1 look at the data · 2 start simple (known architecture, AdamW, ≈ 3·10⁻⁴) · 3 overfit one batch · 4 add regularisation · 5 tune and schedule · 6 log everything. <span class="cite">L02 pp.67–68</span> | Use it as a checklist in the exercise notebooks.
```

<div class="key"><strong>Five takeaways</strong> <span class="cite">L02 p.73</span><br/>1 A neural network stacks linear layers and non-linear activations; the loss defines what “good” means.<br/>2 Backpropagation computes all gradients efficiently; SGD with momentum or Adam(W) follows them.<br/>3 Convolutions exploit image structure; residual connections and normalisation make depth trainable.<br/>4 U-Nets combine an encoder, a decoder and skip connections: the backbone of image-to-image and diffusion models.<br/>5 Generalisation needs regularisation and data: dropout, augmentation, and synthetic data.</div>

```mcq
Q: [easy] After model.eval(), which statistics does BatchNorm use?
- The mean and variance of the current test batch
- The running mean and variance collected during training
- The statistics of each single image
A: 2
Why: Running averages from training, so a prediction does not depend on the other images in the batch <span class="cite">L02 p.70</span>.

Q: [easy] Which normalisation layer does the lecture list for Transformers?
- Batch norm
- Layer norm
- Instance norm
A: 2
Why: Layer norm (all channels of one example): Transformers. Batch norm: CNNs with large batches. Instance / group norm: style transfer, small batches <span class="cite">L02 p.66</span>.

Q: [hard] A 30-layer ReLU network stalls with Xavier initialisation. Which choice fits ReLU?
- He: Var(w) = 2/n<sub>in</sub>
- All-zero weights, so signals stay small
- Xavier: Var(w) = 2/(n<sub>in</sub> + n<sub>out</sub>)
A: 1
Why: He initialisation is for ReLU; Xavier is for tanh <span class="cite">L02 p.64</span>. Zero weights never break symmetry.

Q: [hard] On a 10-class problem the training loss sits at ln 10 ≈ 2.30 and does not move. What does the lecture suggest?
- A healthy plateau: training has converged
- Overfitting: add dropout and weight decay
- Uniform guessing: look for a bug, not for a tuning fix
A: 3
Why: Stuck at ln 10 means uniform guessing (probability 1/10 for every class gives CE = ln 10): look for a bug <span class="cite">L02 p.67</span>.
```

<h2 id="recall">6 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
the learning problem | Minimise a loss over weights; supervised (labels) vs unsupervised.
artificial neuron | σ(wᵀx + b); one neuron = one linear boundary.
XOR and the hidden layer | Linear stacks stay linear; hidden layer + non-linearity solves XOR.
activation functions | Sigmoid, tanh, ReLU, Leaky ReLU, ELU, GELU, SiLU, softmax: range + use.
multilayer perceptron | Dense layers; one hidden layer can approximate anything, depth is cheaper.
parameter count | Weights Σ n<sub>ℓ−1</sub>n<sub>ℓ</sub> plus biases Σ n<sub>ℓ</sub>.
forward pass | z = Wx + b, then activation, then output layer.
loss functions | Task decides output layer + loss: MSE, BCE, CE.
softmax and cross-entropy | Softmax → probabilities; CE = −log p(true class); gradient ŷ − y.
expected vs empirical risk | Expected risk is unknown; we minimise empirical risk + regulariser.
chain rule | Multiply local derivatives along a path; add over paths.
backpropagation | Forward stores values, backward multiplies local derivatives.
backprop by hand | ∂L/∂w = (a−y)·σ′(z)·x; then w ← w − η∂L/∂w.
vanishing and exploding gradients | Product of small (or large) factors; ReLU, init, norm, skips, clipping.
gradient descent | Step against the gradient, scaled by the learning rate.
mini-batch SGD | Random batch gradient: cheap and noisy; epoch = N/B iterations.
one training iteration | Sample, forward, loss, zero grad, backward, step.
momentum | Running average of past gradients: faster, less zig-zag.
RMSProp | Divide the step by the root of recent squared gradients.
Adam | m = direction, v = typical size; step ≈ η.
optimisers by hand | SGD 1.46 · momentum 2.81 · RMSProp 0.71 · Adam 0.30.
learning rate and schedules | Too small slow, too large NaN; warmup + cosine; scale η with batch.
convolution | Small shared filters slid over the image; few parameters.
padding, stride, channels | Padding keeps size, stride shrinks it; filter spans all input channels.
pooling | Halves resolution, shift-robust, no parameters.
from AlexNet to ResNet | Deeper, smaller filters, easier optimisation: 15.3 % → 3.6 %.
residual network | y = F(x) + x; the +1 keeps gradients alive.
bottleneck block | 1×1 → 3×3 → 1×1 saves parameters in deep ResNets.
U-Net | Down path, up path, concatenating skips; per-pixel output.
transposed convolution | Learned upsampling; alternative: nearest + conv.
overfitting and underfitting | Underfit: both errors high. Overfit: train low, validation high.
weight decay | Add λ‖θ‖² to the loss; choose λ on validation.
data splits and leakage | Same person never in train and test; no test tuning; per-group error.
dropout | Random unit masks in training; implicit ensemble.
augmentation for human data | Label-preserving transforms; check demographic effects.
weight initialisation | Break symmetry; Xavier for tanh, He for ReLU.
batch normalisation | Standardise per channel, then learned scale and shift.
normalisation variants | BN: batch; LN: all channels; IN/GN: one channel or group.
reading loss curves and a training recipe | Overfit one batch first; read curves; AdamW 3·10⁻⁴.
```

<h2 id="tf">7 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
F | [easy] A single neuron can solve XOR. | False. No straight line separates the classes <span class="cite">L02 p.9</span>.
T | [easy] Softmax outputs are probabilities that sum to 1. | True. Exponentiate, add up, divide <span class="cite">L02 p.17</span>.
T | [easy] ReLU is defined as max(0, z). | True. Typical use: CNNs and ResNets <span class="cite">L02 p.11</span>.
F | [easy] Pooling layers have learnable parameters. | False. Pooling layers have no learnable parameters <span class="cite">L02 p.47</span>.
F | [easy] Backpropagation updates the weights. | False. It only computes the gradients; the optimiser updates the weights <span class="cite">L02 p.41</span>.
T | [easy] A perceptron uses a step activation and has a linear decision boundary. | True. Rosenblatt, 1958: step activation, linear decision boundary <span class="cite">L02 p.7</span>.
F | [easy] Multi-class classification uses a sigmoid output layer with the BCE loss. | False. It uses a softmax output with cross-entropy; sigmoid with BCE is the binary case <span class="cite">L02 p.16</span>.
T | [easy] Weight decay adds λ‖θ‖² to the loss and pushes most coefficients towards zero. | True. <code>L<sub>λ</sub>(θ) = L(θ) + λ‖θ‖²</code>; choose λ on validation data <span class="cite">L02 p.58</span>.
F | [easy] At test time, dropout draws a new random mask for every mini-batch. | False. A new mask per mini-batch is the training behaviour; at test time all units are used <span class="cite">L02 p.60</span>.
T | [easy] Average pooling takes the mean of each window, which blurs the image. | True. Max pooling takes the largest value; average pooling takes the mean (it blurs) <span class="cite">L02 p.47</span>.
T | [hard] Stacking linear layers without activations still gives a linear model. | True. <code>W₂(W₁x + b₁) + b₂ = W′x + b′</code> <span class="cite">L02 p.9</span>.
F | [hard] Skip connections make exploding gradients impossible. | False. They keep vanishing at bay; “exploding is still possible” <span class="cite">L02 p.50</span>.
F | [hard] At test time batch normalisation uses the statistics of the current test batch. | False. It uses running averages from training; call <code>model.eval()</code> <span class="cite">L02 p.65</span>.
F | [hard] If the same person is in both training and test data, the reported accuracy is deflated. | False. It is inflated <span class="cite">L02 p.59</span>.
T | [hard] With consistent gradients, Adam's step is about η whatever the gradient's scale. | True. m̂/√v̂ ≈ ±1, so the step does not depend on the gradient's scale <span class="cite">L02 p.33</span>.
T | [hard] Instance and group norm average over one example only; the lecture lists them for small batches. | True. One channel (or channel group) of one example: style transfer, AdaIN in StyleGAN, small batches <span class="cite">L02 p.66</span>.
F | [hard] An RGB input (6×6×3) convolved with a 3×3×3 kernel gives three 4×4 feature maps. | False. One kernel gives one 4×4 map; <code>M</code> filters give <code>M</code> output channels <span class="cite">L02 p.45</span>.
T | [hard] Adam's bias correction makes even the first step exact: at t = 1, m̂₁ = g. | True. <code>m₁ = (1 − β₁)g = 0.1g</code>, so <code>m̂₁ = m₁/(1 − β₁) = g</code> <span class="cite">L02 pp.33, 35</span>.
T | [hard] For L(θ) = (θ − 3)² with θ₀ = 0, a learning rate of η = 1 makes gradient descent oscillate between 0 and 6. | True. <code>θ₁ = 0 − 1·(−6) = 6</code>, <code>θ₂ = 6 − 1·6 = 0</code>; η = 1.1 diverges <span class="cite">L02 p.27</span>.
F | [hard] Choosing hyperparameters by looking at test results is fine as long as the model is not trained on the test set. | False. Every decision made by looking at test results leaks information into the model; tune on validation data and report test once <span class="cite">L02 p.59</span>.
```

<h2 id="whatis">8 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] an artificial neuron? | <code>y = σ(wᵀx + b)</code>: a weighted sum of the inputs plus a bias, passed through an activation. With a step activation it is a perceptron: a linear classifier with one straight-line boundary <span class="cite">L02 p.7</span>.
[easy] backpropagation? | The chain rule applied on the computational graph: forward pass stores values, backward pass multiplies local derivatives, giving the gradient of the loss for every parameter at about the cost of one extra forward pass <span class="cite">L02 pp.22, 72</span>.
[easy] an epoch, and how many iterations does it have? | One pass over all <code>N</code> training examples; with mini-batches of size <code>B</code> it has <code>N/B</code> iterations (≈ 977 for <code>N ≈ 500,000, B = 512</code>) <span class="cite">L02 p.28</span>.
[easy] overfitting versus underfitting? | Underfitting: high train and validation error (high bias). Overfitting: low train error but high validation error (high variance). Remedies: bigger model or longer training vs regularisation and more data <span class="cite">L02 p.57</span>.
[easy] a residual block? | A block computing <code>y = F(x) + x</code>: it learns a residual <code>F(x)</code> and adds the input through an identity shortcut, which makes deep networks trainable <span class="cite">L02 p.49</span>.
[easy] gradient descent? | Move every weight a small step against the gradient of the loss on the whole training set, and repeat until the loss stops decreasing: <code>w ← w − η·∂L/∂w</code>, with <code>η</code> the learning rate. Start from random weights near 0 <span class="cite">L02 p.26</span>.
[easy] momentum? | <code>v ← βv + ∇L</code>, <code>θ ← θ − ηv</code>: follow a running average of past gradients, like a heavy ball (<code>β = 0.9</code> ≈ 10 steps of memory). Faster along consistent directions, less zig-zag across steep ones. Memory trick: momentum = direction <span class="cite">L02 pp.30, 36</span>.
[easy] dropout? | Training: randomly drop each unit, a new mask for every mini-batch. Test: use all units (inverted dropout rescales during training). It works because no unit can rely on another: an implicit ensemble of thinned networks. <code>nn.Dropout(p)</code>, e.g. <code>p = 0.5</code>; <code>model.eval()</code> switches it off <span class="cite">L02 p.60</span>.
[easy] weight decay? | A penalty added to the loss: <code>L<sub>λ</sub>(θ) = L(θ) + λ‖θ‖²</code>. It pushes most coefficients towards zero, so it fights overfitting. Choose <code>λ</code> (and model size) on validation data. AdamW uses decoupled weight decay <span class="cite">L02 pp.58, 62, 37</span>.
[easy] pooling? | Max pooling 2×2 takes the largest value in each window; average pooling takes the mean (it blurs). Pooling halves the resolution and adds robustness to small shifts. Pooling layers have no learnable parameters <span class="cite">L02 p.47</span>.
[hard] the vanishing gradient problem, and its remedies? | Gradients are products of local derivatives; sigmoid has <code>σ′ ≤ 0.25</code>, so 10 layers can shrink the gradient by ≈ 10⁻⁶ and early layers stop learning. Remedies: ReLU, initialisation, normalisation, residual connections, gradient clipping (for exploding gradients) <span class="cite">L02 p.25</span>.
[hard] Adam, and what do its two running averages measure? | Momentum + RMSProp + bias correction. <code>m</code> ≈ mean of <code>g</code>: the direction. <code>v</code> ≈ mean of <code>g²</code>: the typical gradient size per parameter. The step ≈ <code>η</code> where gradients are consistent and smaller where they are noisy <span class="cite">L02 pp.32–33</span>.
[hard] batch normalisation, and how it differs between training and test? | Standardise each channel with mini-batch mean and variance, then scale and shift with learned <code>γ, β</code>. Training uses batch statistics; test uses running averages, so call <code>model.eval()</code> <span class="cite">L02 p.65</span>.
[hard] a U-Net, and why do its skip connections matter? | Encoder–decoder: the encoder halves resolution and doubles channels, the decoder up-samples back. Skip connections concatenate encoder features with the decoder to restore detail lost by pooling. Output is per pixel (segmentation, diffusion noise) <span class="cite">L02 p.52</span>.
[hard] the universal approximation theorem, and what does it not guarantee? | One hidden layer can approximate any continuous function given enough units. It guarantees existence, not trainability; shallow networks may need exponentially many units, while deeper ones need far fewer parameters <span class="cite">L02 pp.12–13</span>.
[hard] expected risk versus empirical risk? | Expected risk <code>R(θ) = E&#91;ℓ(f<sub>θ</sub>(x), y)&#93;</code> under the unknown <code>p<sub>data</sub></code> is what we want. Empirical risk <code>L(θ) = 1/N Σ ℓ(f<sub>θ</sub>(x<sub>i</sub>), y<sub>i</sub>) + λΩ(θ)</code> over the training data is what we can compute, so we minimise that. The four steps: minimise <code>L</code>, get the gradient by backprop, update rule (GD, SGD, momentum, Adam), step size (learning rate) <span class="cite">L02 p.20</span>.
[hard] identity-disjoint splits, and the other rules for splitting human data? | Training (e.g. 70 %) fits the parameters, validation (15 %) tunes and early-stops, test (15 %) is reported once. Rules: 1 the same person never appears in both training and test, otherwise accuracy is inflated; 2 no tuning on the test set, every decision made by looking at test results leaks information; 3 per-group evaluation with enough test samples per demographic group. Small dataset: k-fold cross-validation, still identity-disjoint. The percentages are only an example <span class="cite">L02 p.59</span>.
[hard] weight initialisation, and why not all zeros? | Constant (all-zero) weights give every unit the same gradient, so symmetry is never broken (biases may start at 0). Badly scaled random weights: std 0.01, gradients vanish with depth; std 0.2, they explode or saturate sigmoid/tanh. Xavier (tanh) <code>Var(w) = 2/(n<sub>in</sub> + n<sub>out</sub>)</code>; He (ReLU) <code>Var(w) = 2/n<sub>in</sub></code>. In a 30-layer ReLU net He converges and Xavier stalls <span class="cite">L02 p.64</span>.
[hard] augmentation for human data, and its main rule? | Flip (swap left/right landmark labels), random crop/scale (keep faces aligned), colour jitter (strong hue shifts can alter apparent skin tone), blur/noise/JPEG (match the deployment cameras), random erasing (simulates masks, glasses, hands), mixup (a blend of two people is not an identity), label smoothing (soft targets such as 0.9 / 0.1). Rule: only use transformations that preserve the label you care about, and check their effect on every demographic group <span class="cite">L02 p.61</span>.
[hard] the four normalisation layers, and what differs between them? | All standardise activations; what differs is the set averaged over. Batch norm: batch and space, per channel (CNNs with large batches). Layer norm: all channels of one example (Transformers). Instance / group norm: one channel, or a channel group, of one example (style transfer, AdaIN in StyleGAN, small batches). Batch norm then applies learned <code>γ, β</code> and needs <code>model.eval()</code> at test time <span class="cite">L02 pp.65–66</span>.
```

<h2 id="calc">9 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] Count the parameters of a 4–6–3 dense network (weights and biases).
S: Weights <code>4·6 + 6·3 = 24 + 18 = 42</code>; biases <code>6 + 3 = 9</code>; total <code>51</code> <span class="cite">L02 p.13</span>.

Q: [easy] Logits <code>z = (2.0, 1.0, 0.1)</code> give probabilities <code>(0.659, 0.242, 0.099)</code>. What is the cross-entropy if the true class is class 2?
S: <code>−log 0.242 ≈ 1.419</code>. For class 1 it was 0.417 and for class 3 it is 2.317: the less probable the true class, the larger the loss <span class="cite">L02 p.18</span>.

Q: [easy] A convolution has input width 32, kernel 5, padding 2, stride 1. Output width?
S: <code>(32 − 5 + 2·2)/1 + 1 = 32</code>. Same size: padding 2 preserves a 5×5 kernel's input size <span class="cite">L02 p.44</span>.

Q: [easy] <code>N = 60,000</code> images, batch size <code>B = 128</code>. Iterations per epoch?
S: <code>60,000/128 = 468.75</code>, so 469 updates (the last batch is smaller) <span class="cite">L02 p.28</span>.

Q: [easy] <code>L(θ) = (θ − 3)²</code>, <code>θ = 1.08</code>, <code>η = 0.1</code>. One gradient-descent step?
S: Gradient <code>2(1.08 − 3) = −3.84</code>; <code>θ ← 1.08 − 0.1·(−3.84) = 1.464</code>, as on the slide <span class="cite">L02 p.27</span>.

Q: [easy] Forward pass of the slide network (<code>W₁ = &#91;&#91;0.5, −1&#93;, &#91;1, 0.5&#93;, &#91;−0.5, 0.5&#93;&#93;, b₁ = (0, −1, 0.5), w₂ = (1, −1, 2), b₂ = 0.5</code>, ReLU) with a new input <code>x = (2, 1)</code>. Hypothetical input.
S: <code>z₁ = 0.5·2 − 1·1 + 0 = 0</code>; <code>z₂ = 1·2 + 0.5·1 − 1 = 1.5</code>; <code>z₃ = −0.5·2 + 0.5·1 + 0.5 = 0</code>. So <code>z = (0, 1.5, 0)</code>, <code>h = ReLU(z) = (0, 1.5, 0)</code>, <code>ŷ = 1·0 − 1·1.5 + 2·0 + 0.5 = −1.0</code> <span class="cite">L02 pp.14–15</span>.

Q: [easy] Check the two convolution sizes of the slides, assuming no padding (<code>P = 0</code>): a 7×7 input with a 3×3 kernel and stride 2, and a 6×6×3 input with a 3×3×3 kernel and stride 1.
S: <code>(7 − 3 + 0)/2 + 1 = 3</code>: a 3×3 output. <code>(6 − 3 + 0)/1 + 1 = 4</code>: one 4×4 feature map, since the 3×3×3 kernel spans all 3 channels. Both match the slides <span class="cite">L02 pp.44–45</span>.

Q: [easy] How many weights (no biases) do 64 filters of 3×3×3 have? Hypothetical: and 128 filters of 3×3 on a 64-channel input?
S: Weights per conv layer <code>C<sub>in</sub>·K²·M</code>. First: <code>3·9·64 = 1,728</code> (as on the slide). Hypothetical second: <code>64·9·128 = 73,728</code> <span class="cite">L02 pp.44–45</span>.

Q: [easy] Transposed convolution <code>out = (n − 1)s − 2p + m</code>. Verify the slide (<code>n = 2, s = 2, p = 0, m = 2</code>), then compute <code>n = 4, s = 2, p = 1, m = 4</code>. Hypothetical second case.
S: Slide: <code>(2 − 1)·2 − 0 + 2 = 4</code>. Hypothetical: <code>(4 − 1)·2 − 2·1 + 4 = 6 − 2 + 4 = 8</code> <span class="cite">L02 p.53</span>.

Q: [easy] RMSProp on <code>L(θ) = (θ − 3)²</code>, <code>θ₀ = 0, η = 0.1, ρ = 0.9, s₀ = 0</code>. Compute <code>θ₁</code>.
S: <code>g = 2(0 − 3) = −6</code>; <code>s = 0.9·0 + 0.1·36 = 3.6</code>; <code>√s = 1.897</code> (slide: 1.90). <code>θ₁ = 0 − 0.1·(−6)/1.897 = 0.316 ≈ 0.32</code>. Plain SGD gave 0.60: dividing by <code>√s</code> removes the gradient's scale <span class="cite">L02 p.35</span>.

Q: [hard] Backprop as on the slide but with target <code>y = 0</code>: <code>x = 2, w = 0.5, b = −1</code>, sigmoid, <code>L = ½(a − y)²</code>, <code>η = 0.1</code>. Find <code>∂L/∂w</code>, <code>∂L/∂b</code> and the updated <code>w, b</code>.
S: <code>z = 0, a = 0.5</code>; <code>∂L/∂a = a − y = 0.5</code>; <code>σ′ = 0.25</code> so <code>∂L/∂z = 0.125</code>; <code>∂L/∂w = 0.125·2 = 0.25</code>; <code>∂L/∂b = 0.125</code>. Update: <code>w = 0.5 − 0.025 = 0.475</code>, <code>b = −1 − 0.0125 = −1.0125</code>. Both move the output towards 0 <span class="cite">L02 p.23</span>.

Q: [hard] Each sigmoid layer scales the gradient by at most 0.25. Bound on the gradient factor after 10 and after 20 layers?
S: <code>0.25¹⁰ ≈ 9.5·10⁻⁷</code> (≈ 10⁻⁶ on the slide); <code>0.25²⁰ ≈ 9.1·10⁻¹³</code>. Early layers get practically no signal; ReLU has derivative 1 for <code>z &gt; 0</code> <span class="cite">L02 pp.22, 25</span>.

Q: [hard] Momentum <code>β = 0.9</code>, <code>η = 0.1</code>, constant gradient <code>g = −1</code>, <code>v₀ = 0</code>. Velocity after 3 steps, and where does it settle?
S: <code>v₁ = −1</code>, <code>v₂ = 0.9·(−1) − 1 = −1.9</code>, <code>v₃ = −2.71</code>. Limit <code>g/(1 − β) = −10</code>: the effective step is 10× that of plain SGD, which is why momentum overshoots <span class="cite">L02 pp.30, 34</span>.

Q: [hard] Adam with <code>η = 0.001</code>, first step. Gradient <code>g = 100</code> in one parameter and <code>g = 0.00001</code> in another. Compare with SGD.
S: Adam: <code>m̂ = g, v̂ = g²</code> so step <code>= η·g/&#124;g&#124; = 0.001</code> for both. SGD: <code>0.001·100 = 0.1</code> and <code>0.001·0.00001 = 10⁻⁸</code>. Adam makes the step independent of the gradient's scale <span class="cite">L02 pp.33, 35</span>.

Q: [hard] Weights (no biases) of a 3×3 conv with 256 in and 256 out channels, twice (plain block), versus a bottleneck 1×1 (256→64), 3×3 (64→64), 1×1 (64→256)?
S: Weights per conv <code>C<sub>in</sub>·K²·C<sub>out</sub></code>. Plain: <code>2·256·9·256 = 1,179,648</code>. Bottleneck: <code>256·64 + 64·9·64 + 64·256 = 16,384 + 36,864 + 16,384 = 69,632</code>, about 17× fewer. That is why bottlenecks keep deep ResNets affordable <span class="cite">L02 pp.45, 51</span>.

Q: [hard] Adam on <code>L(θ) = (θ − 3)²</code>, <code>η = 0.1</code>, <code>β₁ = 0.9, β₂ = 0.999</code>. After step 1: <code>θ₁ = 0.1, m₁ = −0.6, v₁ = 0.036</code>. Compute step 2 and <code>θ₂</code> (ignore ε).
S: <code>g₂ = 2(0.1 − 3) = −5.8</code>. <code>m₂ = 0.9·(−0.6) + 0.1·(−5.8) = −1.12</code>. <code>v₂ = 0.999·0.036 + 0.001·33.64 = 0.0696</code>. Bias correction: <code>m̂₂ = −1.12/(1 − 0.81) = −5.895</code>, <code>v̂₂ = 0.0696/(1 − 0.998001) = 34.82</code>, <code>√v̂₂ = 5.901</code>. <code>θ₂ = 0.1 + 0.1·5.895/5.901 = 0.1999 ≈ 0.20</code>: the step is ≈ η, as the slide table shows (−5.90 / 5.90) <span class="cite">L02 p.35</span>.

Q: [hard] Momentum on <code>L(θ) = (θ − 3)²</code>, <code>η = 0.1, β = 0.9</code>. From the slide: <code>θ₃ = 2.814, v₃ = −11.94</code>. Compute steps 4 and 5. What happens relative to the minimum <code>θ = 3</code>?
S: Step 4: <code>g = 2(2.814 − 3) = −0.372</code>; <code>v₄ = 0.9·(−11.94) − 0.372 = −11.118</code>; <code>θ₄ = 2.814 + 0.1·11.118 = 3.926</code>. Step 5: <code>g = 2(3.926 − 3) = 1.852</code>; <code>v₅ = 0.9·(−11.118) + 1.852 = −8.155</code>; <code>θ₅ = 3.926 + 0.815 = 4.741 ≈ 4.7</code>. The velocity is still negative, so momentum overshoots the minimum at step 4 and keeps going before it turns back <span class="cite">L02 p.34</span>.

Q: [hard] Hypothetical: batch size 512 with <code>η = 0.1</code> works; <code>N ≈ 500,000</code>. You move to batch size 2048. New learning rate by the linear scaling rule, and updates per epoch before and after?
S: <code>k = 2048/512 = 4</code>, so <code>η = 0.1·4 = 0.4</code>, and warm up gradually. Updates per epoch: <code>500,000/512 = 976.6</code> ≈ 977 before, <code>500,000/2048 = 244.1</code> ≈ 245 after: 4× fewer, larger, less noisy steps <span class="cite">L02 pp.28, 39</span>.

Q: [hard] Polynomial fit, (train RMSE / test RMSE): <code>r = 0: 0.81/0.74</code>, <code>r = 1: 0.73/0.54</code>, <code>r = 3: 0.35/0.34</code>, <code>r = 9: 0.00/0.57</code>. Compute test − train for each, diagnose each, and say which data should select <code>r</code>.
S: Test − train: <code>−0.07, −0.19, −0.01, +0.57</code>. r = 0 and 1: both errors high, underfitting. r = 3: both low and nearly equal, good fit. r = 9: train 0.00, test 0.57, overfitting. Test RMSE is lowest at r = 3, but choose <code>r</code> (or <code>λ</code> for weight decay) on validation data and report the test set once <span class="cite">L02 pp.58–59</span>.

Q: [hard] Softmax gradient: <code>z = (2.0, 1.0, 0.1)</code> gives <code>ŷ = (0.659, 0.242, 0.099)</code>. Compute <code>∂L/∂z = ŷ − y</code> for true class 1 and for true class 3. What do you notice?
S: True class 1, <code>y = (1, 0, 0)</code>: <code>(−0.341, 0.242, 0.099)</code>. True class 3, <code>y = (0, 0, 1)</code>: <code>(0.659, 0.242, −0.901)</code>. Each gradient sums to 0. The true-class entry is negative, so a descent step raises the true logit and lowers the others. The larger the error, the larger the gradient: simple and well-scaled <span class="cite">L02 p.18</span>.
```

<h2 id="code">10 · Read the code</h2>

<p>Short snippets only — a few lines each. Say what they do or what is wrong, then open the answer.</p>

```code
Q: [easy] What does this print?<pre><code>x, y = torch.tensor(2.0), torch.tensor(1.0)&#10;w = torch.tensor(0.5, requires&#95;grad=True)&#10;b = torch.tensor(-1.0, requires&#95;grad=True)&#10;a = torch.sigmoid(w &#42; x + b)&#10;loss = 0.5 &#42; (a - y) &#42;&#42; 2&#10;loss.backward()&#10;print(w.grad, b.grad)</code></pre>
S: <code>tensor(-0.2500) tensor(-0.1250)</code>: the same as the hand calculation. <code>loss.backward()</code> fills <code>.grad</code> using the chain rule <span class="cite">L02 p.24</span>.

Q: [easy] In this loop, which line clears the old gradients, and what goes wrong without it?<pre><code>for x, y in loader:&#10;    y&#95;hat = model(x)&#10;    loss = loss&#95;fn(y&#95;hat, y)&#10;    optimizer.zero&#95;grad()&#10;    loss.backward()&#10;    optimizer.step()</code></pre>
S: <code>optimizer.zero&#95;grad()</code>. Without it gradients accumulate across iterations, so every step uses a sum of old and new gradients <span class="cite">L02 pp.24, 29</span>.

Q: [easy] What does <code>model.eval()</code> change for Dropout and BatchNorm?
S: Dropout is switched off (all units are used). BatchNorm uses the running mean and variance collected during training instead of batch statistics <span class="cite">L02 pp.60, 65, 70</span>.

Q: [easy] Why wrap evaluation code in <code>with torch.no&#95;grad():</code>?
S: No computational graph is built, so no gradients are stored. It saves memory during evaluation <span class="cite">L02 p.24</span>.

Q: [easy] What does <code>nn.Dropout(p=0.5)</code> do in training and in testing?
S: Training: each unit is dropped with probability 0.5, a new mask for every mini-batch. Testing (after <code>eval()</code>): all units are used; inverted dropout already rescaled during training <span class="cite">L02 p.60</span>.

Q: [easy] In the autograd snippet, when is the computational graph built and when is it freed?<pre><code>a = torch.sigmoid(w &#42; x + b)       # forward&#10;loss = 0.5 &#42; (a - y) &#42;&#42; 2&#10;loss.backward()</code></pre>
S: It is built dynamically while the forward pass runs (the lines computing <code>a</code> and <code>loss</code>) and freed after <code>backward()</code>. <code>w</code> and <code>b</code> were created with <code>requires&#95;grad=True</code>, so they receive <code>.grad</code> <span class="cite">L02 p.24</span>.

Q: [easy] Each line of the loop is one numbered step. Name the steps, and say which line fills <code>p.grad</code>.<pre><code>for x, y in loader:&#10;    y&#95;hat = model(x)&#10;    loss = loss&#95;fn(y&#95;hat, y)&#10;    optimizer.zero&#95;grad()&#10;    loss.backward()&#10;    optimizer.step()</code></pre>
S: 1 sample a mini-batch (<code>for x, y in loader</code>), 2 forward pass, 3 loss, 4 clear old gradients, 5 <code>loss.backward()</code>: backprop fills <code>p.grad</code>, 6 <code>optimizer.step()</code>: <code>θ ← θ − η∇L</code> <span class="cite">L02 p.29</span>.

Q: [easy] You replace the optimiser by Adam in the loop above: <code>optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)</code>. Which of the six steps change?
S: Only step 6, the update done by <code>optimizer.step()</code>. Sampling, forward pass, loss, <code>zero&#95;grad()</code> and <code>backward()</code> stay as they are: backprop computes the direction (one gradient per parameter), the optimiser decides the step <span class="cite">L02 p.29</span>.

Q: [easy] Read the model. Give the widths of the layers and say where the activation and the dropout sit.<pre><code>model = nn.Sequential(&#10;    nn.Flatten(), nn.Linear(28&#42;28, 256), nn.ReLU(),&#10;    nn.Dropout(p=0.5),         # try 0.0 / 0.2 / 0.5&#10;    nn.Linear(256, 10))</code></pre>
S: The input is flattened to 28·28 = 784 values, then Linear 784 → 256, ReLU, Dropout with drop rate 0.5, then Linear 256 → 10. The last layer is linear: its 10 outputs are the logits, and <code>F.cross&#95;entropy</code> in the loop handles softmax and loss <span class="cite">L02 pp.13, 69</span>.

Q: [easy] The regularisation activity uses the model and loop below. Which three things does it vary, with which values, and what is compared?<pre><code>model = nn.Sequential(...nn.Dropout(p=0.5),   # try 0.0 / 0.2 / 0.5&#10;    nn.Linear(256, 10))&#10;opt = torch.optim.AdamW(model.parameters(), lr=1e-3,&#10;                        weight&#95;decay=1e-2)   # try 0 / 1e-4</code></pre>
S: Dropout (0 / 0.2 / 0.5), weight decay (0 / 10⁻⁴ / 10⁻²) and augmentation (on / off). Compare training with validation accuracy: which setting closes the gap best <span class="cite">L02 p.69</span>.

Q: [hard] What is wrong with this loop?<pre><code>for x, y in loader:&#10;    loss = loss&#95;fn(model(x), y)&#10;    loss.backward()&#10;    optimizer.zero&#95;grad()&#10;    optimizer.step()</code></pre>
S: <code>zero&#95;grad()</code> comes after <code>backward()</code> and before <code>step()</code>, so the fresh gradients are erased and the step changes nothing. The order must be zero&#95;grad → backward → step <span class="cite">L02 p.29</span>.

Q: [hard] <code>torch.optim.SGD(params, lr=0.1, momentum=0.9)</code>. What does momentum 0.9 mean, and for which models is it common?
S: <code>β = 0.9</code>: the update follows a running average of past gradients, about 10 steps of memory, which speeds up consistent directions and damps zig-zag. Common for ResNets and face-recognition backbones <span class="cite">L02 p.30</span>.

Q: [hard] <code>opt = torch.optim.Adam(model.parameters(), lr=0.1)</code>. After a few iterations the loss is NaN. Name the best first fix and the typical range.
S: The steps are too large. Lower the learning rate (Adam typically uses 10⁻³ to 10⁻⁴) and add a warmup <span class="cite">L02 p.42</span>. The LR range test finds a value just below the blow-up <span class="cite">p.38</span>.

Q: [hard] The model ends with <code>nn.Linear(256, 10)</code> and the loss is <code>F.cross&#95;entropy(model(x), y)</code>. Does the model output probabilities? What are its outputs called?
S: No. The last layer is linear, so the outputs are raw scores (<strong>logits</strong>); the softmax and the cross-entropy are handled by the loss, whose gradient w.r.t. the logits is <code>ŷ − y</code> <span class="cite">L02 pp.17–18, 69</span>.

Q: [hard] <code>torch.optim.AdamW(model.parameters(), lr=1e-3, weight&#95;decay=1e-2)</code>. What does <code>weight&#95;decay</code> do, and does it fight overfitting or underfitting?
S: It adds a weight-decay penalty (decoupled in AdamW) that pushes weights towards zero, <code>L + λ‖θ‖²</code> in spirit. It is a regulariser, so it fights overfitting; too large a value can cause underfitting <span class="cite">L02 pp.37, 58, 69</span>.

Q: [hard] Modified slide snippet. Someone deletes the last line of the loop. What happens to training, and why?<pre><code>for x, y in loader:&#10;    y&#95;hat = model(x)&#10;    loss = loss&#95;fn(y&#95;hat, y)&#10;    optimizer.zero&#95;grad()&#10;    loss.backward()</code></pre>
S: The weights never change: <code>optimizer.step()</code> is step 6, the only line that updates <code>θ ← θ − η∇L</code>. Gradients are computed and then unused (<code>zero&#95;grad()</code> clears them in the next iteration), so the loss does not decrease systematically <span class="cite">L02 p.29</span>.

Q: [hard] How many parameter updates does this loop perform in total? Hypothetical: <code>E = 10</code> epochs, <code>N ≈ 500,000</code> face images, <code>B = 512</code>.<pre><code>for epoch in range(E):&#10;    shuffle(D)&#10;    for B in minibatches(D, size=B):&#10;        g = mean(grad(loss(x, y)) for (x, y) in B)&#10;        θ = θ − η · g</code></pre>
S: One epoch is <code>N/B = 500,000/512 = 976.6</code> ≈ 977 updates (the slide's figure). Ten epochs: ≈ 9,770 updates. With full-batch GD it would be only 10 <span class="cite">L02 p.28</span>.

Q: [hard] Modified slide snippet. The mini-batch size is set to the whole dataset. What method is this, and what changes?<pre><code>for epoch in range(E):&#10;    shuffle(D)&#10;    for B in minibatches(D, size=len(D)):&#10;        g = mean(grad(loss(x, y)) for (x, y) in B)&#10;        θ = θ − η · g</code></pre>
S: <code>B = N</code> gives batch gradient descent: <code>N/B = 1</code> update per epoch, cost per step <code>N</code>, no gradient noise, limited by memory, rarely used. Mini-batch SGD does <code>N/B</code> cheaper, slightly noisy updates and is the standard <span class="cite">L02 p.28</span>.

Q: [hard] How many parameters does this model have? Compare with the slide's 784–256–10 row.<pre><code>model = nn.Sequential(&#10;    nn.Flatten(), nn.Linear(28&#42;28, 256), nn.ReLU(),&#10;    nn.Dropout(p=0.5),&#10;    nn.Linear(256, 10))</code></pre>
S: Weights <code>784·256 + 256·10 = 200,704 + 2,560 = 203,264</code>; biases <code>256 + 10 = 266</code>; total <code>203,530</code>. This equals the 784–256–10 (MNIST) row of the slide. ReLU and Dropout add no weights (they apply an activation or a random mask) <span class="cite">L02 pp.13, 69</span>.

Q: [hard] Hypothetical: with <code>nn.Dropout(p=0.0)</code> and <code>weight&#95;decay=0</code> the model above reaches 99 % training and 70 % validation accuracy, and the gap keeps growing. Which arguments do you raise first, what else can you do, and what would you not do?
S: That is overfitting. Raise <code>p</code> towards 0.5 and <code>weight&#95;decay</code> towards 10⁻², turn augmentation on and add more data. Do not use a bigger model or train longer: that is the remedy for underfitting (high train and validation error) <span class="cite">L02 pp.57, 62, 69</span>.
```

<h2 id="exam">11 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Explain.</strong> Why can a single neuron not solve XOR, and how does a hidden layer fix it <span class="cite">L02 pp.9–10</span>?
[easy] <strong>List.</strong> Name five activation functions with their range and one typical use each <span class="cite">L02 p.11</span>.
[easy] <strong>Explain.</strong> What do softmax and cross-entropy compute? Use the logits <code>(2.0, 1.0, 0.1)</code> as an example <span class="cite">L02 pp.17–18</span>.
[easy] <strong>Describe.</strong> The six steps of one training iteration and which one differs between SGD and Adam <span class="cite">L02 p.29</span>.
[easy] <strong>Explain.</strong> What is overfitting? Give four ways to reduce it <span class="cite">L02 pp.57, 62</span>.
[easy] <strong>Define.</strong> Supervised versus unsupervised learning, with the lecture's three examples of each and one human-centric example <span class="cite">L02 p.6</span>.
[easy] <strong>Apply.</strong> Use the chain rule to find <code>dL/dw</code> for <code>u = w·x − t</code>, <code>L = u²</code> with <code>x = 3, t = 4, w = 2</code>. What changes if several paths lead to the same variable <span class="cite">L02 p.21</span>?
[easy] <strong>Match.</strong> Regression, binary classification and multi-class classification: output layer, loss function and a human-centric example for each <span class="cite">L02 p.16</span>.
[easy] <strong>Explain.</strong> What happens if the learning rate is too small or too large? Describe the LR range test, warmup, schedules and the linear scaling rule <span class="cite">L02 pp.38–39</span>.
[easy] <strong>Describe.</strong> The roles of training, validation and test data, and the three rules for splitting human data <span class="cite">L02 p.59</span>.
[hard] <strong>Derive.</strong> For a sigmoid neuron <code>a = σ(wx + b)</code> with <code>L = ½(a − y)²</code>, derive <code>∂L/∂w</code> and <code>∂L/∂b</code> with the chain rule, then the gradient-descent update <span class="cite">L02 pp.21–23</span>.
[hard] <strong>Compare.</strong> SGD, momentum, RMSProp and Adam: update idea, hyperparameters, extra memory and one typical use <span class="cite">L02 pp.36–37</span>.
[hard] <strong>Explain.</strong> Why do residual connections allow training of very deep networks? Use <code>y = F(x) + x</code> and the gradient. Is exploding still possible <span class="cite">L02 pp.49–50</span>?
[hard] <strong>Compare.</strong> Convolutional versus dense layers for images: parameters, translation equivariance and a computed output size for a given <code>W, K, P, S</code> <span class="cite">L02 pp.44–45</span>.
[hard] <strong>Design.</strong> You train a face-attribute classifier from scratch. Describe splits (identity-disjoint?), augmentations and their caveats, normalisation, optimiser and learning rate, and the checks you run before a long training <span class="cite">L02 pp.59–61, 67–68</span>.
[hard] <strong>Compare.</strong> Batch, layer, instance and group normalisation: over which dimensions the statistics are taken and a typical use of each. Why must a model with batch norm be switched to <code>model.eval()</code> at test time <span class="cite">L02 pp.65–66</span>?
[hard] <strong>Explain.</strong> Weight initialisation: why constant weights fail, what goes wrong with badly scaled random weights, Xavier versus He, and the link to vanishing and exploding gradients <span class="cite">L02 pp.25, 64</span>.
[hard] <strong>Compare.</strong> Batch gradient descent, SGD with <code>B = 1</code> and mini-batch SGD: cost per step, gradient noise, GPU parallelism. Define an epoch and give the number of updates for <code>N ≈ 500,000, B = 512</code> <span class="cite">L02 p.28</span>.
[hard] <strong>Discuss.</strong> Augmentation and label tricks for human data: for flip, colour jitter, mixup and random erasing say what each does and its caveat. State the rule of thumb and how to check demographic effects <span class="cite">L02 p.61</span>.
[hard] <strong>Analyse.</strong> The bias–variance decomposition and the polynomial fits <code>r = 0, 1, 3, 9</code>: diagnose each, name remedies for under- and overfitting, and explain the roles of weight decay, early stopping and validation data <span class="cite">L02 pp.57–59</span>.
```

## Read next

<p>Required reading <span class="cite">L02 p.74</span>: Goodfellow, Bengio &amp; Courville, <em>Deep Learning</em>, chapters 6–9; He et al., <em>Deep Residual Learning for Image Recognition</em> (CVPR 2016). Optional: Krizhevsky et al. (2012), Kingma &amp; Ba, <em>Adam</em> (2015), Srivastava et al., <em>Dropout</em> (2014). Lecture notes: Herberg, arXiv:2304.05133. Next lecture: visual representation learning <span class="cite">L02 p.71</span>. Then review with the <a href="../reference/l02-neural-networks.html">L02 cheat sheet</a>.</p>
