---
kind: cheat
course: HCSD
lecture: 02
topic: Neural network preliminaries
title: Neural network preliminaries
page_title: L02 cheat sheet
subtitle: Keywords → one line each. Page numbers refer to the PDF in <code>slides/</code>.
lesson_file: 0002-l02-neural-network-preliminaries-keywords.html
---

<h2>Numbers to memorise</h2>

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

<h2>Keywords</h2>

<div class="table-scroll"><table>
<tr><th>Keyword</th><th>One line</th><th>p.</th></tr>
<tr><td>the learning problem</td><td>Minimise a loss over weights; supervised (labels) vs unsupervised.</td><td>6</td></tr>
<tr><td>artificial neuron</td><td>σ(wᵀx + b); one neuron = one linear boundary.</td><td>7–8</td></tr>
<tr><td>XOR and the hidden layer</td><td>Linear stacks stay linear; hidden layer + non-linearity solves XOR.</td><td>9–10</td></tr>
<tr><td>activation functions</td><td>Sigmoid, tanh, ReLU, Leaky ReLU, ELU, GELU, SiLU, softmax: range + use.</td><td>11</td></tr>
<tr><td>multilayer perceptron</td><td>Dense layers; one hidden layer can approximate anything, depth is cheaper.</td><td>12–13</td></tr>
<tr><td>parameter count</td><td>Weights Σ n<sub>ℓ−1</sub>n<sub>ℓ</sub> plus biases Σ n<sub>ℓ</sub>.</td><td>13</td></tr>
<tr><td>forward pass</td><td>z = Wx + b, then activation, then output layer.</td><td>14–15</td></tr>
<tr><td>loss functions</td><td>Task decides output layer + loss: MSE, BCE, CE.</td><td>16</td></tr>
<tr><td>softmax and cross-entropy</td><td>Softmax → probabilities; CE = −log p(true class); gradient ŷ − y.</td><td>17–18</td></tr>
<tr><td>expected vs empirical risk</td><td>Expected risk is unknown; we minimise empirical risk + regulariser.</td><td>20</td></tr>
<tr><td>chain rule</td><td>Multiply local derivatives along a path; add over paths.</td><td>21</td></tr>
<tr><td>backpropagation</td><td>Forward stores values, backward multiplies local derivatives.</td><td>22</td></tr>
<tr><td>backprop by hand</td><td>∂L/∂w = (a−y)·σ′(z)·x; then w ← w − η∂L/∂w.</td><td>23–24</td></tr>
<tr><td>vanishing and exploding gradients</td><td>Product of small (or large) factors; ReLU, init, norm, skips, clipping.</td><td>25</td></tr>
<tr><td>gradient descent</td><td>Step against the gradient, scaled by the learning rate.</td><td>26–27</td></tr>
<tr><td>mini-batch SGD</td><td>Random batch gradient: cheap and noisy; epoch = N/B iterations.</td><td>28</td></tr>
<tr><td>one training iteration</td><td>Sample, forward, loss, zero grad, backward, step.</td><td>29</td></tr>
<tr><td>momentum</td><td>Running average of past gradients: faster, less zig-zag.</td><td>30–31</td></tr>
<tr><td>RMSProp</td><td>Divide the step by the root of recent squared gradients.</td><td>32, 35</td></tr>
<tr><td>Adam</td><td>m = direction, v = typical size; step ≈ η.</td><td>32–33</td></tr>
<tr><td>optimisers by hand</td><td>SGD 1.46 · momentum 2.81 · RMSProp 0.71 · Adam 0.30.</td><td>34–36</td></tr>
<tr><td>learning rate and schedules</td><td>Too small slow, too large NaN; warmup + cosine; scale η with batch.</td><td>38–39</td></tr>
<tr><td>convolution</td><td>Small shared filters slid over the image; few parameters.</td><td>44</td></tr>
<tr><td>padding, stride, channels</td><td>Padding keeps size, stride shrinks it; filter spans all input channels.</td><td>45</td></tr>
<tr><td>pooling</td><td>Halves resolution, shift-robust, no parameters.</td><td>47</td></tr>
<tr><td>from AlexNet to ResNet</td><td>Deeper, smaller filters, easier optimisation: 15.3 % → 3.6 %.</td><td>48</td></tr>
<tr><td>residual network</td><td>y = F(x) + x; the +1 keeps gradients alive.</td><td>49–50</td></tr>
<tr><td>bottleneck block</td><td>1×1 → 3×3 → 1×1 saves parameters in deep ResNets.</td><td>51</td></tr>
<tr><td>U-Net</td><td>Down path, up path, concatenating skips; per-pixel output.</td><td>52–53</td></tr>
<tr><td>transposed convolution</td><td>Learned upsampling; alternative: nearest + conv.</td><td>53</td></tr>
<tr><td>overfitting and underfitting</td><td>Underfit: both errors high. Overfit: train low, validation high.</td><td>57–58</td></tr>
<tr><td>weight decay</td><td>Add λ‖θ‖² to the loss; choose λ on validation.</td><td>58</td></tr>
<tr><td>data splits and leakage</td><td>Same person never in train and test; no test tuning; per-group error.</td><td>59</td></tr>
<tr><td>dropout</td><td>Random unit masks in training; implicit ensemble.</td><td>60</td></tr>
<tr><td>augmentation for human data</td><td>Label-preserving transforms; check demographic effects.</td><td>61</td></tr>
<tr><td>weight initialisation</td><td>Break symmetry; Xavier for tanh, He for ReLU.</td><td>64</td></tr>
<tr><td>batch normalisation</td><td>Standardise per channel, then learned scale and shift.</td><td>65</td></tr>
<tr><td>normalisation variants</td><td>BN: batch; LN: all channels; IN/GN: one channel or group.</td><td>66</td></tr>
<tr><td>reading loss curves and a training recipe</td><td>Overfit one batch first; read curves; AdamW 3·10⁻⁴.</td><td>67–68</td></tr>
</table></div>
