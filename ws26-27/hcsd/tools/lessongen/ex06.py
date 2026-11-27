L = "0006-l06-diffusion-keywords.html"
L4 = "0004-l04-vaes-keywords.html"


def c(p):
    return f' <span class="cite">{p}</span>'


EXERCISE = dict(
    num="06", slug="diffusion", title="Diffusion and controllable generation",
    subtitle="Build a denoising diffusion model from scratch on 2-D data, then use the same recipe in an autoencoder's latent space to generate faces controlled by pose and identity.",
    notebook="HCSD_Ex06_Diffusion_Student_v2.ipynb", lesson=L, lec="06", minutes="45",
    prev=("ex05-gans.html", "Exercise 05 guide"),
    next=None,
    story="WP6 of Project MIRROR: the VAE (WP4) is stable but blurry, the GAN (WP5) is sharp but unstable and hard to condition. Diffusion trains with a simple regression loss, covers the data well and takes a condition almost for free. You implement the noising formula, the training loss and the DDPM reverse step on 2-D blobs, sweep the classifier-free guidance weight, and then use the finished latent diffusion model, conditioned on pose and on a FaceNet identity embedding, as MIRROR's synthetic-identity generator for WP7.",
    runtime="Guide estimate: about 5 minutes on a Colab T4 GPU (the notebook says about 15 minutes on CPU). The 2-D model trains for 6,000 steps; the latent diffusion model (20,000 steps) is trained once, saved as <code>ldm_pose_id</code> in your Drive and loaded afterwards. Check that the first cell prints <code>device: cuda</code>.",
    win="You wrote {N} pieces of a diffusion model yourself (closed-form noising, the noise-prediction loss with condition dropout, the DDPM reverse step, the identity-similarity measure), passed every ✅ check, and can interpret the guidance sweep, the pose table and the identity table the way an examiner expects.",
    reused="The latent diffusion model (<code>build_ldm</code>, with its <code>q_sample</code>, <code>diffusion_loss</code> and <code>ddpm_step</code>/<code>ddim_sample</code> samplers) is reused in Exercises 7 (synthetic face-recognition dataset), 9 (a fake source for the deepfake benchmark) and 12 (evaluation). Your TODO functions are inside that code, so a wrong line here silently breaks those notebooks.",
    concepts=[(L, k, lab) for k, lab in [
        ("forward", "Forward process q"), ("schedule", "Noise schedule"), ("alphabar", "ᾱ (alpha-bar)"),
        ("closed", "Closed form"), ("reverse", "Reverse process"), ("loss", "Simple loss"),
        ("train", "One training step"), ("ancestral", "Sampling"), ("cond", "Conditional denoiser"),
        ("cfg", "Classifier-free guidance"), ("cdrop", "Condition dropout"), ("tradeoff", "Fidelity vs diversity"),
        ("ldm", "Latent diffusion"), ("cost", "Sampling cost (DDIM)"), ("idemb", "Identity embedding"),
        ("idiff", "IDiff-Face and CPD")]] + [(L4, k, lab) for k, lab in [
        ("gaps", "Why the AE cannot generate (L04)"), ("beta", "β and the KL balance (L04)")]],
    tasks=[
        dict(id="6.1a", title="Closed-form forward process (q_sample)", kind="code",
             where="function <code>q_sample</code>, Exercise 6.1",
             what="Return the noised version <code>x_t</code> of a batch <code>x0</code> for a batch of per-image timesteps <code>t</code> and given noise, using the closed form that jumps straight to step <code>t</code>.",
             idea="One noising step shrinks the image a little and adds a little noise (L06 pp.10–13). Chaining steps gives a single formula (L06 pp.15–16): <ul>"
                  "<li>Closed form: <code>x<sub>t</sub> = √ᾱ<sub>t</sub> x₀ + √(1 − ᾱ<sub>t</sub>) ε</code>, with <code>ᾱ<sub>t</sub> = α₁ ⋯ α<sub>t</sub></code> and <code>α<sub>t</sub> = 1 − β<sub>t</sub></code>.</li>"
                  "<li>The <code>Schedule</code> class already holds the cumulative product <code>abar</code> for every step. Look up the entries that belong to each image's own <code>t</code>.</li>"
                  "<li>Every image in the batch has its own <code>t</code>, so you get one coefficient per image. Make the coefficients line up with the batch dimension and broadcast over all remaining dimensions (2-D points, latents or images). Check the shapes by printing them on a tiny batch.</li>"
                  "<li>Indexing: the notebook counts steps from 0, so the step called <code>t = 199</code> in the check is the 200th step.</li></ul>",
             check="The cell prints one line with iterated mean/variance, closed-form mean/variance and theory. At step 200 theory gives mean 0.812 and variance 0.341, and all three should agree to within 0.01. Then <code>✅ q_sample OK</code>, plus a log-scale SNR plot.",
             pitfall="Mixing up the coefficient of the image and of the noise (one is √ᾱ, the other √(1 − ᾱ)) still runs but fails the mean/variance assert. A coefficient of the wrong shape can broadcast silently into a [B, B] result, so check the output shape."),
        dict(id="6.1b", title="Where is the SNR equal to 1?", kind="written",
             where="✍️ question under the SNR plot, Exercise 6.1",
             what="Read the plot of the signal-to-noise ratio <code>ᾱ/(1 − ᾱ)</code> along <code>t</code> and say where it equals 1 and what that says about how the 1,000 steps are spent.",
             idea="A good answer contains: <ul>"
                  "<li>Definition: SNR compares the variance of the signal part to the variance of the noise part in <code>x<sub>t</sub></code> (the two coefficients in the closed form).</li>"
                  "<li>SNR = 1 means both parts are equally large (ᾱ = 0.5). Read the step number off the plot title and say what fraction of the 1,000 steps that is.</li>"
                  "<li>Before that point the image is still mostly signal, after it mostly noise; check what the SNR is near <code>t = 1000</code> (L06 p.14 shows the signal kept per step).</li>"
                  "<li>Consequence for the schedule: the linear schedule spends many steps in the late, almost pure noise range. Say in one sentence why that matters for training and for sampling cost.</li></ul>",
             check="You name one concrete step number from the plot title, relate it to the share of steps, and connect it to the stated schedule (linear β from 1e-4 to 0.02, T = 1000)."),
        dict(id="6.2a", title="Training loss with condition dropout", kind="code",
             where="function <code>diffusion_loss</code>, Exercise 6.2",
             what="Implement the simple DDPM loss for a batch: the squared error between the true noise and the network's noise prediction, where the class label and the vector condition are each dropped at random during training.",
             idea="This is the training step on L06 pp.19–20: <ul>"
                  "<li>Per image: draw a random step <code>t</code> uniformly over all steps and fresh Gaussian noise. Build the noisy input with your <code>q_sample</code> from 6.1.</li>"
                  "<li>The network sees the noisy input, the step and the condition, and must output the noise that was added. Loss = mean squared error between that output and the noise: <code>L<sub>simple</sub> = E ‖ε − ε<sub>θ</sub>(x<sub>t</sub>, t, c)‖²</code>.</li>"
                  "<li>Condition dropout (L06 p.29, keyword &quot;condition dropout&quot;): with probability <code>p_uncond</code> an example is trained without its condition. For the class, the &quot;no class&quot; index is the value <code>model.n_classes</code>; for the vector condition, all zeros means &quot;none&quot;.</li>"
                  "<li>Decide the dropout independently per example (and per condition), not once for the whole batch. Without dropout the unconditional prediction needed by guidance is never trained.</li>"
                  "<li>The class and vector arguments may be <code>None</code> (the 2-D model has no vector condition), so handle that case.</li></ul>",
             check="There is no assert here. The training cell prints the loss four times; it should fall quickly and then hover around a small value (the loss of a noise predictor never reaches 0). The sampling plots in the next cells are the real test.",
             pitfall="<code>t</code> must be a LongTensor of shape [B] on the same device as <code>x0</code>. If <code>t</code> or the noise is created on the CPU while the data is on the GPU, you get a device mismatch. Check that the target of the loss is the noise, not the clean image."),
        dict(id="6.2b", title="DDPM reverse step", kind="code",
             where="function <code>ddpm_step</code>, Exercise 6.2",
             what="Compute <code>x<sub>t−1</sub></code> from <code>x<sub>t</sub></code> and the predicted noise <code>eps</code>: the mean of the reverse Gaussian plus, except at the last step, a noise term.",
             idea="Sampling step on L06 p.22 (read the formula there and translate it yourself): <ul>"
                  "<li>Mean: <code>x<sub>t</sub></code> corrected by the predicted noise, then rescaled. Which coefficients go where is on the slide; the scalars <code>a</code>, <code>ab</code>, <code>b</code> below are all you need.</li>"
                  "<li>Noise: add <code>σ<sub>t</sub> z</code> with <code>σ<sub>t</sub>² = β<sub>t</sub></code> in DDPM. The function receives the random <code>z</code> already, and the three scalars <code>a</code> (α<sub>t</sub>), <code>ab</code> (ᾱ<sub>t</sub>) and <code>b</code> (β<sub>t</sub>) are looked up for you.</li>"
                  "<li>Notebook convention: <code>t = 0</code> is the final step (it produces the clean sample). At that step no noise is added, otherwise the output stays slightly noisy.</li>"
                  "<li>Why noise at all: each step samples from a Gaussian <code>p<sub>θ</sub>(x<sub>t−1</sub> | x<sub>t</sub>)</code> (L06 p.17); that randomness is what makes DDPM sampling stochastic.</li></ul>",
             check="No assert. Run the comparison cell afterwards: the DDPM scatter plot should show four blobs like the real data, with a mean distance to the nearest centre close to the real data's value. If you see a single smear or points far outside the blobs, the step is wrong.",
             pitfall="Easy to swap <code>t</code> and <code>t − 1</code> coefficients or to forget the <code>t = 0</code> exception. A sign error in the subtraction makes the samples explode to large values."),
        dict(id="6.3", title="DDPM vs DDIM, and the guidance sweep", kind="written",
             where="plots after Exercise 6.2 and 6.3 · three ✍️ questions (a), (b), (c)",
             what="Run the comparison of DDPM (1000 steps) with DDIM (50 and 10 steps) and the guidance sweep for class 0 at four weights, then answer: (a) quality and speed of DDPM vs DDIM, (b) what <code>w</code> does to the class-0 samples, (c) which <code>w</code> you would use for training data and why not the largest.",
             idea="Good answers contain: <ul>"
                  "<li>(a) Same trained network, different sampler. DDPM does 1,000 stochastic steps; DDIM is deterministic and uses a sub-sequence of steps (L06 p.40: 1000 → 20–50 steps; details only come in lecture 7). Compare the printed mean distance to the nearest centre and the sampling times, and say what happens at only 10 steps.</li>"
                  "<li>(b) Notebook formula: <code>ε̃ = (1 + w) ε<sub>θ</sub>(x, c) − w ε<sub>θ</sub>(x, ∅)</code>. Read it as: start from the conditional prediction and move away from the unconditional one. Relate the printed &quot;wrong blob&quot; share and &quot;spread&quot; to this.</li>"
                  "<li>Convention warning: the slide writes <code>ε̃ = ε(∅) + w (ε(c) − ε(∅))</code> with <code>w = 1</code> meaning no guidance (L06 p.29). The notebook's <code>w</code> is the paper's <code>w′</code>, so <code>w<sub>slide</sub> = 1 + w<sub>notebook</sub></code>. Notebook <code>w = 0</code> is plain conditional sampling.</li>"
                  "<li>(c) Use the lecture trade-off (keyword &quot;fidelity vs diversity&quot;): training data needs correct labels <em>and</em> variety. Name what you lose at very large <code>w</code> and say which measured column shows it. Also note guidance doubles the passes per step (L06 p.40).</li></ul>",
             check="You quote numbers from your own run (wrong-blob share and spread at each <code>w</code>, DDPM vs DDIM distance and time), name a trend, explain it with the formula and pick one <code>w</code> with a reason."),
        dict(id="6.4", title="Latent diffusion on faces: samples and pose control", kind="written",
             where="Exercise 6.4: model-build cell, sample comparison, pose table · ✍️ question (a)",
             what="Run the (provided) latent diffusion build, compare its samples with real faces, both VAE priors and the DCGAN, then read the pose table (mean yaw and diversity for each pose condition and <code>w</code>) and answer: does the model control pose, and how does <code>w</code> change pose accuracy and diversity?",
             idea="No TODO here, but you must understand the recipe printed above the cell: <ul>"
                  "<li>Autoencoder: WP4's β = 0.1 VAE. Low β gives good reconstructions but a latent space that does not match N(0, I) (L04: why the plain AE cannot generate, and the effect of β). That is why VAE prior samples look bad in the picture row.</li>"
                  "<li>Latent diffusion (L06 pp.38–39): diffuse in the autoencoder's latent, decode once. The diffusion model learns the <em>real</em> distribution of the latents, so no prior mismatch remains. The autoencoder still sets the quality ceiling.</li>"
                  "<li>Conditions: pose bin (class) and FaceNet embedding (vector), each dropped 15 % of the time during training, so pose-only, identity-only, both or none can be used at sampling time.</li>"
                  "<li>Pose answer: compare the three mean-yaw columns (left should be negative, frontal near 0, right positive), then look at how this separation and the diversity column move with <code>w</code>. Use the same fidelity-diversity argument as in 6.3.</li></ul>",
             check="The sample grid has five rows (real, VAE β=0.1 prior, VAE β=1 prior, DCGAN, latent diffusion) with printed sharpness numbers. The pose table is ordered left &lt; frontal &lt; right in mean yaw. Bring both tables to the chat.",
             pitfall="This cell needs <code>vae_beta0.1</code>, <code>vae_beta1</code>, <code>dcgan32_G</code> and <code>yawnet32</code>. They are loaded from <code>ASSET_DIR</code> if Exercises 4 and 5 saved them; otherwise the notebook retrains them first, which takes several minutes."),
        dict(id="6.5a", title="Intra- and inter-identity similarity", kind="code",
             where="function <code>intra_inter</code>, Exercise 6.5",
             what="Given L2-normalised embeddings of shape [n_ids, k, d], return the mean similarity between different samples of the same identity (intra) and the mean similarity between samples of different identities (inter).",
             idea="This is the genuine/impostor idea of Exercise 3 in matrix form (see L03 on verification and L06 p.42 on the identity condition): <ul>"
                  "<li>Embeddings are unit length, so a dot product is the cosine similarity. The function already computes the similarity matrix <code>S</code> of all <code>n·k</code> embeddings and an array of identity labels.</li>"
                  "<li>Intra = average of entries whose two samples have the same identity, <em>excluding</em> the pairs of an embedding with itself (its similarity is exactly 1 and would inflate the mean).</li>"
                  "<li>Inter = average of entries whose two samples have different identities.</li>"
                  "<li>Build the two selections as boolean masks over the matrix from the labels and use them to pick entries; return plain numbers (the check compares them with thresholds).</li></ul>",
             check="The toy assert (two identities with two near-identical samples each) needs intra &gt; 0.99 and inter &lt; 0.2. After that the cell prints a table: the real-photo row gives your reference intra/inter values at 32 px.",
             pitfall="Forgetting to remove the diagonal pushes the intra value too high (each embedding is perfectly similar to itself). Make sure the masks have the shape of <code>S</code>, not of the label vector."),
        dict(id="6.5b", title="Does identity conditioning produce the person?", kind="written",
             where="Exercise 6.5 table and image grid · ✍️ questions (b) and (c)",
             what="Read the identity table (similarity to the conditioning photo, intra- and inter-identity similarity for real photos and for generated faces at three <code>w</code>) and answer: (b) does identity conditioning give faces of the conditioned person, compared with the real-photo reference, and (c) why is reproducing unseen real people from one photo both the goal of DCFace-style pipelines and a privacy risk?",
             idea="Good answers contain: <ul>"
                  "<li>(b) Compare three numbers per row: similarity to the conditioning photo (fidelity), intra (consistency) and inter (separability). A working generator has intra clearly above inter; compare the size of that gap with the real-photo row, and say how <code>w</code> moves it.</li>"
                  "<li>Be careful: FaceNet is both the conditioning source and the measuring model here. L06 p.42 says to verify identity with an independent FR model; say what this means for how far you trust the numbers.</li>"
                  "<li>(c) Goal: synthetic FR datasets need many consistent, varied images per identity (IDiff-Face, L06 pp.43–44), and new identities come from new embeddings. Risk: the person in the conditioning photo is real and was never part of training, so the model can create realistic new images of someone who did not consent (links to GDPR, leakage and impersonation from lecture 1).</li>"
                  "<li>Mention what the course rules say about generated faces of identifiable people.</li></ul>",
             check="You quote at least the real-photo and the w = 3 rows, state whether intra &gt; inter holds and by how much, and name one concrete privacy harm and one safeguard."),
        dict(id="6.6", title="Choosing a generator: GAN or diffusion?", kind="written",
             where="✍️ Exercise 6.6",
             what="Argue which generator family suits MIRROR's WP7 need (a synthetic face-recognition training set with many identities and varied poses), and name one property you must measure before training on the data.",
             idea="Use the comparison table in the notebook's lecture notes 6.3 and L06 p.8: <ul>"
                  "<li>Criteria to weigh: coverage and diversity (mode collapse risk), controllability (conditioning on pose and identity versus latent editing), sampling cost, training stability, memorisation.</li>"
                  "<li>Take a position, then give the reason that matters most for FR data: many different identities and variation inside each identity.</li>"
                  "<li>The property to measure: choose one that tells you whether the data is usable and safe, for example identity separability (intra vs inter, as in 6.5), diversity, closeness to real training people (leakage) or the domain gap to real faces. Say how you would measure it.</li></ul>",
             check="One clear choice, two to three criteria from the table used correctly, and one named, measurable property with a way to compute it."),
    ],
    before=[
        ("easy", "In the forward (noising) process of a diffusion model, what is learned?",
         ["The amount of noise added at every step",
          "Nothing: it is a fixed chain of Gaussian noising steps",
          "A network that adds the noise to the image"],
         1, "The forward process is fixed; only the reverse process has a network" + c("L06 p.12, keyword &quot;forward process&quot;") + "."),
        ("easy", "In DDPM training, what is the network ε<sub>θ</sub>(x<sub>t</sub>, t) asked to output?",
         ["The clean image x₀ with the noise removed",
          "The previous, slightly less noisy image x<sub>t−1</sub>",
          "The noise ε that was added to build x<sub>t</sub>"],
         2, "The simple loss is the squared error between the true noise ε and the network's prediction" + c("L06 p.20") + ". The clean-image guess x̂₀ is computed from it afterwards" + c("p.24") + "."),
        ("easy", "The notebook uses ε̃ = (1 + w)·ε(x, c) − w·ε(x, ∅). What does w = 0 give?",
         ["Ordinary conditional sampling, no guidance",
          "Purely unconditional sampling, the condition is ignored",
          "The strongest guidance the model can produce"],
         0, "With w = 0 the second term vanishes and ε̃ = ε(x, c). In the slide notation (ε̃ = ε(∅) + w(ε(c) − ε(∅))) this is w = 1" + c("L06 p.29") + "."),
        ("hard", "Closed form with ᾱ<sub>500</sub> = 0.0786 and a pixel x₀ = 0.8: what are the mean and the spread (standard deviation) of x<sub>500</sub>?",
         ["mean 0.06, spread 0.92 (using ᾱ and 1 − ᾱ directly)",
          "mean 0.80, spread 0.28 (image kept, noise small)",
          "mean 0.22, spread 0.96 (using √ᾱ and √(1 − ᾱ))"],
         2, "Mean = √ᾱ·x₀ = 0.280·0.8 ≈ 0.22; variance = 1 − ᾱ = 0.921, so spread ≈ 0.96. The square roots matter: ᾱ is a variance share, the coefficients are its square roots" + c("L06 pp.14, 16") + "."),
        ("hard", "Why must the network see the condition dropped (replaced by &quot;no condition&quot;) in some training examples?",
         ["So that it also learns ε(x<sub>t</sub>, t, ∅), the second term of classifier-free guidance",
          "So that it overfits less, like ordinary dropout on a weight matrix",
          "So that the sampler can skip steps and run with fewer network passes"],
         0, "Guidance needs both ε(x, c) and ε(x, ∅) from one network. Dropping c for 10–20 % of examples trains the unconditional case" + c("L06 p.29") + "."),
        ("hard", "A β = 0.1 VAE has a latent space that does not match N(0, I), so its prior samples are poor. Why can a diffusion model in that latent space still generate good faces?",
         ["It forces the latents back to N(0, I) with a stronger KL term",
          "It learns the real distribution of the latents and starts from its own noise",
          "It skips the decoder and works directly on pixels instead"],
         1, "Latent diffusion learns the actual distribution of the autoencoder's latents, so the prior mismatch no longer matters; decoding happens once at the end" + c("L06 pp.38–39; L04 on the prior and β") + "."),
    ],
    written=[
        ("easy", "Look at your SNR plot. At which step is SNR = 1, and what does this say about how a linear schedule with T = 1000 spends its steps?"),
        ("easy", "Compare the DDPM (1000 steps) and DDIM (50 and 10 steps) scatter plots and the printed sampling times. What do you gain and what do you lose with fewer steps?"),
        ("hard", "Describe, using your wrong-blob and spread numbers, what the guidance weight w does to class-0 samples, and explain it with the formula ε̃ = (1 + w)ε(c) − wε(∅). Which w would you use to generate training data?"),
        ("hard", "Does the latent diffusion model control pose? Use your yaw table to say how pose separation and diversity change with w, and compare the sharpness of the latent-diffusion samples with the VAE priors and the DCGAN."),
        ("hard", "Read your identity table: how big is the gap between intra- and inter-identity similarity for generated faces compared with real photos? Is the measurement trustworthy when FaceNet is also the conditioning model, and what is the privacy risk of this capability?"),
    ],
    pitfalls=[
        "Choose <em>Runtime → Change runtime type → T4 GPU</em>. The Setup cell prints <code>device: cuda</code> or <code>cpu</code>. On CPU the 2-D training and especially the DDPM sampling (1000 steps for 2000 points) take much longer.",
        "Run the cells top to bottom. The Setup cell defines paths and the device; the 📦 Toolkit cell defines <code>CelebA</code>, <code>ConvVAE</code>, <code>warmup_cosine</code>, the DCGAN and the model zoo (<code>get_vae</code>, <code>get_gan</code>, <code>get_yawnet</code>). Skipping either gives a <code>NameError</code>.",
        "Fix the TODO functions before the cells that use them. <code>q_sample</code> is used inside <code>diffusion_loss</code>, and both are used in the 20,000-step latent model: a wrong line trains a wrong model, which is then saved to Drive as <code>ldm_pose_id</code> and loaded again next time. If you fix your code later, delete that file and the 2-D results to retrain.",
        "Models from Exercises 4 and 5 (<code>vae_beta0.1</code>, <code>vae_beta1</code>, <code>dcgan32_G</code>, <code>yawnet32</code>) are loaded from <code>My Drive/HCSD/assets</code>. If they are missing, the notebook retrains them silently first and the run becomes much slower. Keep <code>USE_DRIVE = True</code>.",
        "Replace the <code>raise NotImplementedError</code> line completely. Leaving it in turns the whole function into an error, and cells further down fail with confusing messages.",
        "CelebA parquet files (valid + test, about 2.3 GB) must be in <code>My Drive/HCSD/celeba/</code>; the first <code>CelebA(size=32)</code> call builds a working set and caches it. This also needs the <code>facenet-pytorch</code> package, which the notebook installs for you.",
        "Slide notation versus notebook notation of guidance: lecture <code>w = 1</code> means no guidance, notebook <code>w = 0</code> means no guidance. Use the notebook's convention when you read your plots and the slide's convention when you answer exam questions, and say which one you use.",
        "Data ethics: in 6.5 you generate faces conditioned on photos of real, unseen CelebA people. Keep these images inside the notebook, do not share them or present them as real, and do not load your own or anyone else's photos (course rules). Numbers vary slightly between runs and between CPU and GPU; the conclusions must not.",
    ],
)
