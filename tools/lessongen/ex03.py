L = "0003-l03-representation-learning-keywords.html"


def c(p):
    return f' <span class="cite">{p}</span>'


EXERCISE = dict(
    num="03", slug="representation-learning", title="Representation learning",
    subtitle="From classes to face embeddings: build MIRROR's verification report (ROC, AUC, EER, TAR@FAR), a hand-crafted baseline, CosFace/ArcFace heads and the InfoNCE loss, then test on people the model has never seen.",
    notebook="HCSD_Ex03_Representation_Learning_Student_v2.ipynb", lesson=L, lec="03", minutes="45",
    prev=("ex02-nn-preliminaries.html", "Exercise 02 guide"),
    next=("ex04-vaes.html", "Exercise 04 guide"),
    story="WP3 of Project MIRROR: the WP2 classifier only knows 62 people, but the partner's entry gate must verify people it has never seen. So every face becomes an embedding and two faces are compared by cosine similarity. You build the verification toolkit (ROC, EER, TAR@FAR), train your WP2 <code>SmallResNet</code> with margin-based losses on the 985 CelebA training people, evaluate on 3,000 fixed pairs of the 1,000 test people (disjoint, never seen), and compare with a pretrained FaceNet.",
    runtime="Guide estimate: about 6 minutes on a Colab T4 GPU (the notebook says about 15 minutes on CPU). The slow parts are the four training runs in Task 3.4 and, on the very first run of any notebook, building the CelebA working set (MTCNN landmark detection). Check that the Setup cell prints <code>device: cuda</code>.",
    win="You wrote {N} building blocks of the face-verification toolkit yourself (ROC and report, Eigenfaces baseline, CosFace/ArcFace head, InfoNCE, per-group error rates), passed every ✅ check, and can explain in an exam answer why margin losses give embeddings that work for unseen people.",
    reused="<code>roc_curve_points</code> and <code>verification_report</code> reappear in the Toolkit cells of Exercises 7, 8 and 12 and in the membership-inference audit of Exercise 11. <code>MarginHead</code> is reused in Exercise 7 and <code>info_nce</code> in Exercise 8 (CLIP). The pair protocol (<code>celeba_pairs</code>) and <code>facenet_embed</code> are the yardstick for the rest of the course, so a wrong line here silently distorts later results.",
    concepts=[(L, k, lab) for k, lab in [
        ("openset", "Closed-set, verification, identification"), ("embedding", "Embedding space and cosine decision"),
        ("backbones", "Backbones for faces"), ("contrastive", "Contrastive loss"), ("triplet", "Triplet loss and mining"),
        ("margins", "Margin-based softmax"), ("ce", "Step 1: cross-entropy"), ("normalise", "Step 3: normalise"),
        ("scales", "Step 4: scale by s"), ("addmargin", "Step 5: add a margin"), ("arcface", "ArcFace loss"),
        ("effect", "What the margin does"), ("simclr", "SimCLR and InfoNCE"), ("augsup", "Augmentations decide what the same means"),
        ("clip", "CLIP")]],
    tasks=[
        dict(id="3.1a", title="ROC points from scores and labels", kind="code",
             where="function <code>roc_curve_points</code>, Exercise 3.1 📦",
             what="Given similarity scores and 0/1 labels (1 = same person), return two arrays FAR and TAR describing the ROC curve, starting at the point (0, 0).",
             idea="A verification system accepts a pair when its score is at least a threshold. Sweep that threshold from high to low (notebook lecture notes 3.2; the verification idea itself is L03b p.2). <ul>"
                  "<li>The template already sorts the pairs from highest to lowest score. Lowering the threshold past one score accepts exactly one more pair.</li>"
                  "<li>TAR = share of genuine pairs accepted so far, FAR = share of impostor pairs accepted so far. Both are running counts divided by the total number of genuine or impostor pairs.</li>"
                  "<li>Both curves start at 0 (nothing accepted) and end at 1 (everything accepted). The docstring asks for the start point (0, 0) to be included.</li>"
                  "<li>Sanity: a good system reaches high TAR while FAR is still small, so its curve hugs the top-left corner.</li></ul>",
             check="No assert of its own: the check cell after 3.1b compares the AUC and TAR@FAR with scikit-learn. Quick own test: both arrays are non-decreasing, start at 0 and end at 1.",
             pitfall="Do not mix up the two counts: genuine pairs feed TAR, impostor pairs feed FAR. Remember that both must be divided by their own totals, not by the number of pairs overall."),
        dict(id="3.1b", title="Verification report: AUC, EER, TAR@FAR", kind="code",
             where="function <code>verification_report</code>, Exercise 3.1 📦",
             what="From the ROC points compute the area under the curve, the equal error rate and the best TAR at each requested FAR limit, and collect them in a dictionary called <code>rep</code>.",
             idea="Three summary numbers of one ROC curve (notebook lecture notes 3.2). <ul>"
                  "<li>AUC: area under TAR versus FAR. The curve is piecewise, so use a numerical area rule on the (FAR, TAR) points. 0.5 is chance, 1.0 is perfect.</li>"
                  "<li>EER: the operating point where FAR equals FRR, and FRR = 1 − TAR. Look for the point on the curve where those two error rates are closest and report that error rate.</li>"
                  "<li>TAR@FAR = x: among all points whose FAR is at most x, the best (largest) TAR. This is the security-relevant number: how many genuine users get in when at most a fraction x of impostors may pass.</li>"
                  "<li>The template below your TODO adds <code>best acc</code> to a dictionary named <code>rep</code>, so you must create <code>rep</code>. Read the assert cell to see which key names it uses (the FAR limits arrive through the <code>fars</code> argument).</li></ul>",
             check="<code>✅ report OK</code> with a printed dictionary of AUC, EER, two TAR@FAR values and best acc. The asserts check the AUC and TAR@FAR=0.1 against scikit-learn (tolerance 1e-6) and require 0.2 &lt; EER &lt; 0.3 on the synthetic random scores.",
             pitfall="If the AUC is off by a small amount, check that your ROC arrays really start at (0, 0) and that FAR is the x-axis. A negative AUC means x and y are swapped."),
        dict(id="3.2", title="Eigenfaces baseline (PCA)", kind="code",
             where="cell after the heading &quot;Exercise 3.2&quot;, replace the <code>...</code>",
             what="Fit PCA with 100 whitened components on the grey-scale training images, project the grey-scale test images, L2-normalise the rows, and call the result <code>E_eig</code>; the cell then scores the 3,000 pairs by cosine similarity.",
             idea="Eigenfaces = a hand-crafted baseline: coordinates in the principal components of the pixels (notebook lecture notes 3.1: Turk and Pentland, 1991; hand-crafted features are not on the L03 slides, which start from deep embeddings, L03b p.2). <ul>"
                  "<li>PCA is learned on the training images only. The test people must not influence it.</li>"
                  "<li>The same learned projection is then applied to the test images, in the order that the pair indices <code>i1</code>, <code>i2</code> expect (look at how <code>X_test</code> was built in the cell above).</li>"
                  "<li>Whitening rescales every component to unit variance, so no single direction dominates the cosine.</li>"
                  "<li>Normalise each row to length 1 so that the dot product in <code>pair_scores</code> is exactly the cosine (L03b p.3).</li>"
                  "<li>The helper <code>gray</code> already turns the image tensors into 1,024 grey pixel values.</li></ul>",
             check="A row of 8 eigenface images (the principal components as 32×32 pictures) and a printed report dictionary. The AUC should be clearly above 0.5 (chance); keep the number to compare with the learned embeddings in 3.5.",
             pitfall="The names <code>pca</code> and <code>E_eig</code> are used by later cells (the eigenface plot now and the t-SNE cell in 3.6). The notebook needs scikit-learn, which Colab has but the local virtual environment does not."),
        dict(id="3.3", title="CosFace and ArcFace margin head", kind="code + written",
             where="class <code>MarginHead</code>, method <code>forward</code>, Exercise 3.3 📦 · then the ✍️ question",
             what="Replace the <code>raise NotImplementedError</code> in <code>forward</code> so that only the target-class cosine of each sample is modified (CosFace: subtract a margin, ArcFace: add a margin to the angle, with a fallback for large angles) and the variable <code>logits</code> holds the result. Then answer the written question about the fallback.",
             idea="Margin-based softmax builds on cosine logits (L03b pp.8–12; the five steps, then the table on p.7). <ul>"
                  "<li>Before the TODO the template has already produced <code>cos</code> (cosines between normalised embeddings and normalised class weights) and a boolean <code>onehot</code> mask of the true classes. Steps 2 to 4 of the lecture are done: the logit is an angle, normalised, then scaled by s (applied after your TODO).</li>"
                  "<li>Step 5: penalise only the true class, so its logit becomes smaller and it has to win by a gap (p.12). Wrong classes keep <code>cos θ<sub>j</sub></code>.</li>"
                  "<li>CosFace: subtract the margin m from the cosine of the target (p.7, m ≈ 0.35). ArcFace: add m to the <em>angle</em> of the target, then take the cosine (p.7, m = 0.5). The angle is the arc-cosine of the cosine.</li>"
                  "<li>ArcFace fallback: where the angle plus m reaches π the cosine would increase again. The TODO comment names the replacement to use there, a linear penalty. Use it only on those entries.</li>"
                  "<li>Combine the modified target value and the untouched other cosines using the mask. The scale s is multiplied in on the last line.</li></ul>"
                  "Written: think about the shape of cos on [0, π] and beyond it. Is the target logit still decreasing as the sample moves away from its class centre? What does that do to the loss and gradient of a badly placed sample? Keywords: monotonic, penalty, gradient.",
             check="Two printed lines (<code>cosface</code> and <code>arcface</code> target logit) next to the logit that plain normalised softmax would give, and <code>✅ margin heads OK</code>. The self-check puts one sample at 60° from its class centre with s = 64; derive the two expected values by hand from the formulas on L03b p.7 before you run. A plot compares the three target-logit curves.",
             pitfall="Modify only the target column, not the whole row. Do not apply the margin when <code>y</code> is <code>None</code> (the template already returns early). Mind the units: the angle is in radians."),
        dict(id="3.4", title="Train softmax, CosFace and ArcFace embeddings", kind="written",
             where="cell &quot;Exercise 3.4&quot; (no TODO, run it) · feeds the table in 3.5",
             what="Run the cell that trains the same <code>SmallResNet</code> four times (plain softmax, CosFace m = 0.35, ArcFace m = 0.5, ArcFace m = 0.2) on the 985 training people, then read the loss and the verification report of each model on the unseen test pairs.",
             idea="Same backbone, only the head and loss differ (L03b p.7, p.13). <ul>"
                  "<li>Training is classification over the training identities with the margin head. At test time the head is dropped: only the normalised embedding is used and compared by cosine (L03b p.7, note &quot;Testing&quot;).</li>"
                  "<li>Test people are never in the training set (the assert in the protocol cell checks this). That is the open-set setting of L03b p.2.</li>"
                  "<li>Augmentation (your WP2 <code>augment</code>) is on, the schedule is your <code>warmup_cosine</code>.</li>"
                  "<li>Read the loss printed every 5 epochs for each head as well as the final report: a head can behave differently from the others during training, and the loss tells you whether it trained at all.</li></ul>",
             check="Four blocks of output, each ending with a line of AUC, EER, TAR@FAR and best acc, and a message naming the best small model by AUC. Models are stored as <code>ex03_*.pt</code> in the assets folder, so a rerun after a disconnect loads them instead of retraining.",
             pitfall="Seeds are fixed, so your table should be close to a reference run but not identical (CPU versus GPU). Do not judge a model by its training loss alone: different heads have different loss scales. To retrain, delete the matching checkpoint file."),
        dict(id="3.5", title="What does scale buy? FaceNet versus our small models", kind="written",
             where="cell &quot;Exercise 3.5&quot; (no TODO) · ✍️ three questions (a), (b), (c)",
             what="Run the FaceNet cell, which adds two rows (32 px upsampled input and native 160 px input) to the results table and the ROC plot, then answer questions (a) to (c).",
             idea="The table now compares all methods on the same 3,000 test pairs. <ul>"
                  "<li>(a) Rank by AUC and by TAR@FAR = 1 %. Compare softmax with CosFace and ArcFace (L03b p.13: compact classes with gaps), and ArcFace at m = 0.5 versus 0.2. Look at the training losses of 3.4 before you explain.</li>"
                  "<li>(b) Our model and FaceNet differ in data (985 people versus 9,131 people, 3.3 M images), resolution and architecture. Find two rows that differ in exactly one of these factors, and say what that isolates.</li>"
                  "<li>(c) TAR@FAR at 1 % versus best accuracy: think of what a false accept costs at an entry gate, about the 50 : 50 mix of genuine and impostor pairs in the protocol, and about how few impostor pairs sit at a low FAR (notebook lecture notes 3.2).</li></ul>",
             check="A pandas table with one row per method (two FaceNet rows and your results) and a ROC plot with a log-scaled FAR axis. FaceNet at 160 px should be the strongest by a clear margin; your small models are far below it.",
             pitfall="Rows must be compared on the same pairs and the same metric. Mind that TAR@FAR is read at one FAR, the log x-axis of the plot stretches the low-FAR region."),
        dict(id="3.6", title="Embedding geometry with t-SNE", kind="written",
             where="cell &quot;Exercise 3.6&quot; (no TODO) · 🎯 what to look for",
             what="Run the t-SNE cell, which projects the embeddings of the 10 test people with the most photos to 2-D for three embeddings (Eigenfaces, your best small model, FaceNet at 160 px) and look at how cleanly identities separate.",
             idea="t-SNE is a non-linear projection that preserves neighbourhoods (notebook intro of Exercise 3.6; not on the L03 slides), so compare cluster purity, not distances. <ul>"
                  "<li>A good embedding: small angle inside one person, large angle between persons (L03b p.3). In 2-D this should show as one colour per cluster.</li>"
                  "<li>Relate each panel to the AUC numbers of 3.5: does the picture agree with the table?</li>"
                  "<li>Do not read meaning into cluster sizes or the gaps between clusters. t-SNE only guarantees that nearby points stay nearby.</li></ul>",
             check="Three scatter plots with ten colours each. FaceNet should show the cleanest clusters; judge the other two panels yourself.",
             pitfall="This cell needs <code>pca</code> (3.2), <code>best</code> and <code>models</code> (3.4), and <code>facenet</code> (3.5). If you skipped one of those cells you get a NameError."),
        dict(id="3.7", title="Symmetric InfoNCE loss and the temperature", kind="code + written",
             where="function <code>info_nce</code>, Exercise 3.7 📦 · then the ✍️ question",
             what="Implement the symmetric InfoNCE (NT-Xent) loss for two batches of paired embeddings, where row i of each batch shows the same sample. Then read the table of how the loss and the weight on the hardest negative change with the temperature τ.",
             idea="InfoNCE = a softmax classification &quot;which of the N candidates is my positive?&quot; (L03b p.15; the same loss trains CLIP, p.18). <ul>"
                  "<li>Work with cosine similarities: normalise the embeddings first.</li>"
                  "<li>The N × N matrix of similarities divided by τ has the true positive of row i in column i; all other columns of that row are negatives.</li>"
                  "<li>The loss of a row is the cross-entropy (L03b p.8, step 1) of that row against its diagonal entry.</li>"
                  "<li>Symmetric: do the same in the other direction (columns instead of rows) and combine the two, as CLIP does for image to text and text to image.</li>"
                  "<li>Small τ sharpens the softmax, so the hardest negatives get most of the weight.</li></ul>"
                  "Written: read the column &quot;weight on hardest negative&quot; for τ from 1.0 down to 0.03. Compare with triplet mining (L03b p.6) and say how you would pick τ in practice. Keywords: sharpening, hard negatives, uniform weight, instability.",
             check="<code>assert</code> cell: perfectly aligned orthogonal views give a loss below 0.01 at τ = 0.1, and a random pairing differs from the aligned loss by more than 0.1 at τ = 1. Then a table for four temperatures; the printed uniform baseline for 150 people is 1/149, about 0.0067.",
             pitfall="The loss must be low for aligned pairs and high for shuffled pairs. If both are about equal, the target indices are wrong. The loss is a scalar, not a vector per row."),
        dict(id="3.8", title="Error rates for frontal versus non-frontal pairs", kind="code + written",
             where="cell &quot;Exercise 3.8&quot;, inner loop over groups · then the ✍️ questions (a), (b), (c)",
             what="For each group of pairs at one global threshold, compute the false accept rate and the false reject rate, store them as <code>far_g</code> and <code>frr_g</code>, and compare the groups for your small model and FaceNet.",
             idea="Definitions are those of the report in 3.1 (notebook lecture notes 3.2), restricted to one group. <ul>"
                  "<li>The mask <code>m</code> selects the pairs of the group. FAR = share of impostor pairs in the group with score at or above the threshold <code>thr</code>.</li>"
                  "<li>FRR = share of genuine pairs in the group with score below <code>thr</code>.</li>"
                  "<li>The threshold is the same for everybody, chosen so that overall FAR is 10 % on all pairs (a deployed system uses one threshold). Frontal means yaw below 0.15 from the WP1 yaw meter.</li>"
                  "<li>Fairness link: lecture 3 asks for evaluation across groups (L03b p.16 and p.19 warn about bias). We use a documented capture condition, pose, not sensitive labels.</li></ul>"
                  "Written: (a) read which group has the higher error and how large the difference is for each model. (b) Why one global threshold rather than the best threshold per group? Think about what a real gate does. (c) Link to WP1: how could synthetic data help, and what would you have to check?",
             check="Two lines of group sizes (frontal and non-frontal pairs with the number of genuine ones), then a table with four rows (2 models × 2 groups) with AUC, FAR and FRR. Because the threshold was set on all pairs, the FAR values of the two groups should average out near 0.10.",
             pitfall="The <code>raise NotImplementedError</code> sits inside the loop and must be replaced. Compute the rates inside the group only, not on all pairs, otherwise both groups show the same numbers. Both models must use their own threshold, which the template computes for you."),
    ],
    before=[
        ("easy", "At the entry gate a visitor presents an ID card with the claimed name, and the system must decide if the live face matches that card. Which task is this?",
         ["Closed-set classification over all known employees", "Verification (1:1): same person, yes or no", "Identification (1:N): search a whole watch list"],
         1, "Verification compares two photos and thresholds the similarity; identification searches a gallery" + c("L03b p.2") + ". Classification only works for the fixed set of trained people."),
        ("easy", "Two unit-length embeddings a = (0.6, 0.8) and b = (0.8, −0.6). What is their cosine similarity?",
         ["0, the vectors are orthogonal", "−1, the vectors point in opposite directions", "0.96, the vectors are nearly identical"],
         0, "For unit vectors the dot product is the cosine: 0.6·0.8 + 0.8·(−0.6) = 0.48 − 0.48 = 0" + c("L03b p.3") + ". Compare the slide pair (0.6, 0.8) and (0.8, 0.6) with cosine 0.96."),
        ("easy", "You raise the acceptance threshold of a verification system. What happens to FAR and TAR?",
         ["FAR rises, TAR falls, because the system is stricter about identity", "FAR falls and TAR rises, because impostors are rejected more often", "Both fall, because fewer pairs are accepted overall"],
         2, "A pair is accepted if its score is at least the threshold. A higher threshold accepts fewer pairs of every kind, so both FAR (impostors accepted) and TAR (genuine accepted) fall (notebook lecture notes 3.2). This trade-off is the ROC curve."),
        ("hard", "A sample is at angle θ<sub>y</sub> = 0.8 rad from its true class centre, scale s = 64. What is the ArcFace target logit with m = 0.5 (without the fallback)?",
         ["about 44.6, the plain cosine logit s·cos θ", "about 22.2, the CosFace logit with m = 0.35", "about 17.1, from s·cos(θ + m) = 64·cos 1.3"],
         2, "ArcFace adds the margin to the angle: 64·cos(0.8 + 0.5) = 64·0.2675 ≈ 17.1" + c("L03b p.7") + ". 44.6 is the plain cosine logit, 22.2 is CosFace (64·(0.697 − 0.35)). The margin makes the target logit smaller, so the sample must come closer."),
        ("hard", "The protocol has 1,500 impostor pairs. You want TAR at FAR = 0.1 %. How many impostor pairs may be accepted, and what does that mean for the estimate?",
         ["At most 1 pair, so the number rests on a single pair and is noisy", "At most 15 pairs, so the number is very stable", "At most 150 pairs, so the number needs no further care"],
         0, "0.1 % of 1,500 is 1.5, so at most one impostor pair may pass. Low FARs need many impostor pairs to be reliable (notebook lecture notes 3.2). At FAR = 1 % it is 15 pairs, which is why the notebook reports 1 % and 10 %."),
        ("hard", "A batch has N = 8 positive pairs. For one anchor, all 8 candidate similarities (the true positive and the negatives) are identical. What is the InfoNCE loss of that row?",
         ["8, because there are 8 candidates", "ln 8 ≈ 2.08, because the softmax probability of the positive is 1/8", "0.125, because the probability of the positive is 1/8"],
         1, "Equal similarities give a uniform softmax: p = 1/8 and the loss is −ln(1/8) = ln 8 ≈ 2.08" + c("L03b p.15") + ". The loss is the negative log of the probability, not the probability itself. This is the loss of an uninformative embedding."),
    ],
    written=[
        ("hard", "Task 3.3: without the fallback, what happens to the ArcFace target logit for θ &gt; π − m, and why would that be a problem during training?"),
        ("hard", "Task 3.5 (a): rank the methods by AUC and TAR@FAR = 1 %. Did the margin losses help compared with plain softmax, and did ArcFace with m = 0.5 and m = 0.2 both train well? Use your printed losses and the table."),
        ("easy", "Task 3.5 (b) and (c): which two rows isolate the effect of resolution and what do they show? Why is TAR@FAR = 1 % a better number for the entry gate than the best accuracy?"),
        ("hard", "Task 3.7: how does the weight on the hardest negative change with τ in your table? Relate this to hard-negative mining for triplets and to how you would choose τ."),
        ("easy", "Task 3.8: which group has the higher error for which model and by how much? Why one global threshold, and how could synthetic data help (what would you check)?"),
    ],
    pitfalls=[
        "Choose <em>Runtime → Change runtime type → T4 GPU</em> before running. The Setup cell prints <code>device: cuda</code> or <code>cpu</code>; on CPU the four training runs in 3.4 take many minutes. Local runs on this machine are CPU only, so use Colab for 3.4.",
        "Run cells top to bottom. The Setup cell defines paths and <code>pip_install</code>; the 📦 Toolkit cell defines <code>CelebA</code>, <code>SmallResNet</code>, <code>augment</code>, <code>facenet_embed</code> and the yaw meter. Skipping either gives a <code>NameError</code>. The protocol cell before 3.2 defines <code>i1</code>, <code>i2</code>, <code>pair_labels</code> and <code>X_test</code>; run it before any evaluation.",
        "Variables flow between cells: <code>pca</code> (3.2) is used by the t-SNE cell (3.6), <code>models</code> and <code>best</code> (3.4) by 3.6 and 3.8, <code>facenet</code> and <code>E_fn160</code> (3.5) by 3.6 to 3.8. If you restart the runtime, rerun everything above, the trained models reload from checkpoints.",
        "CelebA is read from <code>My Drive/HCSD/celeba/</code> (the six <code>valid-</code> and <code>test-</code> parquet files, about 2.3 GB; the <code>download_celeba()</code> shortcut fetches them). Keep <code>USE_DRIVE = True</code>. Naming trap: the <em>valid</em> split are our <em>training</em> people and the <em>test</em> split are the test people; the two sets do not share any person.",
        "The first run of a CelebA notebook builds a working-set zip with MTCNN landmark detection and downloads the FaceNet weights from GitHub into the assets folder. This is slow once and cached afterwards. The <code>facenet-pytorch</code> package is installed with <code>--no-deps</code> so Colab's PyTorch stays untouched.",
        "Replace each <code>raise NotImplementedError</code> or <code>...</code> line completely; the ✅ checks and the later cells depend on them. The checks for 3.1 and 3.3 use scikit-learn and your own formula respectively, so do not copy values from the output cells of other notebooks.",
        "Pandas and scikit-learn are needed (Colab has both). The local virtual environment of this workspace lacks them, so the notebook can be read locally but not fully run.",
        "Data rules of the course: use only the provided CelebA files, do not load photos of yourself or others, and do not use CelebA's sensitive or subjective labels (Male, Young, Pale_Skin, Attractive). Task 3.8 therefore uses head pose as a documented capture condition, not demographic groups.",
    ],
)
