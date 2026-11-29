---
kind: lesson
course: HCSD
lecture: 03
topic: Visual representation learning
deck: L03
lesson: 0003
title: Visual representation learning, in 43 keywords
page_title: 0003 · Visual representation learning in keywords
subtitle: How do we turn a human image into a vector that captures identity? Architectures first (CNN, ResNet, ViT, U-Net), then how to train the vector: margin losses, SimCLR, CLIP.
win: You can explain the 43 keywords, compute a convolution, a self-attention row, a triplet loss and an ArcFace logit by hand, and say why margin-based softmax makes a face embedding work for people the network has never seen. About 70 minutes.
cheat: l03-representation-learning.html
slides: ../../slides/HCSD_Lecture03_Visual_Representation_Learning_part_01.pdf
prev: 0002-l02-neural-network-preliminaries-keywords.html
prev_title: 0002 · Neural network preliminaries
footer: <p>Something unclear? Ask me in chat. Say “I don't get X” and I'll explain it again, starting from what X builds on — step by step in Vietnamese if you ask, then in English. Next: <a href="0004-l04-vaes-keywords.html">0004 · VAEs and ELBO</a>.</p>
exam_note: The answers are not given here on purpose. Bring yours to the chat and I'll grade them the way an examiner would.
progress: yes
bank: 20
---

## 1 · Convolutions, pooling and residual networks

```keywords
cnn | why CNNs for images | locality · shared weights · hierarchy | Fully connected: every pixel connects to every neuron. <code>224 × 224 × 3 = 150,528</code> inputs × 1,000 neurons ≈ 150 M weights in one layer; no notion of neighbourhood; “not shift-aware: a face moved by a few pixels is a completely new input”. Convolutional: <strong>local</strong> (each neuron sees a small patch), <strong>shared weights</strong> (“an eye is found wherever it is”), <strong>few parameters</strong> (64 filters of 3 × 3 × 3 = 1,728 weights), <strong>hierarchy</strong> (edges → parts → whole faces). <span class="cite">L03a p.6</span> | “CNNs build in what we know about images: locality, translation and hierarchy.” Every recogniser of this lecture starts from this idea.
conv | convolution | kernel · feature map | A kernel slides over the input. “Local connectivity and weight sharing give few parameters and translation equivariance.” Output size <code>(W − K + 2P) / S + 1</code> with <code>W</code> input size, <code>K</code> kernel, <code>P</code> padding, <code>S</code> stride. Example: 5 × 5 input ∗ 3 × 3 kernel = 3 × 3 output. AlexNet’s first layer learns 96 filters: edges, colours, frequencies. <span class="cite">L03a p.7</span> | Same output-size formula as lecture 2. It is a standard calculation question.
pad | padding, stride, channels |  | Padding <code>p</code>: zeros around the input. Stride <code>s</code>: step of the kernel (7 × 7 input, 3 × 3 kernel, <code>s = 2</code> → 3 × 3 output). Channels: a kernel spans all <code>C<sub>in</sub></code> input channels (<code>m × m × C<sub>in</sub></code>); <code>M</code> filters → <code>M</code> output channels. An RGB 6 × 6 × 3 input with a 3 × 3 × 3 kernel gives one 4 × 4 feature map. <span class="cite">L03a p.8</span> | One filter always gives one feature map, however many input channels it spans.
edge | edge-detecting filter | worked example | Input 5 × 5 with rows <code>0 0 10 10 10</code>, kernel 3 × 3 with rows <code>−1 0 1</code>. Top-left output: 3 rows × (−1·0 + 0·0 + 1·10) = 30. The output is <code>30 30 0</code> in every row: large where the brightness changes. “Learned, not designed: CNNs find such filters by backpropagation.” <span class="cite">L03a p.9</span> | Shows what a filter does numerically; first-layer filters of a trained CNN are often edge detectors.
pool | pooling | max · average | Max pooling 2 × 2 takes the largest value in each window (4 × 4 → 2 × 2: <code>6 5 / 3 8</code>). “Pooling halves resolution and adds robustness to small shifts.” Average pooling takes the mean (it blurs). Pooling layers have no learnable parameters. <span class="cite">L03a p.10</span> | Pooling is the downsampling step you will meet again in the U-Net encoder <span class="cite">p.35</span>.
alexnet | from AlexNet to ResNet | ILSVRC trends | ImageNet (ILSVRC) top-5 error falls from 15.3 % (AlexNet, 2012) to 3.6 % (ResNet, 2015). AlexNet: five convolutional and three fully connected layers, split over two GPUs. Three trends: <strong>1 deeper</strong> (8 → 16–19 → 152 layers), <strong>2 smaller filters</strong> (11 × 11 → stacks of 3 × 3), <strong>3 easier to optimise</strong> (ReLU, batch norm, skip connections). <span class="cite">L03a p.11</span> | Know the three trends. They set up the question of how to optimise very deep networks.
resnet | residual network | y = F(x) + x | Residual block <code>y = F(x) + x</code>. Plain networks on CIFAR-10: the deeper one has higher training <em>and</em> test error. “Degradation, not overfitting: deeper plain networks are harder to optimise.” Fix: learn a residual <code>F(x)</code>; identity shortcuts make the identity easy and let gradients flow. Used in Transformers, diffusion U-Nets and FR (face recognition) backbones. <span class="cite">L03a p.12</span> | Higher <em>training</em> error is the clue that it is not overfitting. A frequent exam trap.
skipgrad | why skip connections help the gradient | I + ∂a/∂y | Plain: <code>∂L/∂W<sub>ℓ</sub> = ∂L/∂y<sub>L</sub> · Π<sub>j</sub> ∂y<sub>j</sub>/∂y<sub>j−1</sub> · ∂y<sub>ℓ+1</sub>/∂W<sub>ℓ</sub></code>. ResNet <code>y<sub>ℓ</sub> = y<sub>ℓ−1</sub> + a<sub>ℓ</sub></code>: each factor becomes <code>I + ∂a<sub>j</sub>/∂y<sub>j−1</sub></code>. “The identity I keeps each factor near 1: no vanishing gradient, even when ∂a/∂y is small. Exploding is still possible.” <span class="cite">L03a p.13</span> | Same “+1” as ∂y/∂x = ∂F/∂x + 1 in lecture 2.
depth | ResNet depth and bottleneck | ResNet-50/100 | Bottleneck: 1 × 1 reduce → 3 × 3 → 1 × 1 expand “keeps deep networks affordable”. Parameters: ResNet-18 11.7 M, 34: 21.8 M, 50: 25.6 M, 101: 44.5 M, 152: 60.2 M. “ResNet-50/100 variants are common face-recognition backbones.” <span class="cite">L03a p.14</span> | These are the backbones that turn an aligned face into a 512-D vector in section 3.
```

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

Q: [hard] In a ResNet each gradient factor is <code>I + ∂a/∂y</code>. What follows when ∂a/∂y is small?
- The gradient vanishes anyway, because every factor shrinks
- The gradient cannot explode either, whatever the depth
- Each factor stays near 1, so the gradient does not vanish
A: 3
Why: “The identity I keeps each factor near 1: no vanishing gradient, even when ∂a/∂y is small. Exploding is still possible” <span class="cite">L03a p.13</span>.
```

## 2 · Vision Transformers and self-attention

```keywords
transformer | Transformer, from NLP | attention only | 2014: attention for translation (Bahdanau et al.). 2017: Vaswani et al., “Attention Is All You Need”: attention only, no recurrence. BERT uses the encoder, GPT the decoder. Why it replaced RNNs: RNNs read word by word (slow to train; early words fade over long sentences). “Self-attention looks at all words at once”: every word can use every other word, and all positions are computed in parallel on a GPU. <span class="cite">L03a p.15</span> | Parallel computation and long-range context are the two selling points.
vit | Vision Transformer (ViT) | CNN vs ViT | 2020: “An image is worth 16 × 16 words”: the same encoder, with image patches as words. CNN: built-in bias locality and translation; local view that grows with depth; moderate data need; used for FR backbones. ViT: few assumptions; <strong>global from layer 1</strong>; large data need; used in DINO and CLIP. Four steps: ① cut into patches → ② embed as tokens → ③ Transformer encoder blocks → ④ &#91;CLS&#93; token → prediction or embedding. <span class="cite">L03a pp.15, 17</span> | The trade-off is bias versus data: fewer assumptions need more data.
tokenise | image tokenisation | N = HW / P² | Cut the image into non-overlapping <code>P × P</code> patches and flatten each. Tokens <code>N = HW / P²</code>, numbers per patch <code>P·P·C</code>. 224 × 224, P = 16: 196 tokens, 768 numbers. 112 × 112 face, P = 16: 49 tokens, 768. 112 × 112, P = 8: 196 tokens, 192. “Smaller patches give more detail but more tokens (cost ∝ N²).” <span class="cite">L03a p.18</span> | The token count drives the cost of attention (see below).
embed | patch embeddings, positions, &#91;CLS&#93; | z₀ | <code>z₀ = &#91;x<sub>cls</sub>; x₁E; …; x<sub>N</sub>E&#93; + E<sub>pos</sub></code>. One shared projection <code>E ∈ ℝ<sup>768×D</sup></code> (D = 768 in ViT-Base). 196 patches + 1 &#91;CLS&#93; = 197 tokens × 768; a batch is B × 197 × 768. “Why positions? Attention ignores order; without E<sub>pos</sub> the model would not know where a patch came from.” In code, steps 1 + 2 are one convolution: <code>Conv2d(3, 768, kernel&#95;size=16, stride=16)</code>. The &#91;CLS&#93; token is a learned token that collects the whole image. <span class="cite">L03a p.19</span> | The &#91;CLS&#93; output is what DINO, CLIP and face models use as the image embedding.
encoder | Transformer encoder block | MSA + MLP | Two sub-layers, each with a residual: <code>z′ = z + MSA(LN(z))</code>, <code>z<sub>out</sub> = z′ + MLP(LN(z′))</code>. MSA = multi-head self-attention, LN = layer norm, MLP uses GELU. ViT-Base/16: 12 blocks × 12 heads, D = 768, ≈ 86 M parameters. “Repeat 12×; the shape stays 197 × 768.” <span class="cite">L03a p.20</span> | Residual connections again, as in the ResNet block of part 1 <span class="cite">p.12</span>.
qkv | query, key, value | q · k · v | Query: what am I looking for? Key: what do I offer, what am I about? Value: what information do I pass on? <code>q = xW<sub>Q</sub>, k = xW<sub>K</sub>, v = xW<sub>V</sub></code>: the same three matrices for every token. Keys are compared with the query to measure relevance; values are mixed into the output, weighted by relevance. Example for “cat”: new cat = 0.07·v<sub>The</sub> + 0.62·v<sub>cat</sub> + 0.31·v<sub>escaped</sub>. <span class="cite">L03a p.22</span> | “Query asks, keys answer, values are delivered.” Keys and queries need the same dimension because they are compared by a dot product <span class="cite">p.27</span>.
attn | self-attention | softmax(QKᵀ/√d&#95;k) V | <code>Attention(Q, K, V) = softmax(QKᵀ / √d<sub>k</sub>) V</code>. Global: every token attends to every other token in one layer. Multi-head: several attention patterns in parallel. Seven steps: input X (n × d<sub>model</sub>) · Q, K, V = XW (n × d<sub>k</sub>) · S = QKᵀ (n × n) · scale by √d<sub>k</sub> · A = softmax row by row (rows sum to 1) · Z = AV (n × d<sub>v</sub>) · Y = ZW<sub>O</sub> (n × d<sub>model</sub>). <span class="cite">L03a pp.21, 23</span> | Two stages: first decide which tokens are relevant (query–key), then retrieve and combine their values.
scale | scaling by √d&#95;k |  | Raw dot products grow when the query and key dimensions grow. Divide by <code>√d<sub>k</sub></code> to keep the scores in range. “Without scaling, large scores make the softmax put almost all weight on one token, and the gradients become very small.” Example row “cat”: scores <code>(0, 3, 2)</code>; unscaled softmax <code>(0.04, 0.71, 0.26)</code>; scaled <code>(0, 2.12, 1.41)</code> → <code>(0.07, 0.62, 0.31)</code>. <span class="cite">L03a p.30</span> | Same idea as the saturating softmax in lecture 2: peaky softmax gives tiny gradients.
weights | attention weights and aggregation | A, Z = AV | Softmax per row: <code>a<sub>ij</sub> = e<sup>s<sub>ij</sub></sup> / Σ<sub>j</sub> e<sup>s<sub>ij</sub></sup></code>. Row “cat” <code>(0.07, 0.62, 0.31)</code>: 7 % on “The”, 62 % on itself, 31 % on “escaped”. Aggregate: <code>z<sub>cat</sub> = 0.07·(1, 0) + 0.62·(0, 1) + 0.31·(1, 0) = (0.38, 0.62)</code>. A weighted average of the values: a new, context-aware representation of each token. <span class="cite">L03a pp.31–32</span> | Check the hand calculation: row sum 1.00 and output between the values.
multihead | multi-head and output projection | W&#95;O | <code>Z</code> has <code>d<sub>v</sub></code> numbers per token. A learned <code>W<sub>O</sub></code> (d<sub>v</sub> × d<sub>model</sub>) maps back to the input dimension. With h heads: <code>O = Concat(Z₁, …, Z<sub>h</sub>) W<sub>O</sub></code>. Same size as X, so the residual <code>X + O</code> works. Real ViT-Base / BERT: 768 instead of 6, <code>d<sub>k</sub> = 64</code> instead of 2, 12 heads. <span class="cite">L03a pp.32–33</span> | Output shape = input shape is what allows stacking 12 blocks.
patches | self-attention on image patches | t1, t2, t3 | 3 tokens, D = 2: t1 = left eye (1, 0), t2 = mouth (0, 1), t3 = right eye (1, 1). Simplification W<sub>Q</sub> = W<sub>K</sub> = W<sub>V</sub> = I, √D = 1.41. Row t3: scores 1, 1, 2 → ÷ 1.41 → 0.71, 0.71, 1.41 → softmax (0.25, 0.25, 0.50) → output (0.75, 0.75). “Similar tokens attend to each other”; every output mixes all tokens: global context in one layer. <span class="cite">L03a p.34</span> | The same recipe on real patches. Know it for a calculation question.
cost | quadratic cost of attention | N² | Attention weights grow with the square of the token count: 197 × 197 ≈ 39 k per head and layer in ViT-Base. “Doubling the resolution quadruples the tokens.” Smaller patches give more detail but more tokens (cost ∝ N²). <span class="cite">L03a pp.18, 20</span> Cost “grows with the square of the number of tokens” <span class="cite">p.21</span>. | A key trade-off against CNNs: more detail means more tokens, and the cost grows with the square.
```

```mcq
Q: [easy] What do the query and key of two tokens decide in self-attention?
- How relevant one token is to the other
- The position of the patch in the image
- The size of the output projection
A: 1
Why: Keys are compared with the query to measure relevance; the values carry the information <span class="cite">L03a p.22</span>.

Q: [hard] Why are the scores divided by √d&#95;k before the softmax?
- To make every row of the attention matrix sum to 1
- To keep the softmax out of its peaky, tiny-gradient range
- To give the keys the same dimension as the queries
A: 2
Why: Large scores put almost all weight on one token and make gradients very small <span class="cite">L03a p.30</span>. Rows sum to 1 because of the softmax <span class="cite">p.31</span>.

Q: [easy] Compared with a CNN, which description fits a Vision Transformer?
- A local view that grows with depth and a moderate data need
- A global view from layer 1 and a large data need
- Locality and translation built in, and a large data need
A: 2
Why: ViT: few assumptions, global from layer 1, large data need; CNN: locality and translation built in, local view that grows with depth, moderate data need <span class="cite">L03a p.17</span>.

Q: [hard] In the 3-token patch example (W<sub>Q</sub> = W<sub>K</sub> = W<sub>V</sub> = I) the left eye t1 gives 40 % to itself, 40 % to the right eye t3 and 20 % to the mouth t2. Why?
- Its dot product with the mouth is 0, with itself and t3 it is 1
- Position embeddings place the mouth farthest from the left eye
- The softmax always gives the smallest weight to the middle token
A: 1
Why: Row t1 has scores (1, 0, 1) → ÷ 1.41 → (0.71, 0, 0.71) → softmax (0.40, 0.20, 0.40). “Similar tokens attend to each other” <span class="cite">L03a p.34</span>.
```

## 3 · U-Net, open-set recognition and embedding spaces

```keywords
unet | U-Net | encoder–decoder + skips | Encoder (contracting path, a CNN): conv, conv, pool; channels double (64 → 1024), resolution halves; captures context. Decoder (expanding path): up-convolutions halve the channels and double the resolution back. <strong>Skip connections</strong> concatenate encoder features at each scale with the decoder, “restoring the detail lost by pooling”. Output: a 1 × 1 convolution gives one prediction per pixel: segmentation, or the noise in a diffusion model (Ronneberger et al., 2015). <span class="cite">L03a p.35</span> | The U-Net is the diffusion backbone of lecture 6: “Stable Diffusion → latent-space U-Net + cross-attention to text” <span class="cite">L03a p.37</span>.
transp | transposed convolution | upsampling | Each input pixel paints a learned kernel into a larger output, which increases the spatial resolution: <code>out = (n − 1)s − 2p + m</code> (n input size, s stride, p padding, m kernel size). Example <code>s = 2, m = 2</code>: <code>(2 − 1)·2 + 2 = 4</code>, 2 × 2 → 4 × 4. Alternative: nearest-neighbour upsampling + convolution avoids checkerboard artefacts (Odena et al.). <span class="cite">L03a p.36</span> | How decoders grow the image back.
archrep | architecture versus representation |  | “An architecture answers: How do we process the data (e.g., an image)? A representation answers: What information should the network preserve?” <span class="cite">L03a p.40</span> | Part 1 was the first question; the rest of the lecture is the second.
openset | closed-set, verification, identification | open-set | <strong>Closed-set classification</strong>: “Which of my K people?”; output class probabilities; no new people. <strong>Verification (1:1)</strong>: “Same person?”; similarity + threshold; new people yes (phone unlock, border gate). <strong>Identification (1:N)</strong>: “Who is this, if anyone?”; ranked gallery matches; new people yes (watch-list search). Key idea: train a network on known people, “then throw away the classifier and keep the features”; new people are compared by the distance between feature vectors. <span class="cite">L03b p.2</span> | “Recognition is open-set”: the test people are not the training people.
embedding | embedding space and cosine decision | cos θ &gt; τ | Embedding <code>f(x) ∈ ℝ<sup>d</sup></code>, <code>d = 512</code>, <code>‖f(x)‖ = 1</code> (on a hypersphere). Decision: same person ⇔ <code>cos θ &gt; τ</code>. Example <code>a = (0.6, 0.8), b = (0.8, 0.6)</code>: <code>cos θ = 0.6·0.8 + 0.8·0.6 = 0.96 &gt; τ</code> → same person. Good embedding: “small angle for the same person, large angle for different people, whatever the pose or light.” <span class="cite">L03b p.3</span> | For unit vectors the dot product is the cosine, so comparing faces is one dot product.
backbones | backbones for faces and bodies | alignment · embedding head | ResNet-50/100 (iResNet): face recognition (ArcFace), popular choice. VGG-16 (VGGFace): early deep face recognition, large, simple. MobileFaceNet: phones and edge devices, ≈ 1 M parameters. Vision Transformer: large-scale recognition, foundation models, needs much data. Part-based re-ID nets: bodies, person re-identification. Face-specific design: alignment (5 landmarks → 112 × 112 crop); embedding head BN → dropout → FC (512) → BN; L2 normalisation to compare by cosine; training on millions of images of ≈ 10⁵ identities. <span class="cite">L03b p.4</span> | “Same building blocks as part one”: a ResNet or ViT plus alignment and a head gives a 512-D vector.
```

```mcq
Q: [easy] Which task answers “Who is this, if anyone?”
- Closed-set classification over K known people
- Verification (1:1) with a similarity threshold
- Identification (1:N) with ranked gallery matches
A: 3
Why: Identification compares a probe with a gallery, e.g. a watch-list search <span class="cite">L03b p.2</span>. Verification answers “same person?”.

Q: [hard] What does a U-Net skip connection do?
- Concatenates encoder features into the decoder to restore detail
- Replaces the pooling layers by fully connected layers
- Doubles the number of channels in the final layer
A: 1
Why: Skip connections concatenate encoder features at each scale with the decoder <span class="cite">L03a p.35</span>.

Q: [easy] Which backbone is listed for phones and edge devices?
- VGG-16 (VGGFace), large but simple
- ResNet-50/100 (iResNet), the popular choice
- MobileFaceNet, with about 1 M parameters
A: 3
Why: MobileFaceNet: phones and edge devices, ≈ 1 M parameters <span class="cite">L03b p.4</span>. ResNet-50/100 is the popular face-recognition choice; VGG-16 is early, large and simple.

Q: [hard] A decoder built with transposed convolutions shows checkerboard artefacts. Which alternative does the slide offer?
- Max pooling inside the decoder
- Nearest-neighbour upsampling followed by a convolution
- Removing the skip connections of the U-Net
A: 2
Why: “Alternative: nearest-neighbour upsampling + convolution avoids checkerboard artefacts (Odena et al.)” <span class="cite">L03a p.36</span>. Pooling is a downsampling step, not an upsampling one <span class="cite">p.10</span>.
```

## 4 · Metric learning and margin-based losses

```keywords
contrastive | contrastive loss | pairs | “Pulls genuine pairs together and pushes impostor pairs apart until they are at least a margin m apart.” <code>L = y·d² + (1 − y)·max(0, m − d)²</code>, with <code>y = 1</code> same person, <code>y = 0</code> different, <code>d</code> the distance of the pair. <span class="cite">L03b p.6</span> | Genuine pairs are always pulled; impostor pairs only if closer than m.
triplet | triplet loss and mining | FaceNet | <code>L = max(0, ‖f(a) − f(p)‖² − ‖f(a) − f(n)‖² + α)</code>: anchor a, positive p (same person), negative n (other person), margin α e.g. 0.2. “Pull the positive in, push the negative out, until the gap is at least α.” Example <code>0.5 − 0.6 + 0.2 → L = 0.1</code>. Mining: most triplets are easy (L = 0); choose hard or semi-hard negatives. <span class="cite">L03b p.6</span> | Pair and triplet losses “need careful sampling”; margin-based softmax avoids that <span class="cite">p.6</span>.
margins | margin-based softmax overview | SphereFace · CosFace · ArcFace | Logit of the true class. Softmax: <code>W·x + b</code>, no margin. SphereFace (2017): <code>‖x‖·cos(mθ)</code>, multiplies the angle. CosFace (2018): <code>s·(cos θ − m)</code>, margin on the cosine, <code>m ≈ 0.35</code>. ArcFace (2019): <code>s·cos(θ + m)</code>, margin on the angle, <code>m = 0.5</code>. Training: one class per identity. Testing: drop the classifier, compare the normalised features by cosine. <span class="cite">L03b p.7</span> | Memorise the three formulas and where the margin sits: angle (Sphere, Arc) or cosine (Cos).
arcface | ArcFace loss |  | <code>L = −log e<sup>s·cos(θ<sub>y</sub> + m)</sup> / (e<sup>s·cos(θ<sub>y</sub> + m)</sup> + Σ<sub>j≠y</sub> e<sup>s·cos θ<sub>j</sub></sup>)</code>, where <code>θ<sub>j</sub></code> is the angle between the feature and class centre j, and <code>s = 64</code>. “Margin-based softmax: logits are cosines; a margin on the true class makes every identity a compact cluster.” <span class="cite">L03b p.7</span> | Only the numerator’s true-class angle gets the margin; the other classes keep s·cos θ<sub>j</sub>.
ce | step 1: cross-entropy over identities |  | <code>L = −log p<sub>y</sub>, p<sub>y</sub> = e<sup>z<sub>y</sub></sup> / Σ<sub>j</sub> e<sup>z<sub>j</sub></sup>, z<sub>j</sub> = W<sub>j</sub>ᵀx + b<sub>j</sub></code>. Train a face recogniser as a classifier with one class per training identity. “It separates the training identities, but nothing forces features of one person to be compact.” <span class="cite">L03b p.8</span> | Start of the five-step derivation; remember the problem at each step.
logit | step 2: logit as an angle |  | <code>z<sub>j</sub> = W<sub>j</sub>ᵀx + b<sub>j</sub> = ‖W<sub>j</sub>‖ ‖x‖ cos θ<sub>j</sub> + b<sub>j</sub></code>. The logit depends on three things: the length of W, the length of x, and the angle. Problem: “the loss can drop just by making ‖x‖ larger, without moving the feature closer to its class.” <span class="cite">L03b p.9</span> | Lengths can lower the loss without improving the angle; so remove them.
normalise | step 3: normalise |  | <code>b<sub>j</sub> = 0, ‖W<sub>j</sub>‖ = 1, ‖x‖ = 1 ⇒ z<sub>j</sub> = cos θ<sub>j</sub></code>. The prediction depends only on the angle. Decision boundary for two classes: <code>cos θ₁ = cos θ₂</code>. Problem: “logits lie in &#91;−1, 1&#93;, so the softmax cannot become confident.” <span class="cite">L03b p.10</span> | Normalised softmax: only angles matter, but the logits are too small.
scales | step 4: scale by s | cosine softmax | <code>z<sub>j</sub> = s·cos θ<sub>j</sub>, s = 64</code>: features live on a hypersphere of radius s. The softmax can now become confident. This is the normalised (cosine) softmax loss. Problem: “a sample counts as solved as soon as its class wins, even if it is still far from its class centre.” <span class="cite">L03b p.11</span> | Loose samples get no pressure; this is what the margin fixes.
addmargin | step 5: add a margin | m₁, m₂, m₃ | <code>z<sub>y</sub> = s(cos(m₁θ<sub>y</sub> + m₂) − m₃)</code>, <code>z<sub>j</sub> = s·cos θ<sub>j</sub></code> for <code>j ≠ y</code>. Penalise only the true class: its logit is made smaller, so it must win by a gap. SphereFace: m₁ multiplies the angle. ArcFace: <code>cos(θ<sub>y</sub> + m)</code>, <code>m = 0.5</code>. CosFace: <code>cos θ<sub>y</sub> − m</code>, <code>m = 0.35</code>. Result: compact identities, gaps between them. <span class="cite">L03b p.12</span> | “The true class must win by a gap, which pulls each identity together.” <span class="cite">p.12</span> This single formula covers all three losses.
effect | what the margin does to the embedding | compact classes with gaps | Without margin, classes touch at the boundary; with margin, each identity is compact and separated by gaps (8 identities, 2-D features; softmax versus CosFace m = 0, 0.1, 0.2). “Compact classes with gaps generalise to new people: an unseen identity lands in a gap, not on top of another person.” Exercise 3 compares softmax, CosFace and ArcFace on CelebA. <span class="cite">L03b p.13</span> | This is the open-set argument: the gaps are what let the embedding handle people not seen in training.
```

```mcq
Q: [easy] In CosFace and ArcFace, to which logit is the margin applied?
- To all class logits, so the softmax is shifted
- Only to the logit of the correct identity
- Only to the logits of the wrong classes
A: 2
Why: “Penalise only the true class: its logit is made smaller, so it must win by a gap” <span class="cite">L03b p.12</span>.

Q: [hard] After normalisation the logits are cosines in &#91;−1, 1&#93;. Why is the scale s = 64 introduced?
- To add a margin between the identities
- To remove the dependence on the angle
- To let the softmax become confident
A: 3
Why: Without s the softmax cannot become confident <span class="cite">L03b p.10</span>; scaling gives a hypersphere of radius s <span class="cite">p.11</span>. The margin is added in the next step <span class="cite">p.12</span>.

Q: [easy] Which logit of the true class does SphereFace use?
- ‖x‖ · cos(mθ): the margin multiplies the angle
- s · (cos θ − m): the margin sits on the cosine
- s · cos(θ + m): the margin sits on the angle
A: 1
Why: SphereFace (2017): ‖x‖·cos(mθ), “multiplies the angle”; CosFace s·(cos θ − m); ArcFace s·cos(θ + m) <span class="cite">L03b p.7</span>.

Q: [hard] Step 2 writes the logit as <code>z<sub>j</sub> = ‖W<sub>j</sub>‖ ‖x‖ cos θ<sub>j</sub> + b<sub>j</sub></code>. Which problem does step 3 (normalise) remove?
- The logits lie in &#91;−1, 1&#93;, so the softmax cannot become confident
- A sample counts as solved as soon as its class wins
- The loss can drop just by making ‖x‖ larger, without moving closer to the class
A: 3
Why: That is the problem of step 2 <span class="cite">L03b p.9</span>; step 3 sets b<sub>j</sub> = 0, ‖W<sub>j</sub>‖ = 1, ‖x‖ = 1 <span class="cite">p.10</span>. The &#91;−1, 1&#93; problem appears after step 3 (fixed by s <span class="cite">p.11</span>), the “solved” problem after step 4 (fixed by the margin <span class="cite">p.12</span>).
```

## 5 · Self-supervised and language–image pretraining

```keywords
simclr | SimCLR and InfoNCE | contrastive learning | 1 Two random augmentations of one image → a positive pair. 2 Encoder f (ResNet) → h, projection head g → z. 3 Pull the two views together, push the other <code>2N − 2</code> images in the batch apart. 4 Keep the encoder f, drop g, fine-tune or use as features. <code>ℓ<sub>i,j</sub> = −log exp(sim(z<sub>i</sub>, z<sub>j</sub>)/τ) / Σ<sub>k≠i</sub> exp(sim(z<sub>i</sub>, z<sub>k</sub>)/τ)</code>. “Two views of one image attract, all other images repel. No labels needed.” <span class="cite">L03b p.15</span> | InfoNCE is softmax cross-entropy over similarities; the positive plays the role of the true class.
augsup | augmentations decide what “the same” means |  | Objects: random crop + colour distortion work best. Faces and bodies: augmentations must keep the identity; “strong colour changes can remove skin tone and hurt fairness”. Synthetic data: render the same identity under controlled pose and light for clean positive pairs. “The augmentations are the supervision.” <span class="cite">L03b p.16</span> | Connects to lecture 2: only label-preserving transformations. Synthetic data is revisited in lecture 7.
momentum | MoCo and DINO | momentum encoder | <strong>MoCo</strong>: negatives from a queue of past batches, encoded by a slowly updated momentum encoder: many negatives without huge batches. <strong>DINO</strong>: self-distillation; a student matches the teacher’s output on other crops; centering and sharpening prevent collapse. “Momentum (EMA) encoders are the shared trick: they give stable targets, with (MoCo) or without (DINO) negatives.” <span class="cite">L03b p.17</span> | The only difference to remember: MoCo uses negatives, DINO does not.
clip | CLIP | language–image pretraining | 400 M image–text pairs from the web. Image encoder: ResNet or ViT (best ViT-L/14); text encoder: Transformer. Both projected and L2-normalised to one shared space. Batch of <code>N = 32,768</code> pairs: <code>N × N</code> cosine similarities; the diagonal holds the true pairs. Loss: symmetric InfoNCE (image → text and text → image), learned temperature. “Versus SimCLR: the positive is the caption, not an augmented copy.” <span class="cite">L03b p.18</span> | “CLIP = contrastive learning between images and their captions.” <span class="cite">p.18</span>
zeroshot | zero-shot classification with CLIP |  | 1 Write one prompt per class: “a photo of a {class}”. 2 Encode the prompts (text encoder) and the image (image encoder). 3 Predict the class whose prompt is most similar to the image. Result: 76.2 % zero-shot on ImageNet (ViT-L/14@336), on par with a supervised ResNet-50, without any ImageNet labels. Course use: the CLIP text encoder gives the 77 × 768 tokens for Stable Diffusion cross-attention (lecture 6). <span class="cite">L03b p.19</span> | Caution on the slide: CLIP is trained on uncurated web data and the paper reports demographic biases; “measure before use on people”.
human | pretraining on human data | fewer labels, not fewer people | “Pretrain without labels” on many unlabelled faces or bodies, then fine-tune with a small labelled set. “Fewer labels, not fewer people: unlabelled web images of people are still personal data, often without consent.” Synthetic alternative: pretrain on synthetic humans: no real identities, full control (lectures 7–8). <span class="cite">L03b p.20</span> | The privacy framing is graded course content, not small talk.
```

<div class="key"><strong>Five takeaways</strong> <span class="cite">L03b p.22</span><br/>1 CNNs, ResNets, Transformers and U-Nets are the backbones; for faces, a ResNet or ViT maps an aligned crop to a 512-D embedding.<br/>2 Recognition is open-set: learn an embedding space where distance means identity, not a fixed classifier.<br/>3 Margin-based softmax (ArcFace, CosFace) is the standard way to train face embeddings; triplet loss needs careful mining.<br/>4 Self-supervised learning learns strong features without labels by comparing augmented views.<br/>5 CLIP extends contrastive learning to images and text: one embedding space for vision and language.</div>

```mcq
Q: [easy] In SimCLR, what is a positive pair?
- Two random augmentations of the same image
- An image paired with its text caption
- Two different images of the same class label
A: 1
Why: Two views of one image attract; the other 2N − 2 images repel <span class="cite">L03b p.15</span>. The caption as positive is CLIP <span class="cite">p.18</span>.

Q: [hard] How does CLIP’s positive pair differ from SimCLR’s?
- CLIP uses no negatives, only positive pairs
- The positive is the caption, not an augmented copy
- CLIP trains only the image encoder, no text encoder
A: 2
Why: “Versus SimCLR: the positive is the caption, not an augmented copy” <span class="cite">L03b p.18</span>. The N × N matrix has the true pairs on the diagonal.

Q: [easy] What gives MoCo many negatives without huge batches?
- Centering and sharpening of the teacher output
- A queue of past batches, encoded by a momentum encoder
- A projection head g that is dropped after training
A: 2
Why: MoCo: “negatives from a queue of past batches, encoded by a slowly updated momentum encoder” <span class="cite">L03b p.17</span>. Centering and sharpening prevent collapse in DINO.

Q: [hard] A team pretrains on millions of unlabelled web face images and calls it privacy-friendly because no labels are used. Which statement matches the slide?
- Fewer labels, not fewer people: the images are still personal data, often without consent
- Without labels the images carry no identity, so they stop being personal data
- Self-supervised pretraining removes real identities, as synthetic humans do
A: 1
Why: “Fewer labels, not fewer people: unlabelled web images of people are still personal data, often without consent.” Only the synthetic alternative has no real identities <span class="cite">L03b p.20</span>.
```

<h2 id="recall">6 · Keyword recall drill</h2>

<p>Cover the page. For each keyword, say the definition and why it matters, then open it to check.</p>

```recall
why CNNs for images | Local + shared weights + hierarchy: few parameters, shift-aware.
convolution | Slide a kernel; out = (W − K + 2P)/S + 1.
padding, stride, channels | Padding = zeros around; stride = step; M filters → M channels.
edge-detecting filter | Kernel (−1, 0, 1) on a step edge: 30, 30, 0.
pooling | Halves resolution, shift-robust, no parameters.
from AlexNet to ResNet | Deeper, smaller filters, easier to optimise.
residual network | Learn F(x), add x; degradation is an optimisation problem.
why skip connections help the gradient | Each factor is I + small: near 1, so no vanishing gradient.
ResNet depth and bottleneck | 1×1 → 3×3 → 1×1; ResNet-50/100 are face backbones.
Transformer, from NLP | No recurrence: all tokens at once, parallel on GPU.
Vision Transformer (ViT) | ViT: patches as words, global view, needs more data.
image tokenisation | Tokens = HW/P²; smaller patch, more tokens.
patch embeddings, positions, &#91;CLS&#93; | Project patches, add positions, prepend &#91;CLS&#93;: 197 × 768.
Transformer encoder block | z + MSA(LN z), then + MLP(LN z′); 12 times; shape fixed.
query, key, value | Query asks, key answers, value is delivered.
self-attention | Project, compare, scale, softmax, aggregate, project back.
scaling by √d&#95;k | Divide by √d&#95;k: keeps softmax in a good range.
attention weights and aggregation | Row softmax = weights; Z = weighted sum of values.
multi-head and output projection | Concat heads, project with W&#95;O, add the residual.
self-attention on image patches | Similarity → softmax → weighted average; rows sum to 1.
quadratic cost of attention | Cost ∝ N²; doubling resolution = 4× tokens.
U-Net | Down path, up path, concatenating skips; per-pixel output.
transposed convolution | Learned upsampling: out = (n − 1)s − 2p + m.
architecture versus representation | Architecture = how to process; representation = what to keep.
closed-set, verification, identification | Closed-set K classes; verification 1:1; identification 1:N.
embedding space and cosine decision | Unit vector in ℝ⁵¹²; small angle = same person.
backbones for faces and bodies | ResNet/ViT + alignment + 512-D head + L2 norm.
contrastive loss | y·d² + (1 − y)·max(0, m − d)².
triplet loss and mining | max(0, d(a,p)² − d(a,n)² + α); needs mining.
margin-based softmax overview | Softmax none · Sphere cos(mθ) · Cos s(cosθ − m) · Arc s·cos(θ + m).
ArcFace loss | Cross-entropy on s·cosines; margin on the true angle.
step 1: cross-entropy over identities | Softmax + CE: separates classes, no compactness.
step 2: logit as an angle | Logit = lengths × cos(angle); length is a shortcut.
step 3: normalise | Drop bias, unit lengths: logit = cos θ, range &#91;−1, 1&#93;.
step 4: scale by s | s·cos θ with s = 64: confident, but no pressure on loose samples.
step 5: add a margin | Shrink the true logit: win by a gap, compact classes.
what the margin does to the embedding | Compact classes + gaps → unseen person lands in a gap.
SimCLR and InfoNCE | Two views attract, others repel; keep f, drop g.
augmentations decide what “the same” means | Augmentations are the supervision; must keep identity.
MoCo and DINO | EMA encoder gives stable targets; MoCo with, DINO without negatives.
CLIP | Image + caption contrastive, N × N similarity matrix.
zero-shot classification with CLIP | One prompt per class; pick the most similar one.
pretraining on human data | Fewer labels, not fewer people; synthetic alternative.
```

<h2 id="tf">7 · True / False</h2>

<p>Click True or False. The explanation appears after you answer. Ten easy, then ten hard.</p>

```tf
T | [easy] A fully connected layer with 1,000 neurons on a 224 × 224 × 3 image has about 150 M weights. | True. 224 · 224 · 3 = 150,528 inputs × 1,000 neurons <span class="cite">L03a p.6</span>.
F | [easy] In a CNN a different filter is learned for every position in the image. | False. The same filter slides over the whole image (shared weights) <span class="cite">L03a p.6</span>.
F | [easy] Max pooling has learnable parameters. | False. Pooling layers have no learnable parameters <span class="cite">L03a p.10</span>.
F | [easy] Face recognition is closed-set: it can only recognise people seen in training. | False. “Recognition is open-set”: the embedding must also work for people never seen in training <span class="cite">L03b p.2</span>.
T | [easy] ArcFace puts the margin on the angle of the true class: cos(θ + m). | True. CosFace puts it on the cosine instead: cos θ − m <span class="cite">L03b p.7</span>.
T | [easy] Average pooling takes the mean of each window, so it blurs. | True. Max pooling takes the largest value; “average pooling takes the mean (it blurs)” <span class="cite">L03a p.10</span>.
F | [easy] From AlexNet to ResNet the trend is towards larger filters, such as 11 × 11. | False. The trend is smaller filters: 11 × 11 → stacks of 3 × 3. The other two trends: deeper, easier to optimise <span class="cite">L03a p.11</span>.
T | [easy] ResNet-50/100 variants are common face-recognition backbones. | True. “ResNet-50/100 variants are common face-recognition backbones” <span class="cite">L03a p.14</span>; the table lists ResNet-50/100 (iResNet) for ArcFace <span class="cite">L03b p.4</span>.
T | [easy] The &#91;CLS&#93; token of a ViT is a learned extra token that collects the whole image. | True. z₀ starts with the learned x<sub>cls</sub>; the slide calls it the “extra &#91;CLS&#93; token that collects the whole image” <span class="cite">L03a p.19</span>.
T | [easy] CLIP uses a Transformer as text encoder and a ResNet or a ViT as image encoder. | True. Image encoder: ResNet or ViT (best: ViT-L/14); text encoder: Transformer <span class="cite">L03b p.18</span>.
F | [hard] Without the position embedding a ViT would still know where each patch came from. | False. Attention ignores order; without E<sub>pos</sub> the model would not know <span class="cite">L03a p.19</span>.
F | [hard] Doubling the image resolution doubles the number of ViT tokens. | False. It quadruples the tokens, and the attention cost grows with their square <span class="cite">L03a p.20</span>.
T | [hard] In normalised softmax (step 3) the logits lie in &#91;−1, 1&#93;, so the softmax cannot become confident. | True. That is why the scale s is added in step 4 <span class="cite">L03b pp.10–11</span>.
F | [hard] In SimCLR the projection head g is kept after pretraining and the encoder f is dropped. | False. Keep the encoder f, drop g <span class="cite">L03b p.15</span>.
F | [hard] DINO needs negatives from a queue, like MoCo. | False. MoCo uses negatives; DINO works without them (self-distillation, centering and sharpening) <span class="cite">L03b p.17</span>.
F | [hard] Skip connections remove the risk of both vanishing and exploding gradients. | False. The identity keeps each factor near 1 (no vanishing gradient), but “exploding is still possible” <span class="cite">L03a p.13</span>.
T | [hard] Halving the patch size P at a fixed image size quadruples the number of ViT tokens. | True. N = HW/P²: a 112 × 112 face gives 49 tokens at P = 16 and 196 at P = 8, and the cost grows ∝ N² <span class="cite">L03a p.18</span>.
F | [hard] The contrastive loss keeps pushing an impostor pair apart, however far apart the two already are. | False. The impostor term is <code>max(0, m − d)²</code>: it is 0 once d ≥ m. Genuine pairs are always pulled, through <code>y·d²</code> <span class="cite">L03b p.6</span>.
T | [hard] In normalised softmax the decision boundary between two classes is where cos θ₁ = cos θ₂. | True. With b<sub>j</sub> = 0, ‖W<sub>j</sub>‖ = 1, ‖x‖ = 1 the logit is z<sub>j</sub> = cos θ<sub>j</sub>, so only the angles decide <span class="cite">L03b p.10</span>.
T | [hard] In SimCLR the augmentations are the supervision, so for faces they must keep the identity. | True. “The augmentations are the supervision”; faces and bodies: augmentations must keep the identity <span class="cite">L03b p.16</span>.
```

<h2 id="whatis">8 · What is …? <span class="cite">no options: answer aloud, then reveal</span></h2>

```whatis
[easy] a convolution, and why use it for images? | A small kernel slides over the input; output size <code>(W − K + 2P)/S + 1</code>. Local connectivity and weight sharing give few parameters and translation equivariance: 64 filters of 3 × 3 × 3 = 1,728 weights versus ≈ 150 M for a dense layer <span class="cite">L03a pp.6–7</span>.
[easy] a residual block, and why does it help? | <code>y = F(x) + x</code>: learn a residual and add the input through an identity shortcut. Each gradient factor becomes <code>I + ∂a/∂y</code>, near 1: no vanishing gradient. Plain deep networks show degradation, not overfitting <span class="cite">L03a pp.12–13</span>.
[easy] image tokenisation in a ViT? | Cut the image into non-overlapping <code>P × P</code> patches and flatten each: <code>N = HW/P²</code> tokens with <code>P·P·C</code> numbers each (224², P = 16: 196 tokens of 768 numbers). A learned projection and position embedding turn them into D-dimensional tokens, plus a &#91;CLS&#93; token <span class="cite">L03a pp.18–19</span>.
[easy] an embedding space for faces? | Each face becomes a unit vector <code>f(x) ∈ ℝ⁵¹²</code>; same person ⇔ <code>cos θ &gt; τ</code>. A good embedding has a small angle for the same person and a large angle for different people, whatever the pose or light <span class="cite">L03b p.3</span>.
[easy] the triplet loss? | <code>L = max(0, ‖f(a) − f(p)‖² − ‖f(a) − f(n)‖² + α)</code>: the anchor must be closer to the positive (same person) than to the negative (other person) by a margin α, e.g. 0.2. Most triplets are easy (L = 0), so mine hard or semi-hard negatives <span class="cite">L03b pp.6, 21</span>.
[easy] a transposed convolution, and why does a decoder need it? | Learned upsampling: each input pixel paints a learned kernel into a larger output, so the spatial resolution increases. <code>out = (n − 1)s − 2p + m</code> (n input size, s stride, p padding, m kernel size). Example <code>s = 2, m = 2</code>: <code>(2 − 1)·2 + 2 = 4</code>, 2 × 2 → 4 × 4. The U-Net decoder uses up-convolutions to double the resolution back; alternative: nearest-neighbour upsampling + convolution avoids checkerboard artefacts <span class="cite">L03a pp.35–36</span>.
[easy] max pooling versus average pooling? | Both slide a window over the feature map (2 × 2 in the example). Max pooling takes the largest value of each window (4 × 4 → 2 × 2: <code>6 5 / 3 8</code>); average pooling takes the mean and blurs. Pooling halves the resolution, adds robustness to small shifts and has no learnable parameters <span class="cite">L03a p.10</span>.
[easy] the &#91;CLS&#93; token and the position embedding in a ViT? | <code>z₀ = &#91;x<sub>cls</sub>; x₁E; …; x<sub>N</sub>E&#93; + E<sub>pos</sub></code>. &#91;CLS&#93; is an extra learned token that collects the whole image; its output is the prediction or embedding. E<sub>pos</sub> is a learned position embedding: attention ignores order, so without it the model would not know where a patch came from. Result: 196 + 1 = 197 tokens × 768 <span class="cite">L03a pp.17, 19</span>.
[easy] a U-Net? | Encoder–decoder CNN. Encoder (contracting path): conv, conv, pool; channels double (64 → 1024), resolution halves; captures context. Decoder (expanding path): up-convolutions halve the channels and double the resolution. Skip connections concatenate encoder features at each scale with the decoder, restoring the detail lost by pooling. A 1 × 1 convolution gives one prediction per pixel: segmentation, or the noise in a diffusion model <span class="cite">L03a p.35</span>.
[easy] the contrastive loss? | <code>L = y·d² + (1 − y)·max(0, m − d)²</code> with <code>y = 1</code> same person, <code>y = 0</code> different, d the distance of the pair. It pulls genuine pairs together and pushes impostor pairs apart until they are at least a margin m apart; an impostor pair already farther than m gives 0 <span class="cite">L03b p.6</span>.
[hard] self-attention, in words and with the formula? | Each token makes a query, key and value (<code>XW<sub>Q</sub>, XW<sub>K</sub>, XW<sub>V</sub></code>). Query–key dot products measure relevance, are divided by √d<sub>k</sub>, softmaxed row by row into weights, and used to average the values: <code>softmax(QKᵀ/√d<sub>k</sub>)V</code>. Global (every token sees every token) but cost grows with N² <span class="cite">L03a pp.21–23</span>.
[hard] how do we get from softmax to ArcFace? | Five steps: 1 cross-entropy over identities → 2 logit = ‖W‖‖x‖cos θ (length is a shortcut) → 3 normalise so logit = cos θ (range &#91;−1, 1&#93;, not confident) → 4 scale by s = 64 (confident, but loose samples get no pressure) → 5 add a margin to the true class: <code>cos(θ + m)</code>, m = 0.5. Result: compact identities with gaps <span class="cite">L03b pp.8–12</span>.
[hard] SimCLR and the InfoNCE loss? | Two random augmentations of one image form a positive pair; encoder f then projection head g give z. InfoNCE pulls the pair together and pushes the other <code>2N − 2</code> images in the batch apart: <code>−log exp(sim(z<sub>i</sub>, z<sub>j</sub>)/τ) / Σ<sub>k≠i</sub> exp(sim(z<sub>i</sub>, z<sub>k</sub>)/τ)</code>. No labels; keep f, drop g <span class="cite">L03b p.15</span>.
[hard] CLIP, and how is zero-shot classification done? | Contrastive pretraining on 400 M image–text pairs: image encoder (ResNet or ViT), text encoder (Transformer), one shared normalised space, symmetric InfoNCE over an N × N similarity matrix. Zero-shot: one prompt “a photo of a {class}” per class; predict the class whose prompt is most similar to the image (76.2 % on ImageNet) <span class="cite">L03b pp.18–19</span>.
[hard] why does a margin help recognition of people never seen in training? | Without margin, classes touch at the boundary. With a margin each identity is compact, separated by gaps, so an unseen identity lands in a gap, not on top of another person. The margin makes the true class win by a gap, which pulls each identity together <span class="cite">L03b pp.12–13</span>.
[hard] the difference between a CNN and a Vision Transformer, and when does it matter? | CNN: built-in bias of locality and translation; local view that grows with depth; moderate data need; used for FR backbones. ViT: few assumptions; global from layer 1; large data need; used in DINO and CLIP. Trade-off: fewer assumptions means more data, and the ViT attention cost grows with the square of the tokens <span class="cite">L03a pp.17, 20–21</span>.
[hard] multi-head attention, and why does the output projection W<sub>O</sub> exist? | Several attention patterns run in parallel (heads). Each head gives Z with d<sub>v</sub> numbers per token. <code>O = Concat(Z₁, …, Z<sub>h</sub>) W<sub>O</sub></code>, with W<sub>O</sub> learned, maps back to the input dimension d<sub>model</sub>. O has the size of X, so the residual <code>X + O</code> works and 12 blocks can be stacked. Real ViT-Base / BERT: 768, d<sub>k</sub> = 64, 12 heads <span class="cite">L03a pp.21, 32–33</span>.
[hard] the general margin form, and how do SphereFace, CosFace and ArcFace follow from it? | <code>z<sub>y</sub> = s(cos(m₁θ<sub>y</sub> + m₂) − m₃)</code> for the true class, <code>z<sub>j</sub> = s·cos θ<sub>j</sub></code> for j ≠ y. Only the true class is penalised: its logit becomes smaller, so it must win by a gap. SphereFace: m₁ multiplies the angle. ArcFace: <code>cos(θ<sub>y</sub> + m)</code>, m = 0.5, a margin on the angle. CosFace: <code>cos θ<sub>y</sub> − m</code>, m = 0.35, a margin on the cosine. Result: compact identities with gaps between them <span class="cite">L03b pp.7, 12</span>.
[hard] how do MoCo and DINO differ, and what do they share? | Shared: a slowly updated momentum (EMA) encoder that gives stable targets. MoCo: negatives from a queue of past batches, encoded by the momentum encoder: many negatives without huge batches. DINO: self-distillation without negatives; a student matches the teacher’s output on other crops; centering and sharpening prevent collapse <span class="cite">L03b p.17</span>.
[hard] “fewer labels, not fewer people”, and what is the alternative? | Pretraining without labels on many unlabelled faces or bodies, then fine-tuning with a small labelled set, saves labels. But unlabelled web images of people are still personal data, often without consent. Synthetic alternative: pretrain on synthetic humans: no real identities, full control (lectures 7–8). Synthetic data also gives clean positive pairs: the same identity under controlled pose and light <span class="cite">L03b pp.16, 20</span>.
```

<h2 id="calc">9 · Calculations</h2>

<p>Work on paper first, then open the solution.</p>

```calc
Q: [easy] Hypothetical: input width 9, kernel 3, padding 1, stride 2. Output width? Check with the slide case (7, 3, 0, 2).
S: <code>(9 − 3 + 2·1)/2 + 1 = 8/2 + 1 = 5</code>. Slide case: <code>(7 − 3 + 0)/2 + 1 = 3</code>, the 3 × 3 output <span class="cite">L03a pp.7–8</span>.

Q: [easy] Edge filter: apply the kernel with rows <code>(−1, 0, 1)</code> to the window of columns 3–5 (values <code>10, 10, 10</code> in every row). What do you get?
S: Per row: <code>−1·10 + 0·10 + 1·10 = 0</code>; three rows → 0. The windows at columns 1–3 and 2–4 give 30 (each row <code>−0 + 10</code>), so the output row is <code>30 30 0</code>: the response vanishes where the image is flat <span class="cite">L03a p.9</span>.

Q: [easy] How many times fewer weights does 64 filters of 3 × 3 × 3 have than a dense layer with 1,000 neurons on a 224 × 224 × 3 image?
S: Dense: <code>224·224·3·1000 = 150,528,000</code>. Conv: <code>64·3·3·3 = 1,728</code>. Ratio <code>150,528,000/1,728 ≈ 87,111</code>, i.e. about 87,000 times fewer <span class="cite">L03a p.6</span>.

Q: [easy] A 112 × 112 aligned face is cut into patches of 8 × 8 with 3 channels. How many tokens and how many numbers per patch? And with 16 × 16 patches?
S: P = 8: <code>(112/8)² = 14² = 196</code> tokens, <code>8·8·3 = 192</code> numbers. P = 16: <code>7² = 49</code> tokens, <code>16·16·3 = 768</code> numbers. Smaller patches mean more detail but more tokens <span class="cite">L03a p.18</span>.

Q: [easy] Unit embeddings <code>a = (0.6, 0.8)</code> and <code>c = (0.28, 0.96)</code>. Hypothetical threshold <code>τ = 0.9</code>: same person? What about the slide pair b = (0.8, 0.6)?
S: Unit check: <code>0.28² + 0.96² = 1</code>. <code>cos θ(a, c) = 0.6·0.28 + 0.8·0.96 = 0.168 + 0.768 = 0.936 &gt; 0.9</code> → same person. Slide pair a, b: <code>0.96 &gt; τ</code> → same person <span class="cite">L03b p.3</span>.

Q: [easy] Max pooling 2 × 2 (non-overlapping) on the slide input with rows <code>1 3 2 1</code>, <code>4 6 5 0</code>, <code>3 1 2 8</code>, <code>0 2 7 4</code>. Give the output. Then compute average pooling.
S: Windows: top-left (1, 3, 4, 6), top-right (2, 1, 5, 0), bottom-left (3, 1, 0, 2), bottom-right (2, 8, 7, 4). Max: <code>6 5 / 3 8</code> (as on the slide). Average: <code>(1+3+4+6)/4 = 3.5</code>, <code>(2+1+5+0)/4 = 2.0</code>, <code>(3+1+0+2)/4 = 1.5</code>, <code>(2+8+7+4)/4 = 5.25</code>, so <code>3.5 2.0 / 1.5 5.25</code>. Both halve 4 × 4 → 2 × 2; neither has parameters <span class="cite">L03a p.10</span>.

Q: [easy] Hypothetical: a transposed convolution with input size n = 4, stride s = 2, padding p = 1, kernel m = 4. Output size? Check the formula with the slide case n = 2, s = 2, p = 0, m = 2.
S: <code>out = (n − 1)s − 2p + m = (4 − 1)·2 − 2·1 + 4 = 6 − 2 + 4 = 8</code>, so 4 × 4 → 8 × 8 (resolution doubled). Slide case: <code>(2 − 1)·2 − 0 + 2 = 4</code>, 2 × 2 → 4 × 4 <span class="cite">L03a p.36</span>.

Q: [easy] Hypothetical: a convolution layer receives 64 input channels and has 128 filters of 3 × 3 (no bias). How many weights and how many output channels? Compare with the slide’s first layer (3 input channels, 64 filters).
S: A kernel spans all input channels: <code>3·3·64 = 576</code> weights per filter. 128 filters: <code>576·128 = 73,728</code> weights; M = 128 filters give 128 output channels. Slide layer: <code>64·3·3·3 = 1,728</code> weights, 64 output channels <span class="cite">L03a pp.6, 8</span>.

Q: [easy] From the ResNet table: how many times more parameters has ResNet-152 than ResNet-18, and how many million more has ResNet-101 than ResNet-50? Compare with the depth ratio 152 / 18.
S: <code>60.2 / 11.7 ≈ 5.1</code> times. <code>44.5 − 25.6 = 18.9</code> M more. Depth ratio <code>152 / 18 ≈ 8.4</code>: the parameters grow more slowly than the number of layers, in line with the bottleneck that “keeps deep networks affordable” <span class="cite">L03a pp.11, 14</span>.

Q: [easy] The ViT-Base patch embedding is <code>Conv2d(3, 768, kernel&#95;size=16, stride=16)</code> on a 224 × 224 image. Output size per side, number of tokens, and number of weights (no bias)? Compare with the matrix E.
S: Side: <code>(224 − 16 + 0)/16 + 1 = 14</code>, so 14 × 14 = 196 tokens of 768 channels. Weights: <code>768·(16·16·3) = 768·768 = 589,824</code>, the same as the entries of E ∈ ℝ<sup>768×D</sup> with D = 768: steps 1 + 2 are one convolution <span class="cite">L03a pp.18–19</span>.

Q: [hard] Self-attention row “escaped”: <code>q = (2, 3)</code>, keys The = (3, 0), cat = (0, 3), escaped = (2, 2), values (1, 0), (0, 1), (1, 0), d<sub>k</sub> = 2. Compute scores, scaled scores, weights and output.
S: Scores: <code>2·3 + 3·0 = 6</code>, <code>0 + 3·3 = 9</code>, <code>2·2 + 3·2 = 10</code>. Scaled ÷ 1.41: <code>4.24, 6.36, 7.07</code>. Softmax: <code>(0.04, 0.32, 0.64)</code> (exact 0.038, 0.318, 0.644). Output: <code>0.04·(1,0) + 0.32·(0,1) + 0.64·(1,0) = (0.68, 0.32)</code>, as on the slide <span class="cite">L03a pp.29–32</span>.

Q: [hard] Hypothetical, angles in radians: a sample has θ<sub>y</sub> = 0.6 to its own class and θ<sub>j</sub> = 1.0 to the one other class, s = 64. Compute z<sub>y</sub> for cosine softmax (no margin), ArcFace (m = 0.5) and CosFace (m = 0.35), and the loss for no margin and ArcFace.
S: z<sub>j</sub> = 64·cos 1.0 = 34.58. No margin: <code>z<sub>y</sub> = 64·cos 0.6 = 52.82</code>, loss ≈ 1·10⁻⁸ (class already wins by a lot: no pressure). ArcFace: <code>64·cos(0.6 + 0.5) = 64·cos 1.1 = 29.03</code>, loss <code>−log(e<sup>29.03</sup>/(e<sup>29.03</sup> + e<sup>34.58</sup>)) ≈ 5.55</code>. CosFace: <code>64·(0.8253 − 0.35) = 30.42</code> (loss ≈ 4.17). The margin turns a “solved” sample into one with a large loss <span class="cite">L03b pp.7, 11–12</span>.

Q: [hard] Triplet: <code>d(a,p)² = 0.5, d(a,n)² = 0.6, α = 0.2</code> (slide). Then hypothetical <code>d(a,p)² = 0.3, d(a,n)² = 0.9</code>. Contrastive, hypothetical <code>m = 1</code>: genuine pair d = 0.3 and impostor pair d = 0.4, then impostor d = 1.5.
S: Slide: <code>max(0, 0.5 − 0.6 + 0.2) = 0.1</code>. Second: <code>0.3 − 0.9 + 0.2 = −0.4</code> → 0 (easy triplet, no gradient: why mining is needed). Contrastive: genuine <code>y·d² = 0.09</code>; impostor <code>max(0, 1 − 0.4)² = 0.36</code>; impostor at 1.5: <code>max(0, 1 − 1.5)² = 0</code> (already far enough) <span class="cite">L03b p.6</span>.

Q: [hard] ViT-Base/16 on 224 × 224 has 197 tokens. How many attention weights per head and layer? What if the resolution is doubled to 448 × 448?
S: 197² = 38,809 ≈ 39 k (slide). 448/16 = 28, <code>28² = 784</code> patches + 1 &#91;CLS&#93; = 785 tokens (4× the patches). <code>785² = 616,225</code> weights, about <code>15.9 ≈ 16×</code> more. Doubling the resolution quadruples the tokens and the attention cost grows with their square <span class="cite">L03a pp.20–21</span>.

Q: [hard] Hypothetical: SimCLR batch of N = 256 images; CLIP batch N = 32,768. How many views and negatives per anchor in SimCLR? How many similarities does CLIP compute and how many are true pairs?
S: SimCLR: 2N = 512 views; each anchor is pulled to its partner and pushed from <code>2N − 2 = 510</code> others. CLIP: <code>N × N = 32,768² = 1,073,741,824</code> cosine similarities (≈ 1.07 billion), of which N = 32,768 on the diagonal are true pairs <span class="cite">L03b pp.15, 18</span>.

Q: [hard] Patch example (p.34): tokens t1 = (1, 0), t2 = (0, 1), t3 = (1, 1), W<sub>Q</sub> = W<sub>K</sub> = W<sub>V</sub> = I, √D = 1.41. Compute scores, weights and output for row t1. Which token does the left eye mostly attend to?
S: Scores: <code>t1·t1 = 1</code>, <code>t1·t2 = 0</code>, <code>t1·t3 = 1·1 + 0·1 = 1</code>. ÷ 1.41: <code>(0.71, 0, 0.71)</code>. exp: <code>(2.03, 1, 2.03)</code>, sum 5.06. Weights: <code>(0.40, 0.20, 0.40)</code>, sum 1. Output: <code>0.40·(1,0) + 0.20·(0,1) + 0.40·(1,1) = (0.80, 0.60)</code>, as on the slide. It attends equally to itself and the right eye (similar tokens), least to the mouth <span class="cite">L03a p.34</span>.

Q: [hard] Hypothetical: ViT-Base with D = 768, 12 heads, d<sub>k</sub> = d<sub>v</sub> = 64, no biases. How many weights in W<sub>Q</sub>, W<sub>K</sub>, W<sub>V</sub> of one head? Of all heads? What shape must W<sub>O</sub> have, and how many weights does the whole attention layer have? Over 12 blocks, what share of ≈ 86 M?
S: One head: <code>3·768·64 = 147,456</code>. 12 heads: <code>12·147,456 = 1,769,472</code>. Concat of 12 heads: <code>12·64 = 768</code> columns, so W<sub>O</sub> is 768 × 768 = <code>589,824</code> (output has the shape of X). Layer: <code>1,769,472 + 589,824 = 2,359,296 = 4·768²</code>. 12 blocks: <code>28,311,552 ≈ 28.3 M</code>, about <code>28.3 / 86 ≈ 33 %</code> of the ≈ 86 M total <span class="cite">L03a pp.20, 32–34</span>.

Q: [hard] Hypothetical: K = 1,000 identities, a perfect feature with cos θ<sub>y</sub> = 1 and cos θ<sub>j</sub> = 0 for the other 999 classes. Compute p<sub>y</sub> and the loss for normalised softmax without scale, then with s = 64.
S: Without s: <code>p<sub>y</sub> = e/(e + 999) = 2.718/1001.7 = 0.0027</code>, loss <code>−ln 0.0027 ≈ 5.91</code>. Even a perfect feature cannot make the softmax confident: logits lie in &#91;−1, 1&#93;. With s = 64: <code>z<sub>y</sub> = 64, z<sub>j</sub> = 0</code>, <code>p<sub>y</sub> = e<sup>64</sup>/(e<sup>64</sup> + 999)</code>, <code>e<sup>64</sup> ≈ 6.2·10²⁷</code>, loss <code>≈ 999/6.2·10²⁷ ≈ 1.6·10⁻²⁵</code> ≈ 0 <span class="cite">L03b pp.10–11</span>.

Q: [hard] Hypothetical: SimCLR with N = 2 images (4 views). For anchor i: sim(z<sub>i</sub>, z<sub>j</sub>) = 0.8 for the positive, and 0.2 and 0.0 for the two other views. Compute ℓ<sub>i,j</sub> for τ = 0.5 and for τ = 0.1.
S: The sum runs over k ≠ i: 2N − 1 = 3 views (the positive and 2N − 2 = 2 negatives). τ = 0.5: <code>e<sup>1.6</sup> = 4.95</code>, <code>e<sup>0.4</sup> = 1.49</code>, <code>e⁰ = 1</code>; sum 7.44; p = 4.95/7.44 = 0.665; <code>ℓ = −ln 0.665 ≈ 0.41</code>. τ = 0.1: <code>e⁸ = 2981</code>, <code>e² = 7.39</code>, 1; sum 2989.3; p = 0.997; <code>ℓ ≈ 0.003</code>. Same similarities, smaller τ: the positive dominates the sum <span class="cite">L03b p.15</span>.

Q: [hard] Hypothetical: U-Net on a 256 × 256 input; assume each 3 × 3 convolution keeps the size. Give resolution and channels at each encoder level. Then compute the up-convolution output size (kernel 2 × 2, s = 2, p = 0) from the 16 × 16 level.
S: Four 2 × 2 poolings: 256² (64 ch) → 128² (128) → 64² (256) → 32² (512) → 16² (1024): resolution halves, channels double. Up-convolution: <code>out = (16 − 1)·2 − 0 + 2 = 32</code>, then 32 → 64 → 128 → 256: the decoder doubles the resolution and halves the channels (1024 → 512 → … → 64) back to the input size. A 1 × 1 convolution gives one prediction per pixel <span class="cite">L03a pp.35–36</span>.
```

<h2 id="exam">10 · Exam-style questions (written)</h2>

```exam
[easy] <strong>Explain.</strong> Why are convolutional layers better than fully connected layers for images? Give the weight counts from the slide and the output-size formula <span class="cite">L03a pp.6–7</span>.
[easy] <strong>Describe.</strong> The four steps of a Vision Transformer (patches, embeddings, encoder, &#91;CLS&#93;) and why positions are added <span class="cite">L03a pp.17–20</span>.
[easy] <strong>Explain.</strong> What are query, key and value in self-attention? Which two steps does the formula <code>softmax(QKᵀ/√d<sub>k</sub>)V</code> combine <span class="cite">L03a pp.22–23</span>?
[easy] <strong>Define.</strong> Closed-set classification, verification (1:1) and identification (1:N). Which of them are open-set, and why is the embedding used instead of the classifier <span class="cite">L03b pp.2–3</span>?
[easy] <strong>Write and compute.</strong> The triplet loss. Evaluate it for <code>d(a,p)² = 0.5, d(a,n)² = 0.6, α = 0.2</code> and say which triplets are useless for training <span class="cite">L03b p.6</span>.
[easy] <strong>Explain.</strong> Pooling: max versus average pooling, what a 2 × 2 max pool does to a 4 × 4 input, what it adds, and whether it has parameters <span class="cite">L03a p.10</span>.
[easy] <strong>Describe.</strong> The ResNet bottleneck block, the parameter counts from ResNet-18 to ResNet-152, and which variants are used for face recognition <span class="cite">L03a p.14</span>.
[easy] <strong>Describe.</strong> The U-Net: encoder, decoder, skip connections and output layer, and where it is used later in this course <span class="cite">L03a pp.35–37</span>.
[easy] <strong>Write and explain.</strong> The contrastive loss: both terms, the roles of y, d and the margin m, and what happens to a genuine and to an impostor pair <span class="cite">L03b p.6</span>.
[easy] <strong>List.</strong> The backbones for faces and bodies with their use, and the face-specific design elements (alignment, embedding head, normalisation, training data) <span class="cite">L03b p.4</span>.
[hard] <strong>Derive.</strong> ArcFace from softmax cross-entropy in five steps. For each step state what changes and which problem remains <span class="cite">L03b pp.8–12</span>.
[hard] <strong>Compare.</strong> CNN versus Vision Transformer: built-in bias, field of view, data need, cost and where each is used in this course. Add what the skip connection contributes in each <span class="cite">L03a pp.12–20</span>.
[hard] <strong>Calculate.</strong> A 3-token self-attention with given <code>X, W<sub>Q</sub>, W<sub>K</sub>, W<sub>V</sub></code> and d<sub>k</sub> = 2: compute Q, K, V, S, S/√2, A and Z for one row, and explain what happens without the √d<sub>k</sub> scaling <span class="cite">L03a pp.24–32</span>.
[hard] <strong>Compare.</strong> Contrastive and triplet loss versus margin-based softmax: formulas, sampling needs, what happens at test time, and why compact classes with gaps help unseen identities <span class="cite">L03b pp.6–13</span>.
[hard] <strong>Discuss.</strong> SimCLR, MoCo, DINO and CLIP: what is the positive, where do negatives come from, and what are the privacy and fairness caveats of pretraining on web images of people <span class="cite">L03b pp.15–20</span>.
[hard] <strong>Calculate.</strong> A 112 × 112 aligned face with 8 × 8 patches in a ViT: tokens, numbers per patch, shape with &#91;CLS&#93; and size of the attention matrix per head. Repeat for 16 × 16 patches and explain the trade-off <span class="cite">L03a pp.18–21</span>.
[hard] <strong>Derive.</strong> Why do skip connections help the gradient? Write the plain and the ResNet gradient product, say what the identity I does and what can still go wrong, and why a deeper plain network shows degradation rather than overfitting <span class="cite">L03a pp.12–13</span>.
[hard] <strong>Compare.</strong> The general margin form <code>z<sub>y</sub> = s(cos(m₁θ<sub>y</sub> + m₂) − m₃)</code>: read off SphereFace, CosFace and ArcFace, say which logits get the margin and why only the true class <span class="cite">L03b pp.7, 12</span>.
[hard] <strong>Evaluate.</strong> Augmentations in contrastive learning of human data: what must they preserve, why can strong colour changes hurt fairness, and how can synthetic data give cleaner positive pairs <span class="cite">L03b p.16</span>.
[hard] <strong>Discuss.</strong> CLIP in this course: its use for Stable Diffusion, filtering, captioning and evaluating synthetic data; the cautions for zero-shot use on people; and the point “fewer labels, not fewer people” <span class="cite">L03b pp.19–20</span>.
```

## Read next

<p>Reading list <span class="cite">L03b p.23</span>. Recommended: Schroff et al., <em>FaceNet</em> (CVPR 2015); Deng et al., <em>ArcFace</em> (CVPR 2019); Chen et al., <em>SimCLR</em> (ICML 2020); Caron et al., <em>DINO</em> (ICCV 2021). Optional: Vaswani et al., <em>Attention Is All You Need</em> (NeurIPS 2017); Dosovitskiy et al., <em>ViT</em> (ICLR 2021); Liu et al., <em>SphereFace</em>; Wang et al., <em>CosFace</em>; He et al., <em>MoCo</em>; Grill et al., <em>BYOL</em>. Slides: part 1 is L03a (architectures), part 2 is L03b (embeddings, margin losses, pretraining, file <code>HCSD_Lecture03_Visual_Representation_Learning_part_02.pdf</code>). Next lecture: probabilistic models and VAEs <span class="cite">L03b p.24</span>. Then review with the <a href="../reference/l03-representation-learning.html">L03 cheat sheet</a>.</p>
