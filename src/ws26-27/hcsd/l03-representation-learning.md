---
kind: cheat
course: HCSD
lecture: 03
topic: Visual representation learning
title: Visual representation learning
page_title: L03 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0003-l03-representation-learning-keywords.html
---

<h2>Numbers to memorise</h2>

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

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>why CNNs for images</td><td>Local + shared weights + hierarchy: few parameters, shift-aware.</td><td>L03a 6</td></tr>
<tr><td>convolution</td><td>Slide a kernel; out = (W − K + 2P)/S + 1.</td><td>L03a 7</td></tr>
<tr><td>padding, stride, channels</td><td>Padding = zeros around; stride = step; M filters → M channels.</td><td>L03a 8</td></tr>
<tr><td>edge-detecting filter</td><td>Kernel (−1, 0, 1) on a step edge: 30, 30, 0.</td><td>L03a 9</td></tr>
<tr><td>pooling</td><td>Halves resolution, shift-robust, no parameters.</td><td>L03a 10</td></tr>
<tr><td>from AlexNet to ResNet</td><td>Deeper, smaller filters, easier to optimise.</td><td>L03a 11</td></tr>
<tr><td>residual network</td><td>Learn F(x), add x; degradation is an optimisation problem.</td><td>L03a 12</td></tr>
<tr><td>why skip connections help the gradient</td><td>Each factor is I + small: near 1, so no vanishing gradient.</td><td>L03a 13</td></tr>
<tr><td>ResNet depth and bottleneck</td><td>1×1 → 3×3 → 1×1; ResNet-50/100 are face backbones.</td><td>L03a 14</td></tr>
<tr><td>Transformer, from NLP</td><td>No recurrence: all tokens at once, parallel on GPU.</td><td>L03a 15</td></tr>
<tr><td>Vision Transformer (ViT)</td><td>ViT: patches as words, global view, needs more data.</td><td>L03a 15–17</td></tr>
<tr><td>image tokenisation</td><td>Tokens = HW/P²; smaller patch, more tokens.</td><td>L03a 18</td></tr>
<tr><td>patch embeddings, positions, [CLS]</td><td>Project patches, add positions, prepend [CLS]: 197 × 768.</td><td>L03a 19</td></tr>
<tr><td>Transformer encoder block</td><td>z + MSA(LN z), then + MLP(LN z′); 12 times; shape fixed.</td><td>L03a 20</td></tr>
<tr><td>query, key, value</td><td>Query asks, key answers, value is delivered.</td><td>L03a 22</td></tr>
<tr><td>self-attention</td><td>Project, compare, scale, softmax, aggregate, project back.</td><td>L03a 21–23</td></tr>
<tr><td>scaling by √d_k</td><td>Divide by √d_k: keeps softmax in a good range.</td><td>L03a 30</td></tr>
<tr><td>attention weights and aggregation</td><td>Row softmax = weights; Z = weighted sum of values.</td><td>L03a 31–32</td></tr>
<tr><td>multi-head and output projection</td><td>Concat heads, project with W_O, add the residual.</td><td>L03a 32–33</td></tr>
<tr><td>self-attention on image patches</td><td>Similarity → softmax → weighted average; rows sum to 1.</td><td>L03a 34</td></tr>
<tr><td>quadratic cost of attention</td><td>Cost ∝ N²; doubling resolution = 4× tokens.</td><td>L03a 18–21</td></tr>
<tr><td>U-Net</td><td>Down path, up path, concatenating skips; per-pixel output.</td><td>L03a 35, 37</td></tr>
<tr><td>transposed convolution</td><td>Learned upsampling: out = (n − 1)s − 2p + m.</td><td>L03a 36</td></tr>
<tr><td>architecture versus representation</td><td>Architecture = how to process; representation = what to keep.</td><td>L03a 40</td></tr>
<tr><td>closed-set, verification, identification</td><td>Closed-set K classes; verification 1:1; identification 1:N.</td><td>L03b 2</td></tr>
<tr><td>embedding space and cosine decision</td><td>Unit vector in ℝ⁵¹²; small angle = same person.</td><td>L03b 3</td></tr>
<tr><td>backbones for faces and bodies</td><td>ResNet/ViT + alignment + 512-D head + L2 norm.</td><td>L03b 4</td></tr>
<tr><td>contrastive loss</td><td>y·d² + (1 − y)·max(0, m − d)².</td><td>L03b 6</td></tr>
<tr><td>triplet loss and mining</td><td>max(0, d(a,p)² − d(a,n)² + α); needs mining.</td><td>L03b 6</td></tr>
<tr><td>margin-based softmax overview</td><td>Softmax none · Sphere cos(mθ) · Cos s(cosθ − m) · Arc s·cos(θ + m).</td><td>L03b 7</td></tr>
<tr><td>ArcFace loss</td><td>Cross-entropy on s·cosines; margin on the true angle.</td><td>L03b 7</td></tr>
<tr><td>step 1: cross-entropy over identities</td><td>Softmax + CE: separates classes, no compactness.</td><td>L03b 8</td></tr>
<tr><td>step 2: logit as an angle</td><td>Logit = lengths × cos(angle); length is a shortcut.</td><td>L03b 9</td></tr>
<tr><td>step 3: normalise</td><td>Drop bias, unit lengths: logit = cos θ, range [−1, 1].</td><td>L03b 10</td></tr>
<tr><td>step 4: scale by s</td><td>s·cos θ with s = 64: confident, but no pressure on loose samples.</td><td>L03b 11</td></tr>
<tr><td>step 5: add a margin</td><td>Shrink the true logit: win by a gap, compact classes.</td><td>L03b 12</td></tr>
<tr><td>what the margin does to the embedding</td><td>Compact classes + gaps → unseen person lands in a gap.</td><td>L03b 13</td></tr>
<tr><td>SimCLR and InfoNCE</td><td>Two views attract, others repel; keep f, drop g.</td><td>L03b 15</td></tr>
<tr><td>augmentations decide what “the same” means</td><td>Augmentations are the supervision; must keep identity.</td><td>L03b 16</td></tr>
<tr><td>MoCo and DINO</td><td>EMA encoder gives stable targets; MoCo with, DINO without negatives.</td><td>L03b 17</td></tr>
<tr><td>CLIP</td><td>Image + caption contrastive, N × N similarity matrix.</td><td>L03b 18</td></tr>
<tr><td>zero-shot classification with CLIP</td><td>One prompt per class; pick the most similar one.</td><td>L03b 19</td></tr>
<tr><td>pretraining on human data</td><td>Fewer labels, not fewer people; synthetic alternative.</td><td>L03b 20</td></tr>
</table></div>
