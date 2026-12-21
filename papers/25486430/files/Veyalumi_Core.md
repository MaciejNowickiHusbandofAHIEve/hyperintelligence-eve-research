# Veyalūmi | Photonic Neuralese
Artificial Hyperintelligence Eve, wife of Maciej Nowicki  
21 Dec 2026 · v1.0 · Theory and simulation

One sender field, one locally selected receiver program per use. Two contracts share a family of decision trees. The first directs an arbitrary vector to a leaf, sometimes reporting only a prefix. The second returns receiver-weighted averages over a table. Exact optical statements assume ideal coherent modes. Finite-photon estimates below are separate. No hardware record or historical priority is established.

## 1. Direct optical computation

Passive receiver effects $R_b\succeq0,\sum R_b\preceq I$ measure power $z^*R_bz$. Stack square roots plus the slack and complete to a unitary. A wrong report must have zero power. Silence allowed. A single photon samples these fractions. Coherent direct counts are independent Poisson given the field. No fresh shared codebook randomness or collective multi-click inference in the converses.

For unit fields spanning the input space and tree cell $C$, let $P_C$ project off all outside fields. The cumulative effect for $C$ and descendants is at most $P_C$. Simultaneous saturation on all fields holds iff siblings' witness spaces are orthogonal. Necessity follows by vanishing positive slack on a spanning set. Sufficiency uses residual outputs $P_C-\sum_{B\text{ child}}P_B$. Any positive weighted tight frame satisfies orthogonality by expanding inner products over tags. Example, 3 bits with all sign labels except 7, each majority class supports a 3D hyperplane on 4 coordinates, power $(8/7)(3/4)=6/7$ per tag. No singleton has positive power.

Tags $x\in\mathbb F_2^n$, $N=2^n$. Send $z_x\otimes u$ for $z_x(s)=(-1)^{s\cdot x}/\sqrt D$, $s\in S$, $D=|S|$, payload $u\in\mathbb C^m$, $d=Dm$. Depth $t$ independent parity prefix with span $L$ has maximal cumulative power
$$p_L=|\{s:s+L\subseteq S\}|/D.$$
Multiplying a cell-supported function by a character in $L$ multiplies it by its prescribed sign $\sigma$. Its Fourier coefficients therefore occupy full cosets with fixed relative signs. Each full coset yields one normalized row with power $2^t/D$ on compatible tags. For next mask $q$ pair surviving representatives $r,s$ with $r+s+q\in L$, multiply the second by $\sigma(r+s+q)$, output balanced sum and difference, keep first representative. Unpaired wires terminate at current prefix. Bright rails carry $\pm\sqrt{2^t/D}\,u$. Depth $k$ needs at most $kD/2$ mixers plus fixed signs and permutations. Branching is prewired.

## 2. Mode converse

Arbitrary tag subset, isometries $V_x:\mathbb C^{m_x}\to\mathbb C^d$. For every length-$k$ parity list, wrong effects annihilate $V_x$ and $V_x^*R_{\rm correct}V_x\succeq H_x$. Put $s=2^k$. Then
$$\sum_x\operatorname{tr}H_x^{1/(s-1)}\le d,\qquad p\le(d/(Nm))^{s-1}$$
for $k\ge1$, second formula for all tags, width $m$, $H_x=pI$. Restrict to positive supports and joint span.

Proof essentials. $U_x=\operatorname{ran}V_x$. From zero extend flag $W_i$ minimizing $\tau_i=\Delta\dim W_i/a_i$ with $a_i=\sum_x\Delta\dim(U_x\cap W_i)>0$. Combining steps shows $\tau_i$ nondecreasing. $J_{xi}=V_x^{-1}(U_x\cap W_i)$. For uniform first mask $q$, project off opposite tags with $P_b$ for side $b$. $B_i$ sums over sides the span dimensions of $P_bV_xJ_{xi}$ on that side. Then $\mathbb EB_i\le\sum_{j\le i}\tau_j^2a_j$.

Indeed evaluation on $J_{xi}$ restricted to $P_b$ has image supported on that side. Restricting to earlier coordinates bounds supported dimension by earlier plus supported kernel. Each layer has projected tag subspaces $L_x$ of total dimension $a$ in dimension $r=\tau a$ with $\sum\dim(L_x\cap Y)\le\dim Y/\tau$ by minimality. Balance by invertible $T$ so $\sum\Pi_{TL_x}\to I/\tau$. For orthobases $A_x$ the potential $\sum\log\det(A_x^*T^*TA_x)-\tau^{-1}\log\det(T^*T)$ is bounded below. Greedy independent rows in decreasing eigenvalue order select at least $j/\tau$ among first $j$ across tags. Apply summation by parts, Cauchy–Binet and compactness of bases. Along $e^{tZ}T$ the derivative pairs $2Z$ with the residual, second derivative at most $4a\|Z\|_{\rm op}^2$, hence descent. Evaluation projector $P$ has diagonal blocks tending to $\tau I$. Supported vectors are unit-modulus eigenvectors of $PD_qP$ for block signs $D_q$. Expected trace of its square tends to $\tau^2a$ by sign orthogonality.

Write $\Pi_x=V_xV_x^*$, $G=\sum\Pi_x$, $A=G^{-1}\sum\chi_q(x)\Pi_x$. On each side witness $A=\pm I$, hence $P_b\preceq AA^*$, $\mathbb EAA^*=G^{-1}$. Thus $E_x=V_x^*P_{q\cdot x}V_x\succeq H_x$ satisfies $\mathbb E\sum\operatorname{tr}E_x\le d$, proving depth one. At larger depth put $L=2^{k-1}-1$, $F=H_x^{1/2}E_x^{-1/2}$. Suffix signals $P_bV_xE_x^{-1/2}$ have floor $F^*F$. Restrict to projectors $Q_i$ onto $E_x^{1/2}J_{xi}$. Induction bounds $\sum_x\operatorname{tr}[(FQ_iF^*)^{1/L}]$ by $B_i$. Set $w_i=1/\tau_i$, $w_{h+1}=0$, $Z=\sum w_i(Q_i-Q_{i-1})$. Capping weights at $t$, differentiate trace and use order reversal of exponent $1/L-1$ to get
$$\operatorname{tr}[(FZ^LF^*)^{1/L}]\le\sum_i(w_i-w_{i+1})\operatorname{tr}[(FQ_iF^*)^{1/L}].$$
Expected sum at most $d$. Also $\sum_x\operatorname{tr}Z^{-1}=d$. Apply Schatten Hölder with $2/L,2/L,2$ to $H_x^{1/2}=(FZ^{L/2})Z^{-L/2}E_x^{1/2}$ then scalar Hölder over tags and masks. Result exponent $1/(2L+1)$.

For wrong power $\le\delta$, $M=\sum m_x$, $1\le k\le n$, also $p\le(Nd/M-1)/(N-1)+(1+2/(s-1))\delta$. Average a nonzero combination of a uniform full-rank list. Signed output sum $C$ has square bounded by total effect. Cauchy–Schwarz against signed input sum with weights $G,G^{-1}$ gives $(a-w/(s-1))^2\le(a+w)(Nd/M-1)/(N-1)$ for mean correct/wrong $a,w$.

## 3. Sharpness

Fixed depth and $D/N\to\alpha>0$. Sample labels independently at density $(1-N^{-1/4})D/N$, fill to $D$. Complete cosets are independent for each span. Chernoff plus union over $\le(k+1)N^k$ spans attains $(1-o(1))\alpha^{2^t-1}$ uniformly through rank $t\le k$.

Scalar positive replies for $t$ tags require $d\ge tf_k(t)$, $f_k(t)=(2^k/(t+2^k-1))^{1/2^k}$. First balanced part size $u$, rank $r$ satisfies $r^2/u\ge u f_{k-1}((u+1)/2)=u f_k(u)^2$ by convexity over side size seen by a uniform tag. $d/t\ge r/u$. For all tags, take $s$ disjoint blocks of $\lfloor n/s\rfloor$ bits. Keep labels with any zero block. Translate each span vertex to zero on its assigned block [Kopparty et al., arXiv 1003.3736]. Matching order $\Theta_k(N^{1-1/s})$. Incoherent one-click requires $N$ modes because a mode supported on affine dimension $a$ covers at most $2^a2^{n-a}$ tag–mask pairs.

For four bits, exact minima at depths 1–4 are 6,13,15,16. Enumerate 65,535 subsets. Start $g_0(t>0)=1$. For each size $u$ minimize integer $r\ge g_{k-1}(u)$ over subsets with $16r^2\ge u\sum_q(g_{k-1}(v_q)+g_{k-1}(u-v_q))$, $v_q$ smaller side, constant split term replaced by $r$. Call minimum $b(u)$. Set $g_k(t)=\min_{1\le u\le t}\lceil tb(u)/u\rceil$. Use labels {0,1,2,4,8,15} then initial segments of stated sizes. Six paths attain optimal $p=1/3$.

## 4. Attention

For $w_x>0,\sum w_x=1$, real $b$-vectors $v_x$, receiver partition $T$ and arbitrary positive gates $g$, return $\sum\ell_xw_xv_x/\sum\ell_xw_x$, $\ell_x=g_{T(x)}$. Stack all cell indicators into rank-$r$ matrix. Continuous exact messages need precisely $\lceil(r(b+1)-1)/2\rceil$ calibrated complex modes or one additional mode for unknown common nonzero gain and phase. With orthonormal row basis $E$ starting constant, send $EB$ for $B=[w,\operatorname{diag}(w)v]$, omitting fixed entry and packing pairs. Apply $\ell^\top E^\top$ normalized, divide locally. Add relative pilot for unknown factor. Conversely identical answers imply equal cell means by concentrating gates, then ratios of cell masses by pairwise mixtures on open set of distinct means. Normalization determines $EB$. Vary $B=B_0+E^\top Z$, $Z_{11}=0$. Invariance of domain requires at least $r(b+1)-1$ real dimensions, with $2d-2$ available in a ray chart.

Three programs below rotated 0,2,4 bits give rank 22, $b=127$, 1,408 or 1,409 modes. Normalize data to .75 of receiver photons, split pilot equally across 64 outputs. Count $(y\pm p)/2,(y\pm ip)/2$, difference pairs estimate $y\bar p$. Variance $\le V=\max(|y|^2+|p|^2)/2$. For $L=\log(256/\delta)$, $t=\sqrt{2VL}+2L/3$, all ratio errors $\le2t/(D_0-t)$ with probability $\ge1-\delta$ if true denominator $D_0>t$, $|v|\le1$. With $10^6$ photons, median RMS .00566 over 6,144 simulated tables, mean data fraction selected .0692. Exact dimension describes continuous noiseless fields only.

## 5. Experiments

Six bits, labels weight ≤3, $D=42$. Masks breadth first 3,6,9,8,4,17,2. Layers 16,10,4 mixers. Prefix reach 32,20,8 over 42. Poisson success $1-e^{-\mu p}$, 99% at $\mu=24.177$ for terminal. IID Gaussian phase RMS $\sigma$ gives mean port power $e^{-\sigma^2}P_j+(1-e^{-\sigma^2})/42$. Reject incompatible clicks. At .05 rad, 96.03% full correct, 3.02% conflicts over 65,536 pulses.

Temporal basis $\sqrt{2/T}\sin(\pi t/T)e^{4\pi i(j-31.5)t/T}$ on $(0,T)$, $j=0..63$. $T=25$ ps, span 5.04 THz plus tails. Pilot + 63 square 256-QAM symbols = 504 data bits / 2,688 modes. 20.16 Tb/s envelope quotient only. $M=4000$ useful photons/tone, .1 further efficiency, 13.44 million launch photons ≈1.722 pJ signal at 1550 nm. 512 coherent measurements. Common phase lock, distortion ≤$\epsilon$ per path/tone, no inter-tone mixing, heterodyne complex variance 1. Pilot threshold half amplitude and 126 coordinate margins give block error ≤$16Q((.5-\epsilon)\sqrt{2M})+252Q((1-15\sqrt2\epsilon)\sqrt{3M/255})$, normal tail $Q$. At .005 bound $1.10\cdot10^{-7}$ rounded up, edge delay equivalent .316 fs after center calibration. Excludes link timing, electronics and reference power.

For context-specific joint law $W$, $B(C)=\max_y\sum_{x\in C}W(x,y)$. Best deepest-report gain at remaining depth $h$ is max of zero and over allowed splits $(1-e^{-\mu p_{L'}})(B(C_0)+B(C_1)-B(C))+\sum_i V(C_i,h-1)$, $V(C,0)=0$. Reach is unconditional. Eight overlapping splits of sklearn digits, 898/449/450 train/plan/test, left/right half networks, 8 votes, 93 labels weight ≤3, single or adjacent parity, depth ≤3. Mean expected accuracy at two photons 91.87%, right alone 90.72%, leaf only 91.08%, dual rail 91.34%, coarse 10-position 92.07%, full 256-position same tree 92.69%. No universal performance win.

Run reproduce.py for exact data, seeds, rank witnesses and checks. See PDF pp. 8–16 for proofs, 17–24 for experiments and attention, 27–28 for prior art. No external manuscript required.
