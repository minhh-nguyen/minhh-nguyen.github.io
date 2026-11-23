L = "0002-l02-neural-network-preliminaries-keywords.html"


def c(p):
    return f' <span class="cite">{p}</span>'


EXERCISE = dict(
    num="02", slug="nn-preliminaries", title="Neural network preliminaries",
    subtitle="Build the training toolkit every later exercise reuses: backprop by hand, optimisers, a residual block, augmentation, a training step and attention.",
    notebook="HCSD_Ex02_NN_Preliminaries_Student_v2.ipynb", lesson=L, lec="02", minutes="45",
    prev=("ex01-why-synthetic.html", "Exercise 01 guide"),
    next=("ex03-representation-learning.html", "Exercise 03 guide"),
    story="WP2 of Project MIRROR: before MIRROR can recognise or generate faces it needs dependable building blocks. You write a residual CNN, an optimiser step, a learning-rate schedule, augmentation and self-attention, then use them for a first proof of concept: recognising 62 CelebA training people from only 9 photos each.",
    runtime="Guide estimate: about 6 minutes on a Colab T4 GPU (the notebook says about 12 minutes on CPU). The slow part is the two training runs in Task 2.4c. Check that the first cell prints <code>device: cuda</code>.",
    win="You wrote {N} building blocks of the toolkit yourself (backward pass, momentum and Adam, schedule, receptive field, residual block, augmentation, training step, attention), passed every ✅ check, and can explain what each one does in an exam answer.",
    reused="<code>SmallResNet</code> (with your <code>ResBlock</code>), <code>augment</code>, <code>train_classifier</code> (your training step), <code>warmup_cosine</code> and <code>attention</code> reappear in the Toolkit cell of Exercises 3, 7, 8, 9 and 10. A wrong line here silently breaks later notebooks, so get these right now.",
    concepts=[(L, k, lab) for k, lab in [
        ("byhand", "Backprop by hand"), ("backprop", "Backpropagation"), ("vanish", "Vanishing gradients"),
        ("iteration", "One training iteration"), ("momentum", "Momentum"), ("adam", "Adam"),
        ("lr", "Learning rate and schedules"), ("conv", "Convolution"), ("resnet", "Residual network"),
        ("bn", "Batch normalisation"), ("fit", "Over- and underfitting"), ("augment", "Augmentation"),
        ("dropout", "Dropout"), ("wd", "Weight decay")]],
    tasks=[
        dict(id="2.1a", title="Forward pass of the small network", kind="code",
             where="cell: Exercise 2.1, first TODO",
             what="Compute, in NumPy and for the given numbers, the pre-activation, the ReLU hidden vector, the logit, the sigmoid prediction and the binary cross-entropy loss.",
             idea="Go layer by layer, exactly like the worked forward pass on L02 pp.14–15. <ul>"
                  "<li>Layer 1: matrix times input plus bias gives the pre-activation, then ReLU element-wise.</li>"
                  "<li>Layer 2: dot product of the hidden vector with <code>w2</code> plus <code>b2</code> gives one number, the logit.</li>"
                  "<li>Sigmoid turns the logit into a probability (L02 p.11), BCE compares it with <code>y</code> (L02 p.16).</li>"
                  "<li>Keep every intermediate value in its own variable: the backward pass reuses them (L02 p.22).</li></ul>",
             check="The print line shows five values. Because ReLU is involved, at least one hidden entry is exactly 0. The assert in the next cell only fires after the backward pass, so also sanity-check the loss: for a prediction near 1 and <code>y = 1</code> it should be small."),
        dict(id="2.1b", title="Backward pass by hand (chain rule)", kind="code + written",
             where="cell: Exercise 2.1, second TODO · then the two ✍️ questions",
             what="Compute the gradient of the loss for the logit, <code>w2</code>, <code>b2</code>, the hidden vector, the pre-activation, <code>W1</code> and <code>b1</code>, with NumPy only (no autograd), then answer the two written questions.",
             idea="Backprop = multiply local derivatives from the loss backwards (L02 pp.21–22, worked example p.23). <ul>"
                  "<li>Start: for sigmoid + binary cross-entropy the gradient at the logit is prediction minus target (the lecture-notes identity; L02 p.18 shows the same pattern for softmax + CE).</li>"
                  "<li>Rule for a weight: gradient arriving at a layer's output times that layer's input. For a matrix this is an outer product, for a bias it is just the arriving gradient.</li>"
                  "<li>Rule for the input of a layer: transposed weights times the arriving gradient.</li>"
                  "<li>Through ReLU: multiply by the ReLU derivative, 1 where the pre-activation was positive, 0 elsewhere (L02 p.22). This is the &quot;gate&quot;.</li>"
                  "<li>Check shapes: every gradient must have the shape of the thing it belongs to.</li></ul>"
                  "Written: say which hidden unit is gated off for this input and why it gets zero gradient. For a unit that is inactive for every training input, think what the zero gradient does to its weights over time, and name one remedy (L02 p.11 lists ReLU variants).",
             check="The cell prints a gradient table, then <code>✅ all gradients match autograd</code> (tolerance 1e-8). Look at which entries are exactly 0: a whole row of <code>dW1</code> and one entry of <code>db1</code> and <code>dw2</code> should be zero.",
             pitfall="A shape slip (row versus column vector) often still runs but fails the assert. Do not touch the checking code below your answer. Exact zeros are expected for the gated unit."),
        dict(id="2.2a", title="Momentum step", kind="code",
             where="function <code>momentum_step</code>, Exercise 2.2",
             what="Implement one heavy-ball momentum update: given weights, gradient and a state dictionary, return the new weights and the new state.",
             idea="Momentum keeps a velocity: a running memory of past gradients (L02 pp.30–31). <ul>"
                  "<li>First update the velocity: decay the old velocity by <code>beta</code>, add the new gradient.</li>"
                  "<li>Then move the weights against the velocity, scaled by the learning rate.</li>"
                  "<li>The new velocity must go back into the returned state, otherwise the next call starts from zero and you get plain gradient descent.</li>"
                  "<li>Intuition: pushes in a consistent direction add up, zig-zags across the valley cancel.</li></ul>",
             check="No assert of its own: the trajectory plot decides. Momentum should reach loss below 1e-3 in roughly 90 steps (reference run), clearly before plain GD (about 150).",
             pitfall="Both <code>raise NotImplementedError</code> lines must be removed, not just commented. If the state is not returned, the plot looks like GD."),
        dict(id="2.2b", title="Adam step and the optimiser comparison", kind="code + written",
             where="function <code>adam_step</code>, Exercise 2.2 · then the three ✍️ questions",
             what="Implement one Adam step with both moments, bias correction using the step counter <code>t</code>, and the normalised step. Then compare GD, momentum and Adam on the valley plot and answer the written questions.",
             idea="Adam = momentum + RMSProp + bias correction (L02 pp.32–33; hand example pp.34–35). <ul>"
                  "<li><code>m</code>: running average of the gradient (direction). <code>v</code>: running average of the squared gradient (typical size).</li>"
                  "<li>Both start at zero, so early estimates are biased towards zero. Correct each by dividing by one minus its decay rate to the power <code>t</code>.</li>"
                  "<li>Step: corrected direction divided by (root of corrected size plus epsilon), scaled by the learning rate.</li>"
                  "<li>Consequence: where gradients are consistent the step is about the learning rate in every coordinate, whatever the gradient's scale.</li></ul>"
                  "Written: (a) the valley is 50 times steeper in one direction, so ask what limits the step size of GD. (b) Say what momentum changes (direction) and what Adam changes (per-coordinate step size). (c) Compute the first-moment estimate after step 1 with and without correction for <code>beta1 = 0.9</code>, then say what the missing correction does to the first steps.",
             check="<code>✅ optimiser steps look right</code>: after one Adam step both coordinates move by about <code>lr</code> (0.1) although the gradients differ by a factor 10^5. The printout lists steps to loss &lt; 1e-3 for each method (reference run: GD about 149, momentum about 91, Adam about 104).",
             pitfall="Forgetting the bias correction makes the first-step assert fail. The template already increments <code>t</code> for you; use that value."),
        dict(id="2.2c", title="Warm-up + cosine learning-rate schedule", kind="code",
             where="function <code>warmup_cosine</code>, after Exercise 2.2",
             what="Return the learning rate for a given step: a linear ramp up to <code>base_lr</code> during warm-up, then a cosine decay down to <code>min_lr</code> at the last step.",
             idea="Warm-up avoids huge, badly estimated Adam steps at the start; cosine lowers the rate smoothly (L02 pp.38–39; the plot on p.39 shows the shapes). <ul>"
                  "<li>Phase 1 (<code>step &lt; warmup_steps</code>): a fraction of <code>base_lr</code> that grows linearly with the step.</li>"
                  "<li>Phase 2: compute the progress through the remaining steps as a number from 0 to 1, then use a half cosine that goes from 1 to 0, mapped between <code>base_lr</code> and <code>min_lr</code>.</li>"
                  "<li>Sanity values: halfway through the decay the rate is the midpoint of base and min; at the final step it equals <code>min_lr</code>.</li>"
                  "<li>Notebook note (not on a slide): the schedule is applied once per optimiser step, not per epoch.</li></ul>",
             check="<code>✅ schedule OK</code> plus a plot that rises over the first 5% of steps and falls smoothly like half a cosine wave. The asserts test the first step, the last warm-up step, the middle of the decay and the final step.",
             pitfall="Off-by-one: the very first step must not have learning rate exactly 0 and the last warm-up step must reach <code>base_lr</code>. The asserts tell you which of your two conventions is right."),
        dict(id="2.3a", title="Receptive field of a stack of convolutions", kind="code",
             where="function <code>receptive_field</code>, Exercise 2.3",
             what="Given a list of (kernel size, stride) pairs, return the receptive field of the last unit. Then read the printed parameter counts and the receptive field of the SmallResNet path.",
             idea="Receptive field = the input region that influences one output unit (notebook lecture notes 2.3; L02 p.44 for conv basics). <ul>"
                  "<li>Track two numbers while walking from the input to the output: the receptive field <code>r</code> and the jump <code>j</code> (input pixels between neighbouring units). Both start at 1.</li>"
                  "<li>Per layer use the two formulas from the notebook's lecture notes: <code>r</code> grows by (k − 1) times the current jump, then the jump is multiplied by the stride.</li>"
                  "<li>Order matters: update <code>r</code> with the old jump first.</li>"
                  "<li>Parameter count of a conv layer: <code>k² · C_in · C_out</code> plus <code>C_out</code> biases (L02 p.45), independent of the image size.</li></ul>",
             check="Two asserts: two 3×3 convs see 5×5, and a stride-2 3×3 conv followed by a 3×3 conv sees 7×7. The cell then prints about 100,000 times fewer parameters for the conv than for a dense layer, and a receptive field larger than the 32-px input for the whole path.",
             pitfall="Updating the jump before <code>r</code> gives wrong values as soon as a stride of 2 appears."),
        dict(id="2.3b", title="Residual block forward pass", kind="code + written",
             where="class <code>ResBlock</code>, method <code>forward</code>, Exercise 2.3 · then the two ✍️ questions",
             what="Complete <code>ResBlock.forward</code>: the residual path of two convolutions with batch norm, added to the (possibly projected) input, then a final ReLU. Then answer the written questions on parameter counts and receptive field.",
             idea="Residual block y = F(x) + x (L02 pp.49–50, 55). <ul>"
                  "<li>The layers you need already exist in <code>__init__</code>: two convs, two batch norms and a <code>skip</code> module.</li>"
                  "<li>Residual path F(x): conv, batch norm, ReLU, conv, batch norm. There is no ReLU before the addition.</li>"
                  "<li>The skip path is the identity, or a 1×1 conv when shape changes: call the provided <code>skip</code> module on the input.</li>"
                  "<li>Add both paths, then one ReLU on the sum.</li>"
                  "<li>Why it works: the derivative is dF/dx + 1, so gradients survive depth (L02 p.55). Batch norm standardises per channel (p.65).</li></ul>"
                  "Written: (a) ask which image property (locality, weight sharing) explains the parameter ratio. (b) Say what a receptive field larger than the image means, and why averaging over positions gives one vector per face.",
             check="<code>✅ ResBlock OK</code>: output shape <code>(2, 16, 16, 16)</code> (stride 2 halves height and width) and all outputs are ≥ 0 because of the final ReLU. The notebook then prints the block and the total parameter count of <code>SmallResNet</code>.",
             pitfall="The check block runs the block in <code>eval()</code> mode, so batch norm uses running statistics there. Put the ReLU in the order described above: a ReLU in the wrong place changes what the skip connection adds."),
        dict(id="2.4a", title="Data augmentation on a batch", kind="code",
             where="function <code>augment</code>, Exercise 2.4, Task 1",
             what="Apply three label-preserving, random transformations to a float image batch: horizontal flip for about half of the images, a random translation via reflect-padding and cropping, and brightness/contrast jitter clamped to [0, 1].",
             idea="Augmentation shows the network label-preserving variants of each photo, encoding invariances (L02 p.61). <ul>"
                  "<li>Each image gets its own random draw. A single random number for the whole batch is much weaker augmentation.</li>"
                  "<li>Flip: decide per image, mirror the width axis. Shift: reflect-pad by <code>pad</code>, then crop a window of the original size at a random offset per image.</li>"
                  "<li>Colour: random contrast factor and random brightness offset, both within ±<code>jitter</code>; contrast scales around 1 and brightness adds.</li>"
                  "<li>Finally clamp to the valid range so values stay images.</li>"
                  "<li>Identity must not change: this is why flip and shift are safe, and why hue shifts or mixup are risky for faces (L02 p.61).</li></ul>",
             check="<code>✅ augment OK</code> (same shape, values within [0, 1], not identical to the input) and a figure with original faces on top and two different random versions below. The two augmented rows should look different from each other.",
             pitfall="Shape and dtype: keep <code>[B, 3, H, W]</code> floats. Make sure the random crop offset really differs between images."),
        dict(id="2.4b", title="The optimisation step inside the training loop", kind="code",
             where="function <code>train_classifier</code>, Exercise 2.4, Task 2",
             what="Fill the single TODO inside the batch loop: one full optimisation step that also produces the <code>out</code> and <code>loss</code> variables the lines below use.",
             idea="The six steps of one training iteration (L02 p.29): sample a batch (already done), forward, loss, <code>zero_grad</code>, <code>backward</code>, <code>step</code>. <ul>"
                  "<li>Forward gives the logits <code>out</code>; the loss is cross-entropy against <code>y</code> (L02 pp.17–18) with the <code>label_smoothing</code> argument passed through.</li>"
                  "<li>Gradients accumulate in PyTorch, so clear them before the backward pass (L02 pp.24, 29).</li>"
                  "<li><code>backward</code> fills the gradients; the optimiser <code>opt</code> (AdamW) uses them to update the weights.</li>"
                  "<li>The learning rate for this step is already set from your schedule just above the TODO.</li></ul>",
             check="No assert here. The first training run is the check: training accuracy must climb towards 100% in configuration A, and the loss must fall. Accuracy stuck near chance (1.6%) means a bug (L02 p.68: first make sure you can overfit).",
             pitfall="Wrong order of zero_grad, backward and step is the classic bug. Also keep the names <code>out</code> and <code>loss</code>: the lines after your TODO read them."),
        dict(id="2.4c", title="Run A (no regularisation) versus B (augmentation) and read the table", kind="written",
             where="the training cell and the table of results, Exercise 2.4 · ✍️ three questions",
             what="Run both configurations, then interpret curves and table: overfitting signals in A, what augmentation bought and cost in B, and the limit shown by the blurred test set.",
             idea="A good answer uses the numbers you see, in this order. <ul>"
                  "<li>Overfitting (L02 pp.57, 62): train accuracy near 100% while validation stays low; validation loss rises while training loss keeps falling; the gap grows.</li>"
                  "<li>Compare A and B on the clean test set, under the camera change and under blur. Name what B gains and what it costs in compute (more epochs, longer run).</li>"
                  "<li>Augmentation as synthetic data: transformed copies the camera never took, hand-crafted (L02 p.61; connects to L01 p.11).</li>"
                  "<li>Blur was not simulated in training: invariances only generalise to the shifts you encoded.</li></ul>",
             check="Reference run: A reaches 100% train but only about 20% test accuracy; B reaches about 35–40% test accuracy and is also robust under the simulated new camera, while the blurred test set stays hard. Your numbers will differ a little; the pattern must hold.",
             pitfall="Training accuracy is not a result. Compare validation or test numbers, and keep seeds fixed as the cell does."),
        dict(id="2.5", title="Scaled dot-product self-attention", kind="code + written",
             where="function <code>attention</code>, Exercise 2.5 · then the ✍️ question",
             what="Implement <code>attention(Q, K, V, mask)</code> for tensors of shape <code>[..., L, d]</code>, with an optional boolean mask (True = keep), and use the printed entropy table to explain the scaling.",
             idea="Source: the notebook's own lecture notes for 2.5 (Lecture 2 has no attention slide; the lesson page has no attention card). The formula there is softmax(QKᵀ / √d_k) V. <ul>"
                  "<li>Scores: similarity of every query with every key, one matrix of shape <code>L × L</code> per head, divided by √d_k.</li>"
                  "<li>Mask: wherever the mask is False, the score must become minus infinity before the softmax, so that weight is exactly zero.</li>"
                  "<li>Softmax over the key axis (each row sums to 1; compare softmax on L02 pp.17–18), then take the weighted sum of the value vectors.</li>"
                  "<li>Use the last two dimensions for the matrix product so the same code works for batches and heads.</li>"
                  "<li>Scaling: if the entries of q and k are independent with mean 0 and variance 1, ask what the variance of their dot product is, and what a large score spread does to a softmax.</li></ul>",
             check="<code>✅ attention matches torch.nn.functional.scaled_dot_product_attention</code> with and without a lower-triangular mask. The table then shows the score std growing like √d_k unscaled and staying near 1 when scaled, while the softmax entropy collapses unscaled and stays near the maximum (about 4.16 for 64 keys is the upper bound) when scaled.",
             pitfall="Wrong axis for the softmax (it must be over the keys, the last axis) or the transpose on the wrong dimensions both break the comparison with PyTorch. Use the mask with the boolean meaning stated in the docstring."),
    ],
    before=[
        ("easy", "In backprop, a ReLU unit has pre-activation −3 for the current input. What gradient flows back through that unit?",
         ["−3, the value of its pre-activation", "0, because the ReLU slope is 0 for negative inputs", "1, because ReLU is the identity when going backwards"],
         1, "The ReLU derivative is 1 for positive and 0 for negative inputs" + c("L02 p.22") + ". A unit that is negative for every input never gets a gradient (a &quot;dead&quot; unit)."),
        ("easy", "Which order is correct inside one PyTorch training step?",
         ["forward, loss, backward, zero_grad, step", "forward, zero_grad, step, loss, backward", "forward, loss, zero_grad, backward, step"],
         2, "Gradients accumulate, so they are cleared before backward fills them, and step uses them last" + c("L02 pp.24, 29") + "."),
        ("easy", "How many parameters does a 3×3 conv layer with 16 input channels, 32 output channels and biases have?",
         ["4,640 parameters", "4,608 parameters", "512 parameters"],
         0, "Weights k²·C_in·C_out = 9·16·32 = 4,608, plus 32 biases = 4,640 (see " + c("L02 p.45") + "). The image size does not matter."),
        ("hard", "First Adam step with lr = 0.1 and gradients (0.001, 100) for two weights. How far does each weight move?",
         ["The second moves about 10⁵ times further, as with SGD", "Both move by about 0.1, whatever their gradient", "The first barely moves because its gradient is tiny"],
         1, "After bias correction m̂ = g and v̂ = g², so the step is lr·g/(|g|+ε) ≈ lr in every coordinate" + c("L02 pp.32–33, 35") + "."),
        ("hard", "Receptive field after three 3×3 convs with strides 1, 2, 1 (in this order)?",
         ["7 px", "11 px", "9 px"],
         2, "r: 1 → 3 (j = 1) → 5 (j becomes 2) → 5 + 2·2 = 9. Stride makes later layers count double (receptive-field formula in the notebook's lecture notes 2.3). Ignoring the stride gives 7."),
        ("hard", "Entries of q and k are independent, mean 0, variance 1, with d_k = 64. What is the standard deviation of the score q·k?",
         ["8, because the variances of 64 terms add to 64", "1, because every single term has variance 1", "64, because 64 terms of size 1 add up"],
         0, "Variance of a sum of 64 independent terms = 64, so std = 8. Dividing by √d_k = 8 brings it back to about 1 (notebook lecture notes 2.5, not a Lecture 2 slide)."),
    ],
    written=[
        ("easy", "Look at the gradients you printed in Task 2.1b. Which entries are exactly zero, why, and what happens to a ReLU unit that is inactive for every training input? Name one remedy."),
        ("hard", "On the valley plot, why can plain GD not simply use a larger learning rate, and how do momentum and Adam each fix the problem? Use the steps-to-loss numbers you printed."),
        ("easy", "Compare the parameter counts of the conv layer and the dense layer in Task 2.3. Which assumption about images explains the ratio, and what does a receptive field larger than the 32×32 input mean for global average pooling?"),
        ("hard", "In Task 2.4c: give two overfitting signals in configuration A, state what augmentation (B) bought and cost on the clean, new-camera and blurred test sets, and say why the blur result limits the idea of augmentation as synthetic data."),
        ("hard", "Use the score-std and entropy numbers of Task 2.5: why are the scores divided by √d_k? Include the variance of q·k and what the softmax does when scores are large."),
    ],
    pitfalls=[
        "Choose <em>Runtime → Change runtime type → T4 GPU</em> before running. The Setup cell prints <code>device: cuda</code> or <code>cpu</code>; if it says cpu, the 2.4c training runs take many minutes (the reference run on CPU needed about 1 + 4.5 minutes).",
        "Run cells top to bottom. The Setup cell defines paths, <code>pip_install</code> and the device; the 📦 Toolkit cell defines <code>CelebA</code>, <code>to_tensor</code> and <code>show_images</code>. Skipping either gives a <code>NameError</code>.",
        "Keep <code>USE_DRIVE = True</code> and allow Drive access. CelebA parquet files (valid + test, about 2.3 GB) must be in <code>My Drive/HCSD/celeba/</code>; otherwise the 2.4 cell fails with a long <code>FileNotFoundError</code> (the <code>download_celeba()</code> shortcut fetches them).",
        "Replace the <code>raise NotImplementedError</code> or <code>...</code> line completely. Leaving it in turns your whole function into an error, and later cells fail in confusing ways.",
        "<code>train()</code> versus <code>eval()</code>: batch norm and dropout behave differently. <code>evaluate</code> sets <code>eval()</code> itself, <code>train_classifier</code> sets <code>train()</code> each epoch; your own checks of <code>ResBlock</code> should be run in the mode the template uses.",
        "Re-running a TODO cell after fixing it is fine, but re-run everything that depends on it (the optimiser plot, the training cell) so you do not read stale numbers. Results vary slightly between CPU and GPU; conclusions must not.",
        "In 2.1 do not look up the answer in autograd first. The point is that your hand-computed gradients match it; use the assert only to confirm.",
    ],
)
