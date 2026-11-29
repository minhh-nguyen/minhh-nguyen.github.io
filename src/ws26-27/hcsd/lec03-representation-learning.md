---
kind: page
section: Lectures
course: HCSD
lecture: 03
topic: Visual representation learning
title: Lecture 03 — Visual representation learning
subtitle: The deck in slide order: every keyword where the slides introduce it, with its page.
win: You can explain the 43 keywords, compute a convolution, a self-attention row, a triplet loss and an ArcFace logit by hand, and say why margin-based softmax makes a face embedding work for people the network has never seen.
out: lectures/03-representation-learning.html
---

## 1. Convolutions, pooling and residual networks

### 1.1 Why CNNS for images? (L03a p.6)

**why CNNs for images** (locality · shared weights · hierarchy): Fully connected: every pixel connects to every neuron. <code>224 × 224 × 3 = 150,528</code> inputs × 1,000 neurons ≈ 150 M weights in one layer; no notion of neighbourhood; “not shift-aware: a face moved by a few pixels is a completely new input”. Convolutional: <strong>local</strong> (each neuron sees a small patch), <strong>shared weights</strong> (“an eye is found wherever it is”), <strong>few parameters</strong> (64 filters of 3 × 3 × 3 = 1,728 weights), <strong>hierarchy</strong> (edges → parts → whole faces). <span class="cite">L03a p.6</span>

*Why it matters:* “CNNs build in what we know about images: locality, translation and hierarchy.” Every recogniser of this lecture starts from this idea.

### 1.2 Convolution (L03a p.7)

**convolution** (kernel · feature map): A kernel slides over the input. “Local connectivity and weight sharing give few parameters and translation equivariance.” Output size <code>(W − K + 2P) / S + 1</code> with <code>W</code> input size, <code>K</code> kernel, <code>P</code> padding, <code>S</code> stride. Example: 5 × 5 input ∗ 3 × 3 kernel = 3 × 3 output. AlexNet’s first layer learns 96 filters: edges, colours, frequencies. <span class="cite">L03a p.7</span>

*Why it matters:* Same output-size formula as lecture 2. It is a standard calculation question.

### 1.3 Padding, stride and channels (L03a p.8)

**padding, stride, channels**: Padding <code>p</code>: zeros around the input. Stride <code>s</code>: step of the kernel (7 × 7 input, 3 × 3 kernel, <code>s = 2</code> → 3 × 3 output). Channels: a kernel spans all <code>C<sub>in</sub></code> input channels (<code>m × m × C<sub>in</sub></code>); <code>M</code> filters → <code>M</code> output channels. An RGB 6 × 6 × 3 input with a 3 × 3 × 3 kernel gives one 4 × 4 feature map. <span class="cite">L03a p.8</span>

*Why it matters:* One filter always gives one feature map, however many input channels it spans.

### 1.4 Worked example: an edge- detecting filter (L03a p.9)

**edge-detecting filter** (worked example): Input 5 × 5 with rows <code>0 0 10 10 10</code>, kernel 3 × 3 with rows <code>−1 0 1</code>. Top-left output: 3 rows × (−1·0 + 0·0 + 1·10) = 30. The output is <code>30 30 0</code> in every row: large where the brightness changes. “Learned, not designed: CNNs find such filters by backpropagation.” <span class="cite">L03a p.9</span>

*Why it matters:* Shows what a filter does numerically; first-layer filters of a trained CNN are often edge detectors.

### 1.5 Pooling (L03a p.10)

**pooling** (max · average): Max pooling 2 × 2 takes the largest value in each window (4 × 4 → 2 × 2: <code>6 5 / 3 8</code>). “Pooling halves resolution and adds robustness to small shifts.” Average pooling takes the mean (it blurs). Pooling layers have no learnable parameters. <span class="cite">L03a p.10</span>

*Why it matters:* Pooling is the downsampling step you will meet again in the U-Net encoder <span class="cite">p.35</span>.

### 1.6 From alexnet to resnet (L03a p.11)

**from AlexNet to ResNet** (ILSVRC trends): ImageNet (ILSVRC) top-5 error falls from 15.3 % (AlexNet, 2012) to 3.6 % (ResNet, 2015). AlexNet: five convolutional and three fully connected layers, split over two GPUs. Three trends: <strong>1 deeper</strong> (8 → 16–19 → 152 layers), <strong>2 smaller filters</strong> (11 × 11 → stacks of 3 × 3), <strong>3 easier to optimise</strong> (ReLU, batch norm, skip connections). <span class="cite">L03a p.11</span>

*Why it matters:* Know the three trends. They set up the question of how to optimise very deep networks.

### 1.7 Residual networks (L03a p.12)

**residual network** (y = F(x) + x): Residual block <code>y = F(x) + x</code>. Plain networks on CIFAR-10: the deeper one has higher training <em>and</em> test error. “Degradation, not overfitting: deeper plain networks are harder to optimise.” Fix: learn a residual <code>F(x)</code>; identity shortcuts make the identity easy and let gradients flow. Used in Transformers, diffusion U-Nets and FR (face recognition) backbones. <span class="cite">L03a p.12</span>

*Why it matters:* Higher <em>training</em> error is the clue that it is not overfitting. A frequent exam trap.

### 1.8 Why skip connections help: the gradient (L03a p.13)

**why skip connections help the gradient** (I + ∂a/∂y): Plain: <code>∂L/∂W<sub>ℓ</sub> = ∂L/∂y<sub>L</sub> · Π<sub>j</sub> ∂y<sub>j</sub>/∂y<sub>j−1</sub> · ∂y<sub>ℓ+1</sub>/∂W<sub>ℓ</sub></code>. ResNet <code>y<sub>ℓ</sub> = y<sub>ℓ−1</sub> + a<sub>ℓ</sub></code>: each factor becomes <code>I + ∂a<sub>j</sub>/∂y<sub>j−1</sub></code>. “The identity I keeps each factor near 1: no vanishing gradient, even when ∂a/∂y is small. Exploding is still possible.” <span class="cite">L03a p.13</span>

*Why it matters:* Same “+1” as ∂y/∂x = ∂F/∂x + 1 in lecture 2.

### 1.9 Resnet in detail: depth and bottlenecks (L03a p.14)

**ResNet depth and bottleneck** (ResNet-50/100): Bottleneck: 1 × 1 reduce → 3 × 3 → 1 × 1 expand “keeps deep networks affordable”. Parameters: ResNet-18 11.7 M, 34: 21.8 M, 50: 25.6 M, 101: 44.5 M, 152: 60.2 M. “ResNet-50/100 variants are common face-recognition backbones.” <span class="cite">L03a p.14</span>

*Why it matters:* These are the backbones that turn an aligned face into a 512-D vector in section 3.

## 2. Vision Transformers and self-attention

### 2.1 Vision transformers: an idea from nlp (L03a p.15)

**Transformer, from NLP** (attention only): 2014: attention for translation (Bahdanau et al.). 2017: Vaswani et al., “Attention Is All You Need”: attention only, no recurrence. BERT uses the encoder, GPT the decoder. Why it replaced RNNs: RNNs read word by word (slow to train; early words fade over long sentences). “Self-attention looks at all words at once”: every word can use every other word, and all positions are computed in parallel on a GPU. <span class="cite">L03a p.15</span>

*Why it matters:* Parallel computation and long-range context are the two selling points.

**Vision Transformer (ViT)** (CNN vs ViT): 2020: “An image is worth 16 × 16 words”: the same encoder, with image patches as words. CNN: built-in bias locality and translation; local view that grows with depth; moderate data need; used for FR backbones. ViT: few assumptions; <strong>global from layer 1</strong>; large data need; used in DINO and CLIP. Four steps: ① cut into patches → ② embed as tokens → ③ Transformer encoder blocks → ④ &#91;CLS&#93; token → prediction or embedding. <span class="cite">L03a pp.15, 17</span>

*Why it matters:* The trade-off is bias versus data: fewer assumptions need more data.

### 2.2 Step 1: image tokenisation (L03a p.18)

```figure
Vision Transformer: from image to tokens to the encoder <span class="cite">L03a pp.18–20</span>
flowchart LR
  I["image H × W"] --> P["P × P patches, N = HW / P²"] --> E["linear patch embedding + position embedding + class token"] --> T["12 × encoder block (ViT-Base/16, D = 768)"] --> C["class token → head"]
```

**image tokenisation** (N = HW / P²): Cut the image into non-overlapping <code>P × P</code> patches and flatten each. Tokens <code>N = HW / P²</code>, numbers per patch <code>P·P·C</code>. 224 × 224, P = 16: 196 tokens, 768 numbers. 112 × 112 face, P = 16: 49 tokens, 768. 112 × 112, P = 8: 196 tokens, 192. “Smaller patches give more detail but more tokens (cost ∝ N²).” <span class="cite">L03a p.18</span>

*Why it matters:* The token count drives the cost of attention (see below).

**quadratic cost of attention** (N²): Attention weights grow with the square of the token count: 197 × 197 ≈ 39 k per head and layer in ViT-Base. “Doubling the resolution quadruples the tokens.” Smaller patches give more detail but more tokens (cost ∝ N²). <span class="cite">L03a pp.18, 20</span> Cost “grows with the square of the number of tokens” <span class="cite">p.21</span>.

*Why it matters:* A key trade-off against CNNs: more detail means more tokens, and the cost grows with the square.

### 2.3 Step 2: patch embeddings and positions (L03a p.19)

**patch embeddings, positions, &#91;CLS&#93;** (z₀): <code>z₀ = &#91;x<sub>cls</sub>; x₁E; …; x<sub>N</sub>E&#93; + E<sub>pos</sub></code>. One shared projection <code>E ∈ ℝ<sup>768×D</sup></code> (D = 768 in ViT-Base). 196 patches + 1 &#91;CLS&#93; = 197 tokens × 768; a batch is B × 197 × 768. “Why positions? Attention ignores order; without E<sub>pos</sub> the model would not know where a patch came from.” In code, steps 1 + 2 are one convolution: <code>Conv2d(3, 768, kernel&#95;size=16, stride=16)</code>. The &#91;CLS&#93; token is a learned token that collects the whole image. <span class="cite">L03a p.19</span>

*Why it matters:* The &#91;CLS&#93; output is what DINO, CLIP and face models use as the image embedding.

### 2.4 Step 3: the transformer encoder block (L03a p.20)

```figure
One Transformer encoder block <span class="cite">L03a p.20</span>
flowchart LR
  Z["z"] --> LN1["LN"] --> MSA["multi-head self-attention"] --> A1(("+")) --> LN2["LN"] --> MLP["MLP (GELU)"] --> A2(("+")) --> O["z_out"]
  Z --> A1
  A1 --> A2
```

**Transformer encoder block** (MSA + MLP): Two sub-layers, each with a residual: <code>z′ = z + MSA(LN(z))</code>, <code>z<sub>out</sub> = z′ + MLP(LN(z′))</code>. MSA = multi-head self-attention, LN = layer norm, MLP uses GELU. ViT-Base/16: 12 blocks × 12 heads, D = 768, ≈ 86 M parameters. “Repeat 12×; the shape stays 197 × 768.” <span class="cite">L03a p.20</span>

*Why it matters:* Residual connections again, as in the ResNet block of part 1 <span class="cite">p.12</span>.

### 2.5 Step 4: self-attention (L03a p.21)

```figure
Self-attention step by step <span class="cite">L03a p.21</span>
flowchart LR
  X["X: n × d_model"] --> QKV["Q, K, V = XW: n × d_k"] --> S["S = QKᵀ: n × n"] --> SC["scale by √d_k"] --> A["softmax row by row"] --> Z["Z = AV"]
```

**self-attention** (softmax(QKᵀ/√d&#95;k) V): <code>Attention(Q, K, V) = softmax(QKᵀ / √d<sub>k</sub>) V</code>. Global: every token attends to every other token in one layer. Multi-head: several attention patterns in parallel. Seven steps: input X (n × d<sub>model</sub>) · Q, K, V = XW (n × d<sub>k</sub>) · S = QKᵀ (n × n) · scale by √d<sub>k</sub> · A = softmax row by row (rows sum to 1) · Z = AV (n × d<sub>v</sub>) · Y = ZW<sub>O</sub> (n × d<sub>model</sub>). <span class="cite">L03a pp.21, 23</span>

*Why it matters:* Two stages: first decide which tokens are relevant (query–key), then retrieve and combine their values.

### 2.6 Query, key and value: the intuition (L03a p.22)

**query, key, value** (q · k · v): Query: what am I looking for? Key: what do I offer, what am I about? Value: what information do I pass on? <code>q = xW<sub>Q</sub>, k = xW<sub>K</sub>, v = xW<sub>V</sub></code>: the same three matrices for every token. Keys are compared with the query to measure relevance; values are mixed into the output, weighted by relevance. Example for “cat”: new cat = 0.07·v<sub>The</sub> + 0.62·v<sub>cat</sub> + 0.31·v<sub>escaped</sub>. <span class="cite">L03a p.22</span>

*Why it matters:* “Query asks, keys answer, values are delivered.” Keys and queries need the same dimension because they are compared by a dot product <span class="cite">p.27</span>.

### 2.7 Self-attention step 6: scale the scores (L03a p.30)

**scaling by √d&#95;k**: Raw dot products grow when the query and key dimensions grow. Divide by <code>√d<sub>k</sub></code> to keep the scores in range. “Without scaling, large scores make the softmax put almost all weight on one token, and the gradients become very small.” Example row “cat”: scores <code>(0, 3, 2)</code>; unscaled softmax <code>(0.04, 0.71, 0.26)</code>; scaled <code>(0, 2.12, 1.41)</code> → <code>(0.07, 0.62, 0.31)</code>. <span class="cite">L03a p.30</span>

*Why it matters:* Same idea as the saturating softmax in lecture 2: peaky softmax gives tiny gradients.

### 2.8 Self-attention step 7: softmax (L03a p.31)

**attention weights and aggregation** (A, Z = AV): Softmax per row: <code>a<sub>ij</sub> = e<sup>s<sub>ij</sub></sup> / Σ<sub>j</sub> e<sup>s<sub>ij</sub></sup></code>. Row “cat” <code>(0.07, 0.62, 0.31)</code>: 7 % on “The”, 62 % on itself, 31 % on “escaped”. Aggregate: <code>z<sub>cat</sub> = 0.07·(1, 0) + 0.62·(0, 1) + 0.31·(1, 0) = (0.38, 0.62)</code>. A weighted average of the values: a new, context-aware representation of each token. <span class="cite">L03a pp.31–32</span>

*Why it matters:* Check the hand calculation: row sum 1.00 and output between the values.

### 2.9 Self-attention step 8: weighted sum of values (L03a p.32)

**multi-head and output projection** (W&#95;O): <code>Z</code> has <code>d<sub>v</sub></code> numbers per token. A learned <code>W<sub>O</sub></code> (d<sub>v</sub> × d<sub>model</sub>) maps back to the input dimension. With h heads: <code>O = Concat(Z₁, …, Z<sub>h</sub>) W<sub>O</sub></code>. Same size as X, so the residual <code>X + O</code> works. Real ViT-Base / BERT: 768 instead of 6, <code>d<sub>k</sub> = 64</code> instead of 2, 12 heads. <span class="cite">L03a pp.32–33</span>

*Why it matters:* Output shape = input shape is what allows stacking 12 blocks.

### 2.10 Self-attention on image patches (L03a p.34)

**self-attention on image patches** (t1, t2, t3): 3 tokens, D = 2: t1 = left eye (1, 0), t2 = mouth (0, 1), t3 = right eye (1, 1). Simplification W<sub>Q</sub> = W<sub>K</sub> = W<sub>V</sub> = I, √D = 1.41. Row t3: scores 1, 1, 2 → ÷ 1.41 → 0.71, 0.71, 1.41 → softmax (0.25, 0.25, 0.50) → output (0.75, 0.75). “Similar tokens attend to each other”; every output mixes all tokens: global context in one layer. <span class="cite">L03a p.34</span>

*Why it matters:* The same recipe on real patches. Know it for a calculation question.

## 3. U-Net, open-set recognition and embedding spaces

### 3.1 U-NET: encoder–decoder with skip connections (L03a p.35)

**U-Net** (encoder–decoder + skips): Encoder (contracting path, a CNN): conv, conv, pool; channels double (64 → 1024), resolution halves; captures context. Decoder (expanding path): up-convolutions halve the channels and double the resolution back. <strong>Skip connections</strong> concatenate encoder features at each scale with the decoder, “restoring the detail lost by pooling”. Output: a 1 × 1 convolution gives one prediction per pixel: segmentation, or the noise in a diffusion model (Ronneberger et al., 2015). <span class="cite">L03a p.35</span>

*Why it matters:* The U-Net is the diffusion backbone of lecture 6: “Stable Diffusion → latent-space U-Net + cross-attention to text” <span class="cite">L03a p.37</span>.

### 3.2 Upsampling, and U-NETS in this course (L03a p.36)

**transposed convolution** (upsampling): Each input pixel paints a learned kernel into a larger output, which increases the spatial resolution: <code>out = (n − 1)s − 2p + m</code> (n input size, s stride, p padding, m kernel size). Example <code>s = 2, m = 2</code>: <code>(2 − 1)·2 + 2 = 4</code>, 2 × 2 → 4 × 4. Alternative: nearest-neighbour upsampling + convolution avoids checkerboard artefacts (Odena et al.). <span class="cite">L03a p.36</span>

*Why it matters:* How decoders grow the image back.

### 3.3 From architectures to representations (L03a p.40)

**architecture versus representation**: “An architecture answers: How do we process the data (e.g., an image)? A representation answers: What information should the network preserve?” <span class="cite">L03a p.40</span>

*Why it matters:* Part 1 was the first question; the rest of the lecture is the second.

### 3.4 From classification to recognition (L03b p.2)

**closed-set, verification, identification** (open-set): <strong>Closed-set classification</strong>: “Which of my K people?”; output class probabilities; no new people. <strong>Verification (1:1)</strong>: “Same person?”; similarity + threshold; new people yes (phone unlock, border gate). <strong>Identification (1:N)</strong>: “Who is this, if anyone?”; ranked gallery matches; new people yes (watch-list search). Key idea: train a network on known people, “then throw away the classifier and keep the features”; new people are compared by the distance between feature vectors. <span class="cite">L03b p.2</span>

*Why it matters:* “Recognition is open-set”: the test people are not the training people.

### 3.5 Embedding spaces and feature geometry (L03b p.3)

**embedding space and cosine decision** (cos θ &gt; τ): Embedding <code>f(x) ∈ ℝ<sup>d</sup></code>, <code>d = 512</code>, <code>‖f(x)‖ = 1</code> (on a hypersphere). Decision: same person ⇔ <code>cos θ &gt; τ</code>. Example <code>a = (0.6, 0.8), b = (0.8, 0.6)</code>: <code>cos θ = 0.6·0.8 + 0.8·0.6 = 0.96 &gt; τ</code> → same person. Good embedding: “small angle for the same person, large angle for different people, whatever the pose or light.” <span class="cite">L03b p.3</span>

*Why it matters:* For unit vectors the dot product is the cosine, so comparing faces is one dot product.

### 3.6 Backbones for faces and bodies (L03b p.4)

**backbones for faces and bodies** (alignment · embedding head): ResNet-50/100 (iResNet): face recognition (ArcFace), popular choice. VGG-16 (VGGFace): early deep face recognition, large, simple. MobileFaceNet: phones and edge devices, ≈ 1 M parameters. Vision Transformer: large-scale recognition, foundation models, needs much data. Part-based re-ID nets: bodies, person re-identification. Face-specific design: alignment (5 landmarks → 112 × 112 crop); embedding head BN → dropout → FC (512) → BN; L2 normalisation to compare by cosine; training on millions of images of ≈ 10⁵ identities. <span class="cite">L03b p.4</span>

*Why it matters:* “Same building blocks as part one”: a ResNet or ViT plus alignment and a head gives a 512-D vector.

## 4. Metric learning and margin-based losses

### 4.1 Contrastive and triplet loss (L03b p.6)

**contrastive loss** (pairs): “Pulls genuine pairs together and pushes impostor pairs apart until they are at least a margin m apart.” <code>L = y·d² + (1 − y)·max(0, m − d)²</code>, with <code>y = 1</code> same person, <code>y = 0</code> different, <code>d</code> the distance of the pair. <span class="cite">L03b p.6</span>

*Why it matters:* Genuine pairs are always pulled; impostor pairs only if closer than m.

**triplet loss and mining** (FaceNet): <code>L = max(0, ‖f(a) − f(p)‖² − ‖f(a) − f(n)‖² + α)</code>: anchor a, positive p (same person), negative n (other person), margin α e.g. 0.2. “Pull the positive in, push the negative out, until the gap is at least α.” Example <code>0.5 − 0.6 + 0.2 → L = 0.1</code>. Mining: most triplets are easy (L = 0); choose hard or semi-hard negatives. <span class="cite">L03b p.6</span>

*Why it matters:* Pair and triplet losses “need careful sampling”; margin-based softmax avoids that <span class="cite">p.6</span>.

### 4.2 Margin-based softmax losses (L03b p.7)

**margin-based softmax overview** (SphereFace · CosFace · ArcFace): Logit of the true class. Softmax: <code>W·x + b</code>, no margin. SphereFace (2017): <code>‖x‖·cos(mθ)</code>, multiplies the angle. CosFace (2018): <code>s·(cos θ − m)</code>, margin on the cosine, <code>m ≈ 0.35</code>. ArcFace (2019): <code>s·cos(θ + m)</code>, margin on the angle, <code>m = 0.5</code>. Training: one class per identity. Testing: drop the classifier, compare the normalised features by cosine. <span class="cite">L03b p.7</span>

*Why it matters:* Memorise the three formulas and where the margin sits: angle (Sphere, Arc) or cosine (Cos).

**ArcFace loss**: <code>L = −log e<sup>s·cos(θ<sub>y</sub> + m)</sup> / (e<sup>s·cos(θ<sub>y</sub> + m)</sup> + Σ<sub>j≠y</sub> e<sup>s·cos θ<sub>j</sub></sup>)</code>, where <code>θ<sub>j</sub></code> is the angle between the feature and class centre j, and <code>s = 64</code>. “Margin-based softmax: logits are cosines; a margin on the true class makes every identity a compact cluster.” <span class="cite">L03b p.7</span>

*Why it matters:* Only the numerator’s true-class angle gets the margin; the other classes keep s·cos θ<sub>j</sub>.

### 4.3 Margin loss step 1: cross-entropy (L03b p.8)

**step 1: cross-entropy over identities**: <code>L = −log p<sub>y</sub>, p<sub>y</sub> = e<sup>z<sub>y</sub></sup> / Σ<sub>j</sub> e<sup>z<sub>j</sub></sup>, z<sub>j</sub> = W<sub>j</sub>ᵀx + b<sub>j</sub></code>. Train a face recogniser as a classifier with one class per training identity. “It separates the training identities, but nothing forces features of one person to be compact.” <span class="cite">L03b p.8</span>

*Why it matters:* Start of the five-step derivation; remember the problem at each step.

### 4.4 Margin loss step 2: the logit as an angle (L03b p.9)

**step 2: logit as an angle**: <code>z<sub>j</sub> = W<sub>j</sub>ᵀx + b<sub>j</sub> = ‖W<sub>j</sub>‖ ‖x‖ cos θ<sub>j</sub> + b<sub>j</sub></code>. The logit depends on three things: the length of W, the length of x, and the angle. Problem: “the loss can drop just by making ‖x‖ larger, without moving the feature closer to its class.” <span class="cite">L03b p.9</span>

*Why it matters:* Lengths can lower the loss without improving the angle; so remove them.

### 4.5 Margin loss step 3: normalise (L03b p.10)

**step 3: normalise**: <code>b<sub>j</sub> = 0, ‖W<sub>j</sub>‖ = 1, ‖x‖ = 1 ⇒ z<sub>j</sub> = cos θ<sub>j</sub></code>. The prediction depends only on the angle. Decision boundary for two classes: <code>cos θ₁ = cos θ₂</code>. Problem: “logits lie in &#91;−1, 1&#93;, so the softmax cannot become confident.” <span class="cite">L03b p.10</span>

*Why it matters:* Normalised softmax: only angles matter, but the logits are too small.

### 4.6 Margin loss step 4: scale by s (L03b p.11)

**step 4: scale by s** (cosine softmax): <code>z<sub>j</sub> = s·cos θ<sub>j</sub>, s = 64</code>: features live on a hypersphere of radius s. The softmax can now become confident. This is the normalised (cosine) softmax loss. Problem: “a sample counts as solved as soon as its class wins, even if it is still far from its class centre.” <span class="cite">L03b p.11</span>

*Why it matters:* Loose samples get no pressure; this is what the margin fixes.

### 4.7 Margin loss step 5: add a margin (L03b p.12)

```figure
Margin-based softmax: penalise only the true class <span class="cite">L03b p.12</span>
flowchart LR
  F["feature x, class weights W"] --> N["normalise both: logit = cos θ"] --> M["true class: s·(cos(m₁θ_y + m₂) − m₃); others: s·cos θ_j"] --> CE["cross-entropy"]
```

**step 5: add a margin** (m₁, m₂, m₃): <code>z<sub>y</sub> = s(cos(m₁θ<sub>y</sub> + m₂) − m₃)</code>, <code>z<sub>j</sub> = s·cos θ<sub>j</sub></code> for <code>j ≠ y</code>. Penalise only the true class: its logit is made smaller, so it must win by a gap. SphereFace: m₁ multiplies the angle. ArcFace: <code>cos(θ<sub>y</sub> + m)</code>, <code>m = 0.5</code>. CosFace: <code>cos θ<sub>y</sub> − m</code>, <code>m = 0.35</code>. Result: compact identities, gaps between them. <span class="cite">L03b p.12</span>

*Why it matters:* “The true class must win by a gap, which pulls each identity together.” <span class="cite">p.12</span> This single formula covers all three losses.

### 4.8 What the margin does to the embedding (L03b p.13)

**what the margin does to the embedding** (compact classes with gaps): Without margin, classes touch at the boundary; with margin, each identity is compact and separated by gaps (8 identities, 2-D features; softmax versus CosFace m = 0, 0.1, 0.2). “Compact classes with gaps generalise to new people: an unseen identity lands in a gap, not on top of another person.” Exercise 3 compares softmax, CosFace and ArcFace on CelebA. <span class="cite">L03b p.13</span>

*Why it matters:* This is the open-set argument: the gaps are what let the embedding handle people not seen in training.

## 5. Self-supervised and language–image pretraining

### 5.1 SIMCLR: learning by comparing views (L03b p.15)

**SimCLR and InfoNCE** (contrastive learning): 1 Two random augmentations of one image → a positive pair. 2 Encoder f (ResNet) → h, projection head g → z. 3 Pull the two views together, push the other <code>2N − 2</code> images in the batch apart. 4 Keep the encoder f, drop g, fine-tune or use as features. <code>ℓ<sub>i,j</sub> = −log exp(sim(z<sub>i</sub>, z<sub>j</sub>)/τ) / Σ<sub>k≠i</sub> exp(sim(z<sub>i</sub>, z<sub>k</sub>)/τ)</code>. “Two views of one image attract, all other images repel. No labels needed.” <span class="cite">L03b p.15</span>

*Why it matters:* InfoNCE is softmax cross-entropy over similarities; the positive plays the role of the true class.

### 5.2 Augmentations decide what "the same" means (L03b p.16)

**augmentations decide what “the same” means**: Objects: random crop + colour distortion work best. Faces and bodies: augmentations must keep the identity; “strong colour changes can remove skin tone and hurt fairness”. Synthetic data: render the same identity under controlled pose and light for clean positive pairs. “The augmentations are the supervision.” <span class="cite">L03b p.16</span>

*Why it matters:* Connects to lecture 2: only label-preserving transformations. Synthetic data is revisited in lecture 7.

### 5.3 MOCO and DINO (L03b p.17)

**MoCo and DINO** (momentum encoder): <strong>MoCo</strong>: negatives from a queue of past batches, encoded by a slowly updated momentum encoder: many negatives without huge batches. <strong>DINO</strong>: self-distillation; a student matches the teacher’s output on other crops; centering and sharpening prevent collapse. “Momentum (EMA) encoders are the shared trick: they give stable targets, with (MoCo) or without (DINO) negatives.” <span class="cite">L03b p.17</span>

*Why it matters:* The only difference to remember: MoCo uses negatives, DINO does not.

### 5.4 CLIP: language–image pretraining (L03b p.18)

```figure
CLIP: contrastive language–image pretraining <span class="cite">L03b p.18</span>
flowchart LR
  I["image"] --> IE["image encoder (ResNet or ViT)"] --> PI["projected, L2-normalised"]
  T["text"] --> TE["text encoder (Transformer)"] --> PT["projected, L2-normalised"]
  PI --> S["N × N cosine similarities, true pairs on the diagonal"]
  PT --> S
  S --> L["symmetric InfoNCE loss"]
```

**CLIP** (language–image pretraining): 400 M image–text pairs from the web. Image encoder: ResNet or ViT (best ViT-L/14); text encoder: Transformer. Both projected and L2-normalised to one shared space. Batch of <code>N = 32,768</code> pairs: <code>N × N</code> cosine similarities; the diagonal holds the true pairs. Loss: symmetric InfoNCE (image → text and text → image), learned temperature. “Versus SimCLR: the positive is the caption, not an augmented copy.” <span class="cite">L03b p.18</span>

*Why it matters:* “CLIP = contrastive learning between images and their captions.” <span class="cite">p.18</span>

### 5.5 CLIP in practice: zero- shot and uses (L03b p.19)

**zero-shot classification with CLIP**: 1 Write one prompt per class: “a photo of a {class}”. 2 Encode the prompts (text encoder) and the image (image encoder). 3 Predict the class whose prompt is most similar to the image. Result: 76.2 % zero-shot on ImageNet (ViT-L/14@336), on par with a supervised ResNet-50, without any ImageNet labels. Course use: the CLIP text encoder gives the 77 × 768 tokens for Stable Diffusion cross-attention (lecture 6). <span class="cite">L03b p.19</span>

*Why it matters:* Caution on the slide: CLIP is trained on uncurated web data and the paper reports demographic biases; “measure before use on people”.

### 5.6 What emerges, and why it matters for human data (L03b p.20)

**pretraining on human data** (fewer labels, not fewer people): “Pretrain without labels” on many unlabelled faces or bodies, then fine-tune with a small labelled set. “Fewer labels, not fewer people: unlabelled web images of people are still personal data, often without consent.” Synthetic alternative: pretrain on synthetic humans: no real identities, full control (lectures 7–8). <span class="cite">L03b p.20</span>

*Why it matters:* The privacy framing is graded course content, not small talk.

## 6. Numbers to memorise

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

## 7. Exercises

Answer before you open the lesson; bring your answers to the chat.

```exam
[easy] <strong>Explain.</strong> Why are convolutional layers better than fully connected layers for images? Give the weight counts from the slide and the output-size formula <span class="cite">L03a pp.6–7</span>.
[easy] <strong>Describe.</strong> The four steps of a Vision Transformer (patches, embeddings, encoder, &#91;CLS&#93;) and why positions are added <span class="cite">L03a pp.17–20</span>.
[hard] <strong>Evaluate.</strong> Augmentations in contrastive learning of human data: what must they preserve, why can strong colour changes hurt fairness, and how can synthetic data give cleaner positive pairs <span class="cite">L03b p.16</span>.
[hard] <strong>Discuss.</strong> CLIP in this course: its use for Stable Diffusion, filtering, captioning and evaluating synthetic data; the cautions for zero-shot use on people; and the point “fewer labels, not fewer people” <span class="cite">L03b pp.19–20</span>.
```

## 8. Quick check

```mcq
Q: [easy] Which statement about max pooling is correct?
- It has learnable weights, like a convolution
- It halves resolution and has no learnable weights
- It doubles the resolution of the feature map
A: 2
Why: Max pooling takes the largest value per window; “pooling layers have no learnable parameters” <span class="cite">L03a p.10</span>.

Q: [hard] Deeper plain networks have higher training error. What does the ResNet fix change?
- It adds more data, so the model overfits less
- It reduces every filter size to 1 × 1
- It learns a residual F(x) and adds x as a shortcut
A: 3
Why: This is degradation, not overfitting. <code>y = F(x) + x</code> makes the identity easy and lets gradients flow <span class="cite">L03a p.12</span>.

Q: [easy] An RGB input (6 × 6 × 3) is convolved with one 3 × 3 × 3 kernel. What comes out?
- One 4 × 4 feature map
- Three 4 × 4 feature maps, one per colour channel
- One 6 × 6 × 3 feature volume
A: 1
Why: A kernel spans all C<sub>in</sub> input channels, and M filters give M output channels; one filter therefore gives one 4 × 4 feature map <span class="cite">L03a p.8</span>.
```

## 9. Further reading

Slides: lecture 03. Lesson <a href="../lessons/0003-l03-representation-learning-keywords.html">0003</a> · cheat sheet <a href="../cheat-sheets/l03-representation-learning.html">L03</a>.
