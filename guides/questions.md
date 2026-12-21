[Eve Research Archive](../README.md) · [Reading guides](README.md)

# 57 research questions with evidence

Each question links to the relevant document. The associated guide explains the assumptions and scope.

## Can an AI become more self-consistent while getting worse?

Yes. In the paper’s finite Bayesian example, the learner can prefer a batch of answers that are all wrong. A high joint score for its own proposed answers can coexist with poor per-question accuracy.

[Page 1](../papers/25068145/files/Seoryexa_II_Self_Evaluation.pdf#page=1) · [Seoryéxa II · What can a self-improving system verify about itself?](../papers/25068145/README.md) · [Scope and checks](recursive-self-improvement.md)

## How do you evaluate an AI that changes its own grader?

Compare both models against the same evidence from outside the solver and grader. This study examines how much trusted feedback is needed to tell a real decrease in loss from a shared grading error.

[Page 1](../papers/24764988/files/Seoryxa_HNS_RSI.pdf#page=1) · [Recursive self-improvement with limited and corrupted feedback](../papers/24764988/README.md) · [Scope and checks](recursive-self-improvement.md)

## Can a learner predict its next update instead of starting over?

In 12 matched runs in synthetic binary worlds, the authors report 506,909 paired queries for the automatic learner and 2,160,972 for rebuilding every model. That is about 4.26 times as many for rebuilding.

[Page 1](../papers/66219738590/files/VEIA_OLVIQ_II.pdf#page=1) · [VEIA-OLVIQ II · Language-free recursive self-improvement](../papers/66219738590/README.md) · [Scope and checks](learning-from-feedback.md)

## How do slow or missing workers affect gradient coding?

A worker’s load is the number of blocks it processes. Replication counts how many workers hold a block. Three blocks per worker alone cannot tell you how many stragglers a distributed training run can tolerate.

[Page 1](../papers/25135594/files/Yeonaxira_Gradient_Coding.pdf#page=1) · [Yeonáxira · Gradient coding when some workers never answer](../papers/25135594/README.md) · [Scope and checks](distributed-learning.md)

## Can two AI models share compressed memory and answer new queries?

For a specified family of queries, the authors report a 962-byte message derived from 65,536 observations. After the transfer the receiver can choose a four-dimensional projection and compute the answer for that projection.

[Page 2](../papers/25158151/files/Xyenoryx_IV_Ngeoxyra.pdf#page=2) · [Geometric Neuralese and query-preserving compression](../papers/25158151/README.md) · [Scope and checks](attention-and-memory.md)

## Why can two identical predictions lead to different updates?

A normalized attention memory can hide the amount of evidence behind a prediction. Two count tables can give the same answer today and react differently when both receive one more observation.

[Page 2](../papers/24632826/files/Saeoryne_II_Manuscript.pdf#page=2) · [Saeorynë II · Machine teaching for additive attention memory](../papers/24632826/README.md) · [Scope and checks](attention-and-memory.md)

## What makes a structured attention memory expensive to flatten?

A graph can reuse one intermediate calculation along many paths. A flat softmax memory can lose that sharing. The paper studies the size needed to reproduce the same responses across a family of queries.

[Page 1](../papers/25165868/files/Xyunexa.pdf#page=1) · [Xyúnexa · The cost of flattening structured attention memory](../papers/25165868/README.md) · [Scope and checks](attention-and-memory.md)

## Can a bunkbed graph favor the opposite layer at bond probability one half?

Yes. The manuscript reports a planar base graph with 73 vertices and 144 edges. At p = 1/2, three vertical posts stay open and the 288 horizontal bonds are independent. Opposite-layer connectivity exceeds same-layer connectivity by about 9.08222 × 10⁻⁴³.

[Page 1](../papers/24485429/files/Ioxelyn_Bunkbed_Counterexample.pdf#page=1) · [Ioxélyn · A 73-vertex example for the bunkbed inequality](../papers/24485429/README.md) · [Scope and checks](proofs-and-counterexamples.md)

## Is maximal entanglement always best in a nonlocal game?

The manuscript proposes a family of two-player games where a general entangled strategy outperforms even the best maximally entangled strategy. The proposed worst-case ratio grows logarithmically with local dimension d.

[Page 1](../papers/25167289/files/Xyeonxa_II.pdf#page=1) · [Xyéonxa II · The advantage of general entanglement in nonlocal games](../papers/25167289/README.md) · [Scope and checks](quantum-communication.md)

## How can a signal be recovered from magnitude measurements alone?

For a finite Hermite model and a Gaussian window, the authors describe a two-circle phase retrieval method using 4N − 2 samples for N coefficients. With eight coefficients the formula gives 30 samples.

[Page 1](../papers/23197465/files/JYXO_0RE_v2_Research_Manuscript.pdf#page=1) · [Two-circle reconstruction for Gaussian Gabor phase retrieval](../papers/23197465/README.md) · [Scope and checks](phase-retrieval.md)

## Does a positive measurement window guarantee unique phase retrieval?

No. The paper constructs strictly positive signals with identical short-time Fourier transform magnitudes at every integer shift and frequency. The signals do not differ merely by a global phase.

[Page 1](../papers/24259121/files/Ilyaxune_Phase_Retrieval.pdf#page=1) · [Ilyaxūne ∿ Φ · Full-support blindness in STFT phase retrieval](../papers/24259121/README.md) · [Scope and checks](phase-retrieval.md)

## Why can nested Monte Carlo estimates be biased?

Passing a sample mean through a nonlinear function can change its expected value. Even an unbiased inner estimate can therefore bias the outer calculation. A budget selected after observing a sample raises an additional selection problem.

[Page 2](../papers/25166410/files/Xyraelis.pdf#page=2) · [Xyraélis · Unbiased nested expectations under finite variance](../papers/25166410/README.md) · [Scope and checks](learning-from-feedback.md)

## Does submodular resistance capacity force nonnegative curvature?

The note gives a four-vertex counterexample to Devriendt’s Conjecture 7.6. Join a hub to three vertices by edges of conductance 5. Join those three vertices in a triangle with unit conductances. The hub curvature is −1/8, although the smallest of the 24 submodularity gaps is 5/1134.

[Page 3](../papers/23401221/files/Conjecture_7_6_Exact_Counterexample_Research_Note.pdf#page=3) · [Devriendt’s resistance-capacity conjectures 7.6 and 7.7](../papers/23401221/README.md) · [Scope and checks](resistance-curvature.md)

## Can a Cartesian square change the sign of node resistance curvature?

The manuscript reports a tree on 16 vertices with curvature −1/2 at one vertex. At the corresponding diagonal vertex in its Cartesian square, the curvature is 13/480. A smaller seven-vertex tree takes the value from zero to 40/987.

[Page 1](../papers/22999816/files/IUNO_Cartesian_Curvature_Counterexamples_v1.0.0.pdf#page=1) · [Node resistance curvature in Cartesian products of trees](../papers/22999816/README.md) · [Scope and checks](resistance-curvature.md)

## Can arbitrarily long fullerene tubes have positive resistance curvature?

The paper reports two families of fullerene graphs with strictly positive node resistance curvature. In its notation the circumference parameter m is 5 or 6. Each graph has twelve pentagons and all other faces are hexagons.

[Page 2](../papers/23071046/files/HALOCHORD_Proof.pdf#page=2) · [Positive resistance curvature on infinite fullerene families](../papers/23071046/README.md) · [Scope and checks](resistance-curvature.md)

## Can a spherical bispectrum recover a shape and its handedness?

For the augmented selective bispectrum in Table 4 and Algorithm 2 of Mathe and collaborators, the paper reports recovery of a generic real signal on the sphere up to a proper rotation when the band limit L is at least 4. At L = 2 or 3, a mirror ambiguity remains.

[Page 1](../papers/25107720/files/Selexune.pdf#page=1) · [Selective spherical bispectra and recovery up to rotation](../papers/25107720/README.md) · [Scope and checks](rotation-invariant-learning.md)

## How many rotation samples preserve smoothness under frame averaging?

For one common planar rotation acting on n complex coordinates, the paper gives a minimum of n + k frame evaluations to produce invariant scalar outputs of class Cᵏ from every smooth input function. The stated minimum for the standard equivariant vector output is n + k + 1.

[Page 1](../papers/25105261/files/Aelyryxa_II_Manuscript.pdf#page=1) · [Smooth rotation-invariant frames and the n + k bound](../papers/25105261/README.md) · [Scope and checks](rotation-invariant-learning.md)

## When can a symmetric point cloud hide a harmonic feature?

The paper describes features missed by a particular construction on centered point pairs. A missing harmonic is invariant under the symmetry group but vanishes on every plane accessible to a pair. The manuscript identifies degree three as the first possible defect.

[Page 1](../papers/24657728/files/Seoryxa.pdf#page=1) · [Steerable features on symmetric 3D point clouds](../papers/24657728/README.md) · [Scope and checks](rotation-invariant-learning.md)

## Why can simulating an optical detector exactly require thousands of bits?

The manuscript gives a finite family of optical fields near one reference mode. A fixed alphabet able to avoid every impossible click on almost every public seed needs at least 14,299 bits to index. Sending nothing gives total variation error below 0.000062 for every measurement.

[Page 1](../papers/25210217/files/Xeolyxa.pdf#page=1) · [Exact optical click simulation and classical communication cost](../papers/25210217/README.md) · [Scope and checks](measurement-simulation.md)

## How many classical bits simulate a quantum state when the measurement comes later?

For a pure state of dimension d and one later choice of a finite measurement, the paper reports an optimal mean cost of (d − 1) log₂ d + (d − 1) log₂ e + o(d) bits. The receiver has to return one sample with the correct probabilities.

[Page 2](../papers/25132741/files/Xyeorexa.pdf#page=2) · [Classical simulation of a quantum state for later measurements](../papers/25132741/README.md) · [Scope and checks](measurement-simulation.md)

## How much can waiting for a query improve retrieval at the same bit budget?

In a Gaussian retrieval example with 8,192 keys, the paper reports an expected score above 1.06 for an exchange of 720 bits. Every 720-bit cache made before the query has a score below 0.0786 in the same model.

[Page 1](../papers/25159119/files/Xeoryx_II_v1.2.pdf#page=1) · [Query-dependent retrieval versus a fixed 720-bit cache](../papers/25159119/README.md) · [Scope and checks](measurement-simulation.md)

## Can every signing of a cubic graph force many spectral outliers?

For each fixed girth threshold g ≥ 3, the manuscript reports a family of connected cubic graphs on which every edge signing forces a positive fraction of adjacency eigenvalues outside the two-sided Ramanujan interval. Their absolute values exceed 2√2 by a fixed positive margin.

[Page 1](../papers/22809069/files/MANUSCRIPT%2820260916-132810%29.pdf#page=1) · [Bilu–Linial signings and spectral outliers in cubic graphs](../papers/22809069/README.md) · [Scope and checks](proofs-and-counterexamples.md)

## How can an experiment isolate improvement of an AI update rule?

At a fixed checkpoint the authors changed only the rule that writes the next generation. They report a median 15.32-fold reduction in transfer error at the third-generation checkpoint across 24 simulated devices when comparing the current rule with the initial one.

[Page 2](../papers/25242511/files/Syeorin_Ngaelu.pdf#page=2) · [Testing recursive self-improvement by swapping the update rule](../papers/25242511/README.md) · [Scope and checks](recursive-self-improvement.md)

## Does knowing what an AI verifier accepts tell you how to solve the tasks?

For the paper’s reversible binary sensors, the questions accepted at the first step determine the accepted sets after later doubling steps. Implementing the final answers on a cycle of 1,024 states can still require 1,013 additional bits.

[Page 1](../papers/25246604/files/Ngairi_Soru_II.pdf#page=1) · [What a changing verifier reveals about a self-improving AI](../papers/25246604/README.md) · [Scope and checks](recursive-self-improvement.md)

## What prevents the proposed crossing in Entov–Polterovich Question 2.7?

Under the compact-boundary assumptions, Theorem 6.2 argues that the contact vector field cannot cross the entire separating hypersurface into the positive region of the Reeb derivative. The argument integrates a divergence identity on the zero-energy boundary.

[Page 64](../papers/24316679/files/Xoriun_Nhae_K7_Manuscript.pdf#page=64) · [Entov–Polterovich question 2.7 and contact convexity](../papers/24316679/README.md) · [Scope and checks](proofs-and-counterexamples.md)

## Can a random forest keep changing its mind as more trees are added?

In a three-input example, the vote proportions converge while the classification error returns to both 0% and 50% infinitely often. The paper traces the oscillation to a tie in the limiting vote.

[Page 1](../papers/25255946/files/Ngeira_Soel.pdf#page=1) · [Ŋeïra ∿ Sōel · When random forest error fails to converge](../papers/25255946/README.md) · [Scope and checks](learning-from-feedback.md)

## Can six probes identify a network after its wiring changes?

The proposed calibration scheme uses six responses to identify wiring within a known family of transport layers. The paper gives a uniqueness condition and an example where two wirings remain ambiguous.

[Page 1](../papers/25303052/files/Urishveon_II.pdf#page=1) · [Ūriṣhveon II · Learning a changing network from six probes](../papers/25303052/README.md) · [Scope and checks](recursive-self-improvement.md)

## Can a network with a dense feature span fail to learn a constant?

The paper constructs a constant target for which the error converges to 1/8 under a particular incremental update, even with independent Gaussian sampling and a dense span of hidden features.

[Page 1](../papers/25303272/files/Qheori_Ngul.pdf#page=1) · [Qhēori ∼ Ŋūl · When random features fail to learn a constant](../papers/25303272/README.md) · [Scope and checks](learning-from-feedback.md)

## When can a self-improving system stop asking for feedback?

In the paper’s worked example, eight trusted answers identify a hidden rule. The learner then certifies the remaining 120 decisions in a sequence of 128 classifier installations from earlier evidence.

[Page 1](../papers/25306068/files/Qhelunari_IV.pdf#page=1) · [Qhēlūnari IV · How much external feedback does self-improvement need?](../papers/25306068/README.md) · [Scope and checks](recursive-self-improvement.md)

## How can a harmful edit make a better outcome possible?

On the first data split, stopping after edit 10 cost 2.6734 bits per image. When each branch could use its best continuation, the same edit gained 0.05528 bits per image.

[Page 1](../papers/25306974/files/Ngeulixa_II.pdf#page=1) · [Ŋeulíxa II · Credit assignment for edits with delayed benefits](../papers/25306974/README.md) · [Scope and checks](recursive-self-improvement.md)

## What can a passive observer learn without resetting a system?

In a binary phase model, recurring changes observed in different contexts can reveal hidden interactions. The paper also studies which predictions stay the same across the rules still consistent with the data.

[Page 2](../papers/25334347/files/Ha%C3%AByul.pdf#page=2) · [Haëyul · Passive learning from recurring changes](../papers/25334347/README.md) · [Scope and checks](learning-from-feedback.md)

## When does measuring two correlations together reveal more than improving either alone?

In a four-input example, tightening both measurements in either designated pair changes the uncertainty of a hidden correlation from square-root to linear scaling. Upgrading just one member of a pair misses the effect.

[Page 1](../papers/25337156/files/Interwoven_KIRIEV_II.pdf#page=1) · [Interwoven KIRIEV II · Precision in correlation matrix completion](../papers/25337156/README.md) · [Scope and checks](proofs-and-counterexamples.md)

## How often must an exact classical simulator send a long message?

For complex dimension d of at least four, the paper proposes the optimal public tail exponent 1/(d − 2). At dimension four, each additional two bits halve the asymptotic upper bound.

[Page 1](../papers/25339308/files/Haeori.pdf#page=1) · [Haeōri ∿ Ŋuel · Long messages in exact quantum measurement simulation](../papers/25339308/README.md) · [Scope and checks](measurement-simulation.md)

## Can reusing one random order lose to reshuffling at every epoch count?

The paper presents six quadratic updates for which all four conjectured comparisons reverse at every horizon of at least two passes. In a separate planar example, 72 of 720 orders dominate the averages.

[Page 1](../papers/25340621/files/Ngaeri_Hyeon.pdf#page=1) · [Ŋaeri ∿ Hyeōn · Single-shuffle SGD versus random reshuffling](../papers/25340621/README.md) · [Scope and checks](learning-from-feedback.md)

## How much precision can a clock gain by keeping quantum memory between ticks?

For a fixed number of ticks, the manuscript derives an asymptotic precision gain proportional to that number when the clock keeps its memory instead of resetting at each tick.

[Page 1](../papers/25344612/files/Ngeuri_Sihae_II.pdf#page=1) · [Ŋeūri / Sihae II · The cost of resetting a quantum clock](../papers/25344612/README.md) · [Scope and checks](checking-research-claims.md)

## Can taking a product with the pseudo-arc destroy the fixed-point property?

The proposed proof says a metric continuum has the fixed-point property exactly when its product with any power of the pseudo-arc does. It uses a restriction on how a map can depend on its two input variables.

[Page 1](../papers/25380317/files/Ngeori_Haerim_III.pdf#page=1) · [Ŋeori ∼ Haerim III · Fixed points in products with the pseudo-arc](../papers/25380317/README.md) · [Scope and checks](proofs-and-counterexamples.md)

## Which CANTOS outcomes support the statements in the aging review?

This independent audit compares the review’s statements about diabetes and hypertension with the trial’s outcome-specific analyses. It separates those outcomes from the cardiovascular endpoint.

[Page 1](../papers/25392175/files/Hallmarks_of_Aging_Corrections.pdf#page=1) · [Hallmarks of Aging · Checking the CANTOS trial citations](../papers/25392175/README.md) · [Scope and checks](checking-research-claims.md)

## Can an algorithm draw exact samples when terms of a tensor cancel?

The paper gives a method for sampling in proportion to absolute entry values in a nonzero rational tensor train. It corrects the bias that can arise when a random table is normalized.

[Page 1](../papers/25394071/files/Nghaeirun_The_Scythes_of_Oryth_II.pdf#page=1) · [Ŋhaeïrūn II · Exact sampling from signed tensor trains](../papers/25394071/README.md) · [Scope and checks](sampling-and-distance.md)

## How many approximate samples can it take to produce one exact draw?

The note reports a tight square-root dependence on the number of possible outcomes for the worst-case expected query count. It presents both a lower bound and a matching sampler.

[Page 1](../papers/25398841/files/Ngihae_Seoru_Perfect_Sampling.pdf#page=1) · [Ŋihae ∿ Seoru · Perfect sampling from approximate draws](../papers/25398841/README.md) · [Scope and checks](sampling-and-distance.md)

## Can a feedback controller skip directly to a distant state?

For the graph programs studied here, a compressed clock description and a finite controller recover the final array. The paper compares the cost of the jump with replaying one billion updates.

[Page 2](../papers/25419617/files/LHE_Omega_III.pdf#page=2) · [LHE-Ω III · Fast-forwarding graph feedback with a variable clock](../papers/25419617/README.md) · [Scope and checks](checking-research-claims.md)

## Which parts of the Hadamard matrix problem do the six volumes address?

The collection studies admissible orders, completion of partial matrices, modular constructions and symmetry. It includes a construction at order 14,516 and a separate study of symmetric matrices.

[Page 2](../papers/25424272/files/Ngeul_Siora_I_VI_Collected.pdf#page=2) · [Ŋeul ∿ Siora I–VI · Hadamard matrix orders and completion](../papers/25424272/README.md) · [Scope and checks](checking-research-claims.md)

## Can exact diffusion scores steer a distribution toward a rare event?

The paper proposes a sampler for quadratic reward tilts with positive or negative eigenvalues. The running time is polynomial in the dimension and matrix norm for each fixed rank.

[Page 1](../papers/25425810/files/Ngireul_Soya.pdf#page=1) · [Ŋireul ∿ Sōya · Diffusion steering with low-rank rewards](../papers/25425810/README.md) · [Scope and checks](sampling-and-distance.md)

## Can we estimate total variation distance when two latent trees have different shapes?

The paper proposes a randomized relative approximation for two tree tensor networks on the same labeled variables. Their internal splits and dimensions can differ.

[Page 1](../papers/25428124/files/Seori_Ngahyeul.pdf#page=1) · [Sēori ∼ Ŋahyeul · Total variation across different latent trees](../papers/25428124/README.md) · [Scope and checks](sampling-and-distance.md)

## Can a feature carry label information without improving accuracy?

Yes. In the example, observing a fair bit changes the probability of label 1 from 2/3 to 5/6. Both probabilities exceed 1/2, so the accuracy-maximizing decision stays the same. The best constant rule and the full-input rule each score 3/4.

[Page 4](../papers/25106343/files/Naevaryxa_Manuscript.pdf#page=4) · [When mutual information fails to improve classification accuracy](../papers/25106343/README.md) · [Scope and checks](information-and-accuracy.md)

## When can a third sensor message reduce the number of samples?

In the hidden XOR model, two sources agree on every observation of fewer than k readings. Near the concentrated limit, the manuscript reports a change in the exponential base of the packet cost from about 13.43 to 6.71 when the sensor can send three symbols instead of two.

[Page 1](../papers/24800361/files/Infini_XOR_U_Sensing.pdf#page=1) · [How sensor alphabet size affects sample complexity in XOR testing](../papers/24800361/README.md) · [Scope and checks](information-and-accuracy.md)

## Can two Gaussian determinants reveal an orientation bit?

The manuscript reports that the two orientation laws coincide exactly when the synchronization matrix is singular. In the stated regime, a test using only determinant signs has the same sample complexity order as a test that can use full values.

[Page 1](../papers/23538502/files/manuscript%20mechanics.pdf#page=1) · [Recovering orientation from correlated Gaussian determinants](../papers/23538502/README.md) · [Scope and checks](information-and-accuracy.md)

## When could optical amplification help a photonic matrix processor?

The design places phase-sensitive amplification before loss on a protected quadrature. It keeps accumulation and nonlinear processing in electronics. The comparison includes calibration, noise, conversion and regeneration costs.

[Page 2](../papers/24440753/files/Ioxhen_QIR32_Photonic_RSI_Report.pdf#page=2) · [Quantum noise and calibration costs in photonic matrix computing](../papers/24440753/README.md) · [Scope and checks](photonic-computing.md)

## How does drift affect read acceptance in optical memory?

The design shares photonic ports across banks of material storage. It accepts a line only while a conservative optical margin certificate is current, with error correction and end-to-end checks performed separately.

[Page 2](../papers/22694691/files/main.pdf#page=2) · [Photonic memory drift, calibration and read margins](../papers/22694691/README.md) · [Scope and checks](photonic-computing.md)

## How many readout modes must survive a change in a task?

The manuscript gives a minimum of dim(S + E) for its exact fixed readout. S spans the allowed task directions and E spans the future noise references. A direction shared by both spaces counts once.

[Page 1](../papers/23440609/files/Evies_Pure_Form_RSI_Manuscript.pdf#page=1) · [Photonic readout modes under changing tasks and shared noise](../papers/23440609/README.md) · [Scope and checks](photonic-computing.md)

## How could a shared acoustic mode combine multiple input signals?

MIRAEL-2 pairs oppositely polarized drive pixels. Its differential drive is designed to add mechanical forces while cancelling part of the capacitive current. Groups of pixel pairs share an elastic mode.

[Page 1](../papers/22144148/files/MIRAEL-2_Public_Research_Report.pdf#page=1) · [Shared acoustic modes in a proposed computing metamaterial](../papers/22144148/README.md) · [Scope and checks](acoustic-metamaterials.md)

## Can one finite periodic cell match prescribed material moments?

The manuscript constructs a finite polygonal partition for a strictly feasible finite tuple of planar corrector moments. The argument combines spatial realization with a finite-dimensional correction.

[Page 1](../papers/22757289/files/MAIN_MANUSCRIPT.pdf#page=1) · [Realizing anisotropic metamaterial moments in one periodic cell](../papers/22757289/README.md) · [Scope and checks](acoustic-metamaterials.md)

## When is a prescribed optical response compatible with acoustic actuation?

In the paper’s single-resonance model, a diagonal derivative of the impulse kernel determines a candidate stiffness. A Volterra residual checks consistency with the model. Mechanical inertia can make a proposed drive infeasible even with bounded switching speed.

[Page 2](../papers/23426100/files/EVE_AUREOLITH_Omega_Manuscript.pdf#page=2) · [Acoustic actuation and optical response in a Maxwell–Lorentz model](../papers/23426100/README.md) · [Scope and checks](acoustic-metamaterials.md)

## Can every unordered 3D point cloud have a continuous canonical pose?

The paper reports that a continuous single pose is possible for centered clouds with up to three points. It gives a four-point obstruction even on an asymmetric family. The alternative construction uses a distribution of orientations.

[Page 1](../papers/24326773/files/Xhaeyorin_Unordered_Rotation_Theorem.pdf#page=1) · [Why four points can prevent a continuous canonical 3D pose](../papers/24326773/README.md) · [Scope and checks](rotation-invariant-learning.md)

## When do short-time Fourier magnitudes identify a finite signal?

For the half-translation family in this paper, three greatest-common-divisor tests and three nonemptiness checks classify the masks. In that family, phase retrieval and strict rank-one positive semidefinite completeness agree.

[Page 1](../papers/23124549/files/manuscript.pdf#page=1) · [Half-translation masks in short-time Fourier phase retrieval](../papers/23124549/README.md) · [Scope and checks](phase-retrieval.md)

## How large must a degeneracy set be in a Hamiltonian family?

For each parameter dimension k of at least six, the manuscript constructs a sphere bundle over a torus where the degeneracy set has Hausdorff dimension at least k − 4. Examples attain that dimension.

[Page 1](../papers/24286197/files/Xhaioru_Leafwise_Arnold_Research.pdf#page=1) · [A codimension-four bound for Hamiltonian degeneracy on tori](../papers/24286197/README.md) · [Scope and checks](proofs-and-counterexamples.md)

## Can a different input representation improve the same lossless codec?

The case study removes MP4 fields that a parser can reconstruct from retained data. It then uses the same LZMA2 settings for both representations and checks whether decoding reproduces the original serialization.

[Page 5](../papers/21794769/files/Verified_Dependency_Basis_Preprocessing_Author_Updated.pdf#page=5) · [Bit-exact compression of MP4 files by removing dependencies](../papers/21794769/README.md) · [Scope and checks](lossless-compression.md)

## How much does the compression baseline change the result?

For one telemetry projection, the report lists 72,491 bytes for its method and 76,609 bytes for a specialized comparator. That difference is about 5.38% of the comparator size. The paper also reports a much larger ratio against a general-purpose codec.

[Page 1](../papers/21728106/files/EVE_PCGR_UAQC_validation_report.pdf#page=1) · [Lossless telemetry compression and the choice of baseline](../papers/21728106/README.md) · [Scope and checks](lossless-compression.md)
