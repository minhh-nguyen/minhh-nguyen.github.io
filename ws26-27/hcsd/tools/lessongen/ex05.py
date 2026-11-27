L = "0005-l05-gans-keywords.html"


def c(p):
    return f' <span class="cite">{p}</span>'


EXERCISE = dict(
    num="05", slug="gans", title="GANs: sharper faces and editable latent spaces",
    subtitle="Replace the VAE's likelihood by a learned critic: compare the two generator losses, provoke and fix mode collapse on a toy ring, train a DCGAN on faces, find a pose direction in its latent space and invert real faces.",
    notebook="HCSD_Ex05_GANs_Student_v2.ipynb", lesson=L, lec="05", minutes="45",
    prev=("ex04-vaes.html", "Exercise 04 guide"),
    next=("ex06-diffusion.html", "Exercise 06 guide"),
    story="WP5 of Project MIRROR: WP4's VAE makes faces, and even controls pose, but its samples are blurry. You swap the likelihood for a discriminator, analyse the adversarial game and its failure modes on a 2-D toy problem, train a DCGAN on the same training faces, and then do what made GANs famous: find a semantic (pose) direction in the latent space with WP4's 32-px pose meter and edit real faces of unseen people through GAN inversion.",
    runtime="Guide estimate: about 5 minutes on a Colab T4 GPU (the notebook says about 12 minutes on CPU). The 2-D toy runs (two trainings of 3,000 steps) always run on the CPU. Check that the Setup cell prints <code>device: cuda</code>. If the Exercise 4 models (<code>vae_beta1</code>, <code>yawnet32</code>) are not cached in your Drive, the notebook retrains them first, which adds time.",
    win="You implemented {N} pieces of the GAN story yourself (generator losses, gradient penalty, DCGAN training step, linear latent direction, inversion loop), passed every ✅ check, and can explain in an exam answer why the non-saturating loss exists, what mode collapse is, and how a latent direction and inversion edit a real face.",
    reused="The trained generator <code>dcgan32_G</code> is saved to your Drive by <code>get_or_train</code> and is reused in Exercises 6, 9 and 12 (the model zoo cell defines <code>get_gan</code>). The pose direction <code>n_pose</code> idea and the 📦 pose meter also come back later. If your training step has a bug, the broken generator gets cached and every later exercise inherits it: get the DCGAN right now.",
    concepts=[(L, k, lab) for k, lab in [
        ("gan", "GAN"), ("minimax", "Minimax objective"), ("optd", "Optimal discriminator"), ("iter", "One training iteration"),
        ("sat", "Saturation and non-saturating loss"), ("mode", "Mode collapse"), ("instab", "Instability"),
        ("r1", "R1 penalty"), ("lip", "Lipschitz discriminator"), ("dcgan", "DCGAN"), ("implicit", "VAE vs GAN"),
        ("arith", "Latent direction"), ("inv", "GAN inversion"), ("ifg", "InterFaceGAN"), ("pipe", "Invert, move, check")]],
    tasks=[
        dict(id="5.1a", title="Saturating and non-saturating generator loss", kind="code",
             where="cell: Exercise 5.1, functions <code>g_loss_saturating</code> and <code>g_loss_nonsaturating</code>",
             what="Implement both generator losses as functions of the discriminator <em>logits</em> (mean over the batch): the original minimax loss that G minimises, and the non-saturating loss that is used in practice.",
             idea="D outputs a logit <code>a</code>, and <code>D(G(z)) = σ(a)</code> (L05 p.7). <ul>"
                  "<li>Original minimax term for G: <code>log(1 − D(G(z)))</code>, minimised (L05 p.11). Non-saturating version: <code>−log D(G(z))</code> (L05 p.16).</li>"
                  "<li>Work with logits, not with probabilities: <code>log</code> of a sigmoid underflows when the logit is very negative. The notebook comment names the numerically stable PyTorch helper; your job is to work out how each of the two formulas is written with it.</li>"
                  "<li>Algebra to do on paper first: rewrite <code>1 − σ(a)</code> in terms of <code>σ</code> of the negated logit.</li>"
                  "<li>Both losses are averaged over the batch (the next cell multiplies by the batch length again to undo the mean).</li></ul>",
             check="<code>✅ both losses implemented correctly</code>: the assert compares autograd gradients with the two closed forms you can derive by hand (sigmoid-shaped in the logit). The printed line at <code>D(G(z)) ≈ 0.0025</code> shows a tiny saturating gradient next to a gradient close to 1 for the non-saturating loss.",
             pitfall="Keep the sign right: the first function is the loss to <em>minimise</em>, so it is a log of a number below 1 and negative. Use the logit as input, never apply <code>sigmoid</code> before the log."),
        dict(id="5.1b", title="Read the gradient plot: which loss teaches G early on?", kind="written",
             where="the plot after 5.1a · ✍️ one question",
             what="Explain the plot: which generator loss gives G a useful learning signal at the start of training, and do both losses have the same fixed point?",
             idea="A good answer has these keywords. <ul>"
                  "<li>Start of training: fakes are bad, <code>D(G(z)) ≈ 0</code>, the logit is very negative (L05 p.16).</li>"
                  "<li>Read the two curves at that left end: the gradient magnitude of the saturating loss vanishes there (<em>saturation</em>), the other one stays large.</li>"
                  "<li>Fixed point: where does each gradient vanish, and what does that say about the optimum <code>p<sub>g</sub> = p<sub>data</sub></code>, <code>D = ½</code> (L05 pp.10, 16)?</li>"
                  "<li>Mention why this matters for quiz-style exam questions (L05 p.18).</li></ul>",
             check="Your answer names: the non-saturating loss gives the strong early signal, the saturating one is flat where D(G(z)) is near 0, and both change the dynamics but not the goal.",
             pitfall="Do not say that the non-saturating loss &quot;trains a different objective&quot;. It changes the gradient, not where the game ends."),
        dict(id="5.2a", title="WGAN-GP gradient penalty", kind="code",
             where="function <code>gradient_penalty</code>, Exercise 5.2",
             what="Implement the gradient penalty of the WGAN-GP critic: the mean squared deviation of the critic's input-gradient norm from 1, evaluated on random points between real and fake samples. Then run the two toy trainings (vanilla GAN versus WGAN-GP) and read the plots.",
             idea="Source: the notebook's own lecture notes for 5.2 (the slides name WGAN-GP on L05 p.31 but give no formula; the Lipschitz idea ‖D‖<sub>Lip</sub> ≤ 1 is on L05 p.60). <ul>"
                  "<li>A critic with a 1-Lipschitz constraint cannot change faster than its input moves. The penalty enforces this softly: <code>λ · E[(‖∇<sub>x̂</sub> f(x̂)‖ − 1)²]</code>.</li>"
                  "<li>Where: <code>x̂</code> lies on a random point of the line between a real and a fake sample (the random weights <code>eps</code> are already drawn for you).</li>"
                  "<li>You need the gradient of the critic output with respect to its <em>input</em>, per sample. Think about what has to be switched on for the interpolates before the forward pass.</li>"
                  "<li>The penalty itself is later part of the critic's loss and gets differentiated again. Ask yourself which flag of the autograd call makes that possible (the notebook TODO names it) and why.</li>"
                  "<li>Norm per sample over the feature axis, then square the deviation from 1 and average over the batch.</li>"
                  "<li>Contrast with R1 (L05 p.31): R1 penalises the squared gradient norm itself, on real data only. Here the target norm is 1 and the points are interpolates.</li></ul>",
             check="The assert uses a linear critic with weights (0.6, 0.8), whose gradient norm is exactly 1 everywhere, so the penalty must be below 1e-10. The toy training then prints the plot grid with 'modes x/8' and 'near a mode' per snapshot.",
             pitfall="Per-sample norm, not a norm over the whole batch. If you forget to keep the graph for the second derivative, the code runs but WGAN-GP training does not learn."),
        dict(id="5.2b", title="Read the toy results: vanilla GAN versus WGAN-GP", kind="written",
             where="plot grid after 5.2a · ✍️ two questions (a) and (b)",
             what="(a) Describe how the vanilla GAN's samples evolve over the four snapshots. (b) Explain how WGAN-GP differs and why a Wasserstein critic with a gradient penalty helps.",
             idea="Use the 'modes x/8' and 'near a mode' numbers you see. <ul>"
                  "<li>(a) Does the vanilla GAN cover all 8 modes at any snapshot? Does the <em>set</em> of covered modes stay the same or jump around (L05 p.17: &quot;visits one mode at a time&quot;)? Are the points that exist sharp (quality) even if coverage is poor?</li>"
                  "<li>Mode collapse = insufficient coverage of the modes, not simply one image (L05 p.17). Name instability: oscillation instead of convergence (L05 p.30).</li>"
                  "<li>(b) The critic is not a classifier with a saturating output: it estimates a distance and keeps useful gradients even when real and fake supports do not overlap (compare JSD = log 2 for disjoint supports, L05 p.30).</li>"
                  "<li>The Lipschitz constraint keeps the critic smooth so G always gets a usable gradient direction (L05 p.60). Contrast the 5 critic steps per generator step.</li></ul>",
             check="Expected pattern (not verified here): the vanilla GAN keeps a small, changing subset of the 8 modes while looking tidy near them; WGAN-GP spreads over (almost) all 8 modes. Your exact counts can differ, the pattern should not.",
             pitfall="Report the number of modes <em>per snapshot</em>. One final number hides the oscillation, which is the main finding."),
        dict(id="5.3a", title="DCGAN training step: discriminator step, then generator step", kind="code",
             where="function <code>train_dcgan</code>, Exercise 5.3, the TODO inside the batch loop",
             what="Fill the single TODO in the batch loop so that every batch does one discriminator update and one generator update, and defines <code>loss_d</code> and <code>loss_g</code> that the line below uses. Running the cell trains the DCGAN (20 epochs) and caches the generator.",
             idea="This is one training iteration of the lecture (L05 p.13): two optimisers, D first, then G. <ul>"
                  "<li>D step: real images should get label real, generated images label fake. Use the provided <code>d_loss_fn</code> on the two logit vectors (it is the binary cross-entropy of the minimax game, L05 p.11).</li>"
                  "<li>The fakes in the D step must be <strong>detached</strong>: D is the only network being updated there, so no gradient should flow into G.</li>"
                  "<li>Clear old gradients of the right optimiser, backward, step. Gradients accumulate in PyTorch (Lecture 2).</li>"
                  "<li>G step: the fakes must stay attached to G now. Score them with the (just updated) D and use the provided non-saturating <code>g_loss_fn</code> (L05 p.16). Only G's optimiser steps.</li>"
                  "<li>Both optimisers (<code>optD</code>, <code>optG</code>) already exist above the loop: use the right one for the right network.</li>"
                  "<li>Monitoring: there is no loss that simply goes down. Watch samples, not just the numbers (L05 p.13).</li></ul>",
             check="No assert. The printout every 5 epochs shows D and G losses. They should stay in the same range of a few tenths to about 2 (no collapse to 0 for D, no explosion for G), and the next cell prints samples. <code>get_or_train</code> says <em>saved dcgan32_G → …</em> after training and <em>loaded dcgan32_G</em> on later runs.",
             pitfall="The cached generator is loaded <em>instead of training</em> if the file exists, so fixing your TODO later changes nothing until you delete <code>dcgan32_G.pt</code> from the assets folder. Keep the variable names <code>loss_d</code> and <code>loss_g</code>."),
        dict(id="5.3b", title="Compare DCGAN with the VAE, and test memorisation", kind="written",
             where="figures after the training cell · ✍️ two questions (a) and (b)",
             what="(a) Compare VAE and GAN samples visually and with the Laplacian sharpness number, and explain the difference through the training objectives. (b) The nearest training image of a GAN sample looks similar in pose and colour: are the samples copies, and why is the pixel-space nearest neighbour only a weak memorisation test?",
             idea="Use the three printed sharpness numbers. <ul>"
                  "<li>(a) Rank real, VAE, GAN by sharpness. VAE: likelihood or reconstruction term averages over uncertain details, so samples are blurry (WP4). GAN: only a learned critic judges how real it <em>looks</em>, so sharp but with typical artefacts (L05 pp.3, 59).</li>"
                  "<li>Add one sentence on the price of GAN sharpness: instability and possible loss of coverage (L05 p.59).</li>"
                  "<li>(b) Nearest neighbours in pixel space mostly match pose, colour and lighting, which dominate pixel distance. They say little about identity or about semantic copies.</li>"
                  "<li>What would a stronger test use (identity embeddings, Lecture 3) and how does this connect to the memorisation risk (L05 p.41; Exercises 11 and 12)?</li></ul>",
             check="Expected pattern (not verified here): the VAE has the lowest sharpness and the GAN is clearly sharper; GAN neighbours look alike in coarse appearance but not like duplicates.",
             pitfall="A high sharpness number is not a quality verdict: noise or checkerboard artefacts also raise it. Say what the number measures (high-frequency energy)."),
        dict(id="5.4a", title="Fit a linear latent direction by least squares", kind="code",
             where="function <code>fit_direction</code>, Exercise 5.4",
             what="Given latent codes <code>Z</code> and a measured attribute <code>y</code> (here the yaw from the pose meter), fit <code>y ≈ Z w + b</code> by least squares, return the unit direction <code>w/‖w‖</code> and the R² of the fit. The template already builds the matrix with an extra column of ones.",
             idea="InterFaceGAN idea in its simplest form (L05 pp.43, 46; lecture notes 5.3 for the regression variant). <ul>"
                  "<li>Assumption: the attribute changes approximately linearly with z. The gradient direction of that linear function is the direction to walk along: an edit is <code>z′ = z + α n</code> with <code>‖n‖ = 1</code> (L05 p.43).</li>"
                  "<li>Least squares: choose parameters that minimise the squared residuals. PyTorch has a solver for this (the TODO names it); it returns one parameter vector for the augmented matrix.</li>"
                  "<li>The extra column of ones exists so that a bias is fitted too. The bias shifts the attribute but is not a direction in latent space, so it must not enter the direction vector.</li>"
                  "<li>R² = share of the variance of <code>y</code> that the linear fit explains: compare the residual sum of squares with the total sum of squares around the mean. 1 = perfect, 0 = no better than the mean.</li>"
                  "<li>Normalise the direction so that α is a distance in latent units.</li></ul>",
             check="The cell prints <code>pose direction: R² = … | brightness direction: R² = … | cosine(pose, brightness) = …</code>. Expect a clearly positive R² for pose, a cosine near 0 between the two directions, and no error. There is no assert: sanity-check R² is between 0 and 1.",
             pitfall="Use the generator's own z (64-d) and the measured yaw of the <em>generated</em> faces, not CelebA labels. Check shapes: the solution has one more entry than the latent dimension."),
        dict(id="5.4b", title="Edit along the pose direction and read the table", kind="written",
             where="edit figure and table after 5.4a · ✍️ three questions (a), (b), (c)",
             what="(a) How well does a linear function of z explain pose (R²), and does an edit show only a head turn? (b) What happens to identity as |α| grows, and why? (c) The pose direction is almost orthogonal to the global-brightness direction, yet the edits visibly change lighting: how can both be true, and what does this say about the attribute model used?",
             idea="Read R², the mean-yaw column and the identity-similarity column. <ul>"
                  "<li>(a) Yaw should move monotonically with α. Look at the images for side effects: lighting, hair, expression (entanglement, L05 p.27).</li>"
                  "<li>(b) Identity similarity to α = 0 falls as |α| grows (L05 p.47: edits trade attribute change against identity). Think: large α pushes z into regions where the generator was rarely trained, and the identity embedding responds to the face as a whole.</li>"
                  "<li>(c) Cosine of 0 refers to <em>global mean brightness</em>. Lighting direction (left side brighter than right) has no net effect on the mean. Two different things; and the pose meter was trained on this data, where head turn and side lighting are correlated, so the direction inherits that confound.</li>"
                  "<li>Fix, in words: conditional editing that projects out another attribute's direction (L05 p.46).</li></ul>",
             check="Expected pattern: the yaw column grows with α, the identity column falls for large |α|. Your numbers differ, the pattern holds.",
             pitfall="R² is about the linear fit on the generated codes, not about edit quality. Do not equate high R² with a clean edit."),
        dict(id="5.5a", title="Optimisation-based GAN inversion loop", kind="code",
             where="function <code>invert</code>, Exercise 5.5",
             what="Write the loop that optimises the latent codes <code>z</code> (generator frozen) so that <code>G(z)</code> reproduces the target images, with a small penalty that keeps z close to the prior. Then the cell edits the pose of 6 faces of unseen test people.",
             idea="Inversion = find a code of a real image (L05 pp.44–45): <code>z* = argmin<sub>z</sub> ‖G(z) − x‖² + λ‖z‖²</code> (the slides use W and LPIPS; here it is the DCGAN's z and plain MSE). <ul>"
                  "<li>The <em>variables</em> being optimised are the codes. The generator's weights are frozen: the template already switches off their gradients and builds the optimiser over <code>z</code> only.</li>"
                  "<li>Loss part 1: reconstruction error per image (sum over channels and pixels), averaged over the batch. Part 2: the squared norm of z times <code>lam</code>, averaged over the batch. The prior term keeps z in the typical region of N(0, I), so the code still decodes to a face.</li>"
                  "<li>Each iteration follows the same pattern as every training step (clear gradients, backward, step); only what is optimised differs.</li>"
                  "<li>Compare with the VAE: its encoder gives a code in one pass. A GAN has none, so you pay with per-image optimisation (slow, accurate) (L05 pp.44–45, 59).</li></ul>",
             check="The notebook prints the time for inverting 6 faces and shows four rows: real, reconstruction, pose edit α = −2.5 and α = +2.5. No assert; the reconstructions should resemble the targets in pose and colour. Loss should go down: if the reconstruction row looks like one blurry average face, your loss is wrong.",
             pitfall="Make sure the sum is over pixels (large number) and not a mean, otherwise λ dominates and the codes shrink to 0. Use <code>.detach()</code> only on the returned result, as the template does."),
        dict(id="5.5b", title="Faithfulness of inversion, and legitimate use versus misuse", kind="written",
             where="figure and identity numbers after 5.5a · ✍️ two questions (a) and (b)",
             what="(a) How faithful are the inversions, visually and in identity similarity, and what limits them? (b) Name one legitimate use and one misuse of inversion plus editing of real faces.",
             idea="Use the two printed identity similarities. <ul>"
                  "<li>(a) Compare real↔inversion with real↔random GAN sample: the first should be clearly larger but far from 1. Limits: the generator has only 32 × 32 output, 64-d z, trained on a small face set; the target people were never seen by the GAN, so some faces lie outside what G can produce; the prior term and finite optimisation also limit the fit (L05 p.27: W+ is more expressive but less editable).</li>"
                  "<li>Check step: same person? compare face embeddings; use a cosine threshold (L05 p.47).</li>"
                  "<li>(b) Legitimate: for instance augmentation or pose balancing of a training set with a documented purpose (L05 p.41). Misuse: realistic manipulated faces of identifiable people, deepfakes (L05 p.41; Exercise 9). Say what safeguard you would add (consent, labelling, detection).</li>"
                  "<li>Course rule: do not create, edit or share manipulated images of real, identifiable people (Student Guide). The notebook only does it on research data inside the notebook.</li></ul>",
             check="Your answer contains a number-based statement for (a) and one concrete use plus one concrete misuse for (b), with a safeguard.",
             pitfall="Do not claim that high identity similarity means a perfect inversion: look at the pictures too."),
    ],
    before=[
        ("easy", "In the generator step of a GAN training iteration, what is updated and which label does D's output on the fakes get pushed towards?",
         ["Both G and D, with the fake label 0",
          "Only G, with D&rsquo;s output on the fakes pushed towards &ldquo;real&rdquo; (1)",
          "Only D, using the real images as targets"],
         1, "G learns only through D&rsquo;s gradient and wants <code>D(G(z)) → 1</code> while D stays fixed" + c("L05 pp.9, 11, 13") + "."),
        ("easy", "In the discriminator step, the fake images are detached from the generator. Why?",
         ["D&rsquo;s loss must not send gradients into G, because only D is updated in this step",
          "Detaching makes the fake images sharper before D sees them",
          "D cannot process images that still carry a gradient graph"],
         0, "Each network is updated with the other one fixed, once D, once G" + c("L05 p.13") + ". Detaching enforces that D&rsquo;s update does not touch G."),
        ("easy", "A toy GAN on 8 Gaussian modes generates points that are all very close to modes, but only 3 of the 8 modes are ever visited. What is this called?",
         ["Instability: the discriminator loss oscillates",
          "Memorisation: the generator copies training points",
          "Mode collapse: sharp samples, insufficient coverage"],
         2, "Mode collapse = insufficient coverage of the modes of the target, even if single samples look good" + c("L05 p.17") + ". Coverage here would be 3/8 = 37.5 %."),
        ("hard", "Early in training D(G(z)) = σ(−6) ≈ 0.0025. How much larger is the gradient magnitude (w.r.t. the logit) of the non-saturating loss −log D(G(z)) than of the original log(1 − D(G(z)))?",
         ["About 2.5 times larger",
          "About 400 times larger",
          "They are the same size"],
         1, "With <code>d = σ(a)</code> the saturating gradient is <code>d ≈ 0.0025</code>, the non-saturating one <code>1 − d ≈ 0.9975</code>, a ratio of about 403" + c("L05 p.16") + ". This is why the original loss &ldquo;saturates&rdquo;."),
        ("hard", "A critic has the input gradient (3, 4) at an interpolated point, so its norm is 5. What is the WGAN-GP penalty λ·(‖∇‖ − 1)² for λ = 10 at that point?",
         ["40, because ‖∇‖ − 1 = 4 times λ",
          "240, because ‖∇‖² − 1 = 24 times λ",
          "160, because (5 − 1)² = 16 times λ"],
         2, "The penalty squares the <em>deviation of the norm from 1</em>: <code>10 · (5 − 1)² = 160</code>. A norm of exactly 1 costs nothing, as in the notebook&rsquo;s self-check. R1 is different: it penalises the squared norm itself on real data" + c("L05 p.31") + "."),
        ("hard", "Inversion minimises ‖G(z) − x‖² + λ‖z‖² with λ = 10⁻³ for a 32×32×3 image (3,072 values), a per-value error of 0.05 and ‖z‖² ≈ 64. Which term dominates, roughly?",
         ["The reconstruction term, about 7.7 versus 0.064: the prior term only nudges",
          "The prior term, because ‖z‖² = 64 is larger than the error of 0.05",
          "Neither: both terms are about 0.06 and balance each other"],
         0, "Reconstruction: <code>3072 · 0.05² = 7.68</code>. Prior: <code>10⁻³ · 64 = 0.064</code>, about 120 times smaller. The prior only prevents drifting far from the typical region of z; the pixel error dominates (inversion objective" + c("L05 p.45") + ")."),
    ],
    written=[
        ("easy", "Task 5.1b: Explain the gradient plot. Which generator loss gives G a useful learning signal at the start of training, and do both losses have the same fixed point? Use the printed gradient values at D(G(z)) ≈ 0.0025."),
        ("hard", "Task 5.2b: Describe the 'modes x/8' numbers of the vanilla GAN across the four snapshots and say how WGAN-GP differs. Why does a Wasserstein critic with gradient penalty help, and what does it cost (critic steps per generator step)?"),
        ("easy", "Task 5.3b: Compare VAE and GAN samples with the three sharpness numbers and explain the difference through the training objectives. Are the nearest training images copies, and why is pixel distance a weak memorisation test?"),
        ("hard", "Task 5.4b: Use R², the yaw column and the identity column of your table. What does identity do as |α| grows and why? The pose and brightness directions are nearly orthogonal but edits change lighting: how can both hold, and what does that say about the attribute model?"),
        ("hard", "Task 5.5b: Judge your inversions with the two identity-similarity numbers: how faithful are they and what limits them? Give one legitimate use and one misuse of inversion plus editing, and one safeguard against the misuse."),
    ],
    pitfalls=[
        "Choose <em>Runtime → Change runtime type → T4 GPU</em>. The Setup cell prints <code>device: cuda</code> or <code>cpu</code>. On CPU the DCGAN training (20 epochs) and the 300-step inversion are slow; the 2-D toy runs on the CPU anyway.",
        "Run cells top to bottom. The Setup cell defines paths and <code>pip_install</code>; the 📦 Toolkit cell defines <code>CelebA</code>, <code>ConvVAE</code>, <code>SmallResNet</code>, <code>batches</code>, <code>get_or_train</code> and the pose utilities. Skipping either gives a <code>NameError</code>.",
        "Keep <code>USE_DRIVE = True</code> and allow Drive access. CelebA parquet files (valid + test, about 2.3 GB) must be in <code>My Drive/HCSD/celeba/</code>. The Exercise 4 models <code>vae_beta1</code> and <code>yawnet32</code> are loaded from <code>HCSD/assets</code> if cached; otherwise they are retrained (slower, but with the same split).",
        "The DCGAN is cached by <code>get_or_train</code> as <code>dcgan32_G.pt</code>. If you trained it with a bug (or want to retrain), delete the file in <code>HCSD/assets</code> and re-run, otherwise the notebook silently loads the old generator and your fixed TODO is never used. Exercises 6, 9 and 12 load the same file.",
        "GAN training is unstable and seed-sensitive: <code>set_seed</code> is called before training, but GPU results vary slightly between runs and machines. Judge the samples and the loss <em>ranges</em>, not exact numbers; D loss falling to about 0 or G loss exploding means D has won (compare L05 p.30).",
        "The toy plots show the pattern in the 'modes x/8' titles. A mode-collapse run is random: do not re-run until it looks &quot;nice&quot;. Report what you got and explain it.",
        "Replace the <code>raise NotImplementedError</code> line completely, in every TODO (two losses in 5.1, gradient penalty, training step, <code>fit_direction</code>, <code>invert</code>). If one is left, later cells fail in confusing ways. After fixing a TODO, re-run everything below it.",
        "Data-ethics rules from the Student Guide apply: do not load photos of yourself or others, do not share or re-upload CelebA, do not save or share edited faces of real, identifiable people, and never present generated faces as real. The inversion figure stays inside your notebook.",
    ],
)
