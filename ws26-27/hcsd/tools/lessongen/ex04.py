L = "0004-l04-vaes-keywords.html"
L2 = "0002-l02-neural-network-preliminaries-keywords.html"


def c(p):
    return f' <span class="cite">{p}</span>'


EXERCISE = dict(
    num="04", slug="vaes", title="VAEs: our first face generator",
    subtitle="Implement the two pieces of a VAE (reparameterisation and the closed-form KL), assemble the negative ELBO, then use trained models to see why an autoencoder cannot generate, what the KL weight beta does, why interpolation enables morphing attacks, and whether a pose-conditioned VAE obeys its condition.",
    notebook="HCSD_Ex04_VAEs_Student_v2.ipynb", lesson=L, lec="04", minutes="45",
    prev=("ex03-representation-learning.html", "Exercise 03 guide"),
    next=("ex05-gans.html", "Exercise 05 guide"),
    story="WP4 of Project MIRROR: the first work package that generates faces instead of analysing them. You build a variational autoencoder trained on the CelebA training people only (the test people stay unseen for the leakage tests of later work packages), measure the reconstruction versus regularisation trade-off with the FaceNet identity meter, interpolate between two people, and train a pose-conditioned VAE that tries to produce the rare turned faces from WP1.",
    runtime="Guide estimate: about 6 minutes on a Colab T4 GPU (the notebook says about 8 minutes: five VAEs on about 30 k faces). Check that the Setup cell prints <code>device: cuda</code>. On CPU the five trainings in Task 4.3 are very slow, so use Colab for them.",
    win="You worked through {N} tasks: you implemented the VAE machinery yourself (reparameterisation, closed-form KL, negative ELBO, conditional decoding), passed the ✅ checks, and can explain in an exam answer why the KL term turns an autoencoder into a generator, what beta trades off, and why a smooth latent space is also a security risk.",
    reused="The trained VAEs are cached in your Drive folder (<code>ASSET_DIR</code>). The &beta; = 0.1 VAE becomes the autoencoder of the latent diffusion model in Exercise 6. The pose labels, the 32-px pose meter (<code>yawnet32</code>) and the pose-conditioned VAE are reused in Exercises 5 to 7. Do not delete the saved <code>.pt</code> files, and get <code>reparameterize</code>, <code>gaussian_kl</code> and <code>vae_loss</code> right now: they are copied into the Toolkit cell of later notebooks.",
    concepts=[(L, k, lab) for k, lab in [
        ("ae", "Autoencoder"), ("gaps", "Why an AE cannot generate"), ("evidence", "Intractable evidence"),
        ("kl", "KL divergence"), ("elbo", "ELBO and the VAE loss"), ("terms", "ELBO term by term"),
        ("reparam", "Reparameterisation trick"), ("klclosed", "Closed-form Gaussian KL"),
        ("arch", "VAE architecture"), ("loop", "Training loop"), ("gen", "Generation"),
        ("klspace", "What the KL does"), ("aevae", "AE vs VAE"), ("beta", "Beta and posterior collapse"),
        ("interp", "Interpolation and morphing")]] + [
        (L2, "adam", "Adam (used for training)")],
    tasks=[
        dict(id="4.1a", title="Reparameterised sampling", kind="code",
             where="function <code>reparameterize</code>, Exercise 4.1",
             what="Turn the encoder outputs <code>mu</code> and <code>logvar</code> into one random code per sample, written so that gradients flow back to both.",
             idea="Move the randomness out of the encoder (L04 p.36). <ul>"
                  "<li>The encoder predicts the mean and the log of the variance, not σ itself. Work out how to recover σ from log σ² (L04 p.40).</li>"
                  "<li>Draw the noise ε from N(0, I) with the same shape as <code>mu</code>. It is an extra input, like the data, so it does not depend on the encoder.</li>"
                  "<li>Build z deterministically from μ, σ and ε, as in the reparameterisation trick on L04 p.36: a shift and a scale of the noise. Then the derivatives with respect to μ and σ are ordinary ones.</li>"
                  "<li>Why not sample from N(μ, σ²) directly: the sampling step blocks backpropagation to φ (L04 p.35).</li></ul>",
             check="Both functions must exist before the check cell runs. Check 2 tests that the gradient of <code>sum(z)</code> with respect to <code>mu</code> is exactly 1 for every entry and that a gradient also reaches <code>logvar</code>.",
             pitfall="Draw fresh noise on every call, never reuse one stored tensor. A shape mismatch between <code>mu</code> and the noise is the usual crash. Remove the <code>raise NotImplementedError</code> line completely."),
        dict(id="4.1b", title="Closed-form KL to the prior", kind="code",
             where="function <code>gaussian_kl</code>, Exercise 4.1",
             what="Return the KL divergence from the diagonal Gaussian posterior to the standard normal, one value per sample, summed over the latent dimensions.",
             idea="Use the closed form for Gaussians, no sampling needed (L04 pp.22, 38). <ul>"
                  "<li>Per dimension j, take the closed form from L04 p.38 (it has a mean term, a variance term and a log-variance term). The notebook gives you log σ² directly (<code>logvar</code>), so work out which quantities you need from it.</li>"
                  "<li>Sum over the latent dimensions only. The batch axis stays, because the function returns a value per sample (the loss averages later).</li>"
                  "<li>Sanity values to test by hand: μ = 0 and σ = 1 gives 0, and the KL grows when the mean moves away from 0 or σ moves away from 1 (L04 p.22 table: N(1,1) 0.50, N(0,0.5²) 0.32, N(2,0.5²) 2.32).</li></ul>",
             check="The cell prints <code>closed-form KL = … | Monte-Carlo = …</code> and the two numbers must agree to within 0.02 (Monte-Carlo noise). Then <code>✅ KL and reparameterisation OK</code>.",
             pitfall="Summing over the wrong axis gives a scalar instead of a value per sample and the assert may still pass by broadcasting, but the loss will be wrong later. Check the returned shape yourself."),
        dict(id="4.1c", title="Reading the KL: three written questions", kind="written",
             where="the ✍️ cell after Exercise 4.1",
             what="Compute a small KL by hand for the given μ and σ, say which dimension contributes what, find the posterior with KL = 0 and say what the decoder receives if every image were encoded that way, and explain why encoders predict log σ².",
             idea="A good answer contains: <ul>"
                  "<li>(a) the formula applied dimension by dimension, then the sum. Which term (mean offset or variance mismatch) is nonzero in each dimension? Recompute with your function.</li>"
                  "<li>(b) KL = 0 exactly when q equals the prior (L04 p.23). If all images give that q, the code carries no information about the image: keyword <em>posterior collapse</em> (L04 p.45).</li>"
                  "<li>(c) σ must be positive. A network output is any real number; exp makes it positive. Also numerically stable and the log of a variance appears in the KL.</li></ul>",
             check="Your hand result must agree with <code>gaussian_kl</code> on the same numbers. Keep the three parts (a), (b), (c) labelled.",
             pitfall="Do not answer (b) with only &quot;the KL is zero&quot;. The point is what that means for the decoder."),
        dict(id="4.2", title="The VAE loss (negative ELBO)", kind="code",
             where="function <code>vae_loss</code>, Exercise 4.2",
             what="For the Gaussian decoder with fixed σ = 0.1, return the batch-averaged total loss together with the reconstruction part and the KL part (the return line is already written for you).",
             idea="Loss = −ELBO = reconstruction + β · KL (L04 pp.31, 32, 45). <ul>"
                  "<li>Reconstruction: for a Gaussian decoder with fixed σ, −log p(x|z) is the squared error between image and reconstruction divided by 2σ², plus a constant we drop. Sum the squared error over the three image axes (channels, height, width), keep one number per image.</li>"
                  "<li>Average the per-image numbers over the batch. Do the same for the KL from Task 4.1b so both terms are on the same scale.</li>"
                  "<li>β only scales the KL. β = 1 is the true ELBO; other values are the β-VAE of Task 4.3 (L04 p.45).</li>"
                  "<li>Why the 2σ² factor matters: it sets how heavily reconstruction is weighted against the KL. A bigger σ means a weaker reconstruction term, more blur.</li></ul>",
             check="<code>✅ vae_loss OK | ConvVAE parameters: …</code>. Check 1: perfect reconstruction and a posterior equal to the prior give loss 0. Check 2: reconstructing all zeros gives the mean per-image sum of squares divided by 0.02.",
             pitfall="Averaging the squared error over pixels instead of summing, or dividing by σ instead of σ², changes the balance between the two terms and ruins the β experiment, even if no assert fires. The notebook cell also defines <code>train_vae</code>, <code>get_or_train</code> and a pose regressor: run the whole cell."),
        dict(id="4.3", title="Autoencoder versus VAE, and the beta trade-off", kind="written",
             where="Exercise 4.3 · run the training cell, read the table and two image grids · ✍️ three questions",
             what="Run the cell that trains (or loads) five models, a plain autoencoder and VAEs with β = 0.1, 1, 4, 16. Read the table (reconstruction error, KL, active units, identity similarity) and the two grids (reconstructions, samples from random z), then answer (a) to (c).",
             idea="A good answer uses your numbers and the ELBO terms. <ul>"
                  "<li>(a) What is special about the AE's codes: nothing forces them to follow N(0, I), so they form a cloud with gaps and a random z falls into a gap (L04 pp.9, 43, 44).</li>"
                  "<li>(b) Describe each column as β grows, then explain with the two ELBO terms. Which term gets more weight, what does that do to how much information the code may keep (L04 pp.32, 45)? Keywords: posterior collapse, active units, identity similarity versus the reference value for a different random face.</li>"
                  "<li>(c) Two different jobs: a compressor for latent diffusion needs faithful reconstruction (Lecture 6 idea, L04 p.50); a stand-alone generator needs codes that fill the prior. Name the β you would pick for each and why.</li></ul>",
             check="First run on a T4 takes a few minutes; later runs print <code>loaded … from …</code>. Expected pattern, not exact numbers: reconstruction error rises and KL falls as β grows, the number of active units shrinks, identity similarity drops. The plain AE reconstructs best but its random-z samples are the worst of the five.",
             pitfall="Training the five models on CPU takes very long. If the runtime restarts, the cached models in Drive are loaded instead of retrained, but only if <code>USE_DRIVE = True</code>. The cell needs <code>pandas</code>, which Colab already has."),
        dict(id="4.4", title="Latent interpolation and morphing attacks", kind="written",
             where="Exercise 4.4 · run the interpolation cell · ✍️ one question",
             what="Run the cell that decodes nine points on the line between two real people, and plots the FaceNet similarity of each point to A and to B. Explain why a face near the middle is a security problem for ID documents and what kind of detector is needed.",
             idea="Use the keyword card on interpolation (L04 p.49, reference slide on morphing attacks). <ul>"
                  "<li>Why it works at all: the KL makes neighbouring codes overlap, so every point on the line decodes to a plausible face (L04 pp.43, 49).</li>"
                  "<li>Read the plot: where do the two curves cross, and how high are they there? Compare with the &quot;different random face&quot; reference number from Task 4.3.</li>"
                  "<li>Morphing attack: one image that a recogniser accepts as identity A and as identity B. Connect it to the verification threshold from Exercise 3.</li>"
                  "<li>Detector idea: a morph-attack detector (does the image look like a blend of two faces) is a different task from face recognition. Why can a recogniser alone not catch it?</li></ul>",
             check="The figure shows the real face A, nine decoded faces and the real face B; the curve for A falls and the curve for B rises along α. Look for a crossing region where both are clearly above the unrelated-pair level.",
             pitfall="Do not move beyond the exercise: the course rules forbid creating or sharing manipulated images of real, identifiable people. Use the notebook's two faces only for the analysis, and do not save or post them."),
        dict(id="4.5a", title="Conditional generation: one code, three poses", kind="code",
             where="function <code>generate_with_pose</code>, Exercise 4.5",
             what="For a batch of codes z, decode the same codes three times, once per pose bin (left, frontal, right), and return the three image batches stacked.",
             idea="A conditional VAE models p(x | z, c): the decoder gets the code and the condition together (notebook lecture text, Sohn et al. 2015; the lecture slides do not cover the CVAE). <ul>"
                  "<li>The condition is a one-hot vector with three entries, the same format as the training labels created in the cell just above (a one-hot version of the pose bin).</li>"
                  "<li>It must be repeated for all <code>n</code> codes in the batch, so every row of the condition matrix is the same.</li>"
                  "<li>Look at how <code>decode</code> in <code>ConvVAE</code> takes its two arguments, and at <code>vae_sample</code> in the toolkit for how a code and condition are moved to <code>DEVICE</code>.</li>"
                  "<li>Same z, different c: the code must encode everything else (identity-like look, lighting), the condition should change only the pose.</li></ul>",
             check="No assert. A figure with 8 rows of three faces (left, frontal, right) built from the same z, then three printed lines with the pose meter's mean yaw of 500 generated faces per condition. Mean yaw must increase from left to frontal to right.",
             pitfall="The function returns tensors, but <code>z</code> arrives on the CPU while the model sits on <code>DEVICE</code>: a device mismatch error means something was not moved. Make sure the result has shape <code>[3, n, 3, 32, 32]</code> as the docstring says."),
        dict(id="4.5b", title="Does the CVAE obey its condition? Three written questions", kind="written",
             where="the printed yaw lines and the ✍️ cell after Exercise 4.5",
             what="Compare the measured yaw of generated faces with the yaw of real faces in the same bin, and answer: does the CVAE generate the requested pose and what stays the same across a row, why are generated turned faces less extreme and blurrier than real ones, and why is the pose measured by a separate network.",
             idea="A good answer uses the printed numbers and the images. <ul>"
                  "<li>(a) Measured yaw ordering versus condition, and how far the measured means move compared with the real means of each bin. What is shared across a row (the code z)?</li>"
                  "<li>(b) Two reasons, from different angles: the Gaussian decoder averages over uncertain details (blur, L04 p.45 and notebook lecture notes 4.3), and the KL weight β = 4 makes the code cheap so the model uses the condition only weakly. Add the rarity of turned faces in the training data (WP1).</li>"
                  "<li>(c) The condition passed in is only the request, not evidence of what was produced. An independent meter, trained on real faces and validated on unseen test people, measures the result. Mention: the meter has its own error.</li></ul>",
             check="Reference pattern (the notebook summary): the pose changes in the requested direction but weakly, under about one third of the real pose difference between bins. Your exact numbers will differ a little.",
             pitfall="Do not claim &quot;the model is bad&quot; without numbers: quote the measured means, the spread and the meter's correlation and MAE printed in the first cell of 4.5."),
    ],
    before=[
        ("easy", "A plain autoencoder reconstructs training faces very well. Why does decoding a random code z from N(0, I) usually give garbage?",
         ["Nothing makes the training codes fill that region, so a random z often lands in a gap",
          "The decoder is trained only on noise and never sees real codes",
          "The encoder outputs a distribution that is too wide"],
         0, "The AE's codes form an irregular cloud with holes; only the KL term pulls them to the prior" + c("L04 pp.9, 43, 44") + "."),
        ("easy", "In the reparameterised sample z = μ + σ·ε with ε ~ N(0, I), what are the derivatives of z?",
         ["∂z/∂μ = ε and ∂z/∂σ = 1",
          "∂z/∂μ = 1 and ∂z/∂σ = ε",
          "Both are 0, because z is random"],
         1, "The randomness sits in ε, so z is a plain shift and scale of μ and σ and gradients flow to the encoder" + c("L04 p.36") + "."),
        ("easy", "What does the encoder of a VAE output for one input image?",
         ["One latent code z, as in an autoencoder",
          "A reconstruction of the image from the latent code",
          "The mean and the log-variance of a Gaussian over z"],
         2, "Two heads, μ and log σ², J values each; z is then sampled" + c("L04 p.40") + ". The AE outputs a point, the VAE a distribution" + c("p.44") + "."),
        ("hard", "Gaussian decoder with fixed σ = 0.1. For one image the squared error summed over all pixels is 2.0. What is its reconstruction term (negative log-likelihood up to a constant)?",
         ["100, because 2.0 / (2 · 0.1²)",
          "200, because 2.0 / 0.1²",
          "10, because 2.0 / (2 · 0.1)"],
         0, "−log p(x|z) = ‖x − x̂‖² / (2σ²) + const = 2.0 / 0.02 = 100 (Python-checked). A small σ makes reconstruction errors very expensive relative to the KL" + c("L04 pp.32, 37") + "."),
        ("hard", "A posterior q = N((2, 0), diag(1², 2²)) is compared with the prior N(0, I). What is the KL (use ½ Σ (μ² + σ² − log σ² − 1))?",
         ["5.61",
          "2.00",
          "2.81"],
         2, "Dimension 1: ½(4 + 1 − 0 − 1) = 2.00. Dimension 2: ½(0 + 4 − ln 4 − 1) = 0.81. Sum 2.81; the wrong 5.61 is twice that (forgotten ½), 2.00 forgets the variance cost (computed in Python)" + c("L04 pp.22, 38") + "."),
        ("hard", "You train two VAEs with the same architecture, one with β = 1 and one with β = 16. On held-out faces, what do you expect for the β = 16 model?",
         ["Lower KL, higher reconstruction error, fewer active latent units",
          "Higher KL, lower reconstruction error, more active latent units",
          "Lower KL and lower reconstruction error, because the loss is smaller"],
         0, "A larger β weights the KL more, so the code is cheaper (lower KL, fewer active units) and information is lost (worse reconstruction). Taken to the extreme this is posterior collapse" + c("L04 p.45") + ". The two losses are not comparable across β."),
    ],
    written=[
        ("easy", "Task 4.1c: for the μ and σ given in the notebook, how much does each latent dimension contribute to the KL, and what does a KL of exactly 0 mean for the decoder's input?"),
        ("hard", "Task 4.3: why can the autoencoder not generate, and how do the reconstruction error, KL, active units and identity similarity change from β = 0.1 to β = 16? Explain the trend with the two terms of the ELBO."),
        ("hard", "Task 4.3: which of your five models would you use as the autoencoder for latent diffusion, and which as a stand-alone generator? Justify with your table and sample grid."),
        ("easy", "Task 4.4: around α = 0.5, where do your two similarity curves cross and how high are they? Why is such a face a security problem for ID documents and why can face recognition alone not detect it?"),
        ("hard", "Task 4.5b: how far does the measured yaw move with the condition compared with real faces? Give two reasons for the weak effect and the blur, and say why the pose is measured by a separate network."),
    ],
    pitfalls=[
        "Choose <em>Runtime → Change runtime type → T4 GPU</em>. Setup prints <code>device: cuda</code> or <code>cpu</code>. On CPU the five trainings of Task 4.3 and the CVAE of Task 4.5 take very long; use Colab for them and keep CPU for reading and the toy cells.",
        "Run cells top to bottom. The Setup cell defines paths and <code>pip_install</code>; the 📦 Toolkit cell defines the CelebA class, FaceNet, the yaw meter, <code>ResBlock</code>, <code>SmallResNet</code>, <code>pose_bin</code> and <code>generator_split</code>. Skipping either gives a <code>NameError</code>.",
        "Keep <code>USE_DRIVE = True</code>. The CelebA parquet files (valid + test, about 2.3 GB) must be in <code>My Drive/HCSD/celeba/</code>. The first run builds the working set and caches it in <code>My Drive/HCSD/data</code>.",
        "Trained models are cached by <code>get_or_train</code> as <code>.pt</code> files in <code>My Drive/HCSD/assets</code> (<code>ae</code>, <code>vae_beta0.1</code>, … <code>yawnet32</code>, <code>cvae_pose_b4</code>). If you fix <code>vae_loss</code> after a model was already trained and saved with a buggy version, delete that one file to retrain, otherwise the cell silently loads the old model. Exercise 6 needs the β = 0.1 VAE.",
        "Fix Tasks 4.1 and 4.2 before running 4.3: the five VAEs are trained with your <code>reparameterize</code>, <code>gaussian_kl</code> and <code>vae_loss</code>. A wrong loss still trains and gets cached, so the bug shows up only as odd samples much later.",
        "Replace each <code>raise NotImplementedError</code> line completely, and keep the return statement of <code>vae_loss</code>. Names used by later cells must stay: <code>rec</code>, <code>kl</code>, and the returned <code>[3, n, 3, 32, 32]</code> stack of <code>generate_with_pose</code>.",
        "Data ethics: the generators only see the training people; the test people stay unseen. Do not create, edit or share manipulated images of real, identifiable people (this includes the morphs of Task 4.4), and do not present generated faces as real.",
        "Numbers differ a little between runs and between CPU and GPU. Write your answers while the results are on screen and quote your own numbers; the conclusions must hold.",
    ],
)
