# Three-colour Ramsey multiplicity beyond the ordinary pivot recurrence

Thomas Shanahan  
[ORCID 0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603)  
28 December 2026

**Abstract.** How few monochromatic $t$-sets can a three-colouring of the edges of a large complete graph have? For the limiting minimum fraction $c_t^{(3)}$, we prove that $\limsup_{t\to\infty}(-\log c_t^{(3)})/t^2\le 2.11381$. In particular $c_t^{(3)}\ge 8.28^{-t^2}$ for all sufficiently large $t$. We first use ordinary pivots to identify the only possible expensive output colour. We then retain a second vertex set only if the local densities require it. The same walk supports several ways to count the final clique. For comparison we determine the exponential rate of Conlon’s multicolour recurrence for every fixed palette. Its three-colour base lies strictly between $8.321$ and $8.322$. Two exact rational computations check the finite inequalities.

## Part A. The theorem and the counting argument

### Statement

In an $r$-edge-colouring of $K_n$, write $D_i(k)$ for the number of ordered, distinct $k$-tuples forming a colour-$i$ clique, divided by $n^k$. We count the empty tuple once and a singleton in every colour. Let $c_t^{(r)}$ be the limit as $n\to\infty$ of the minimum fraction of monochromatic $t$-sets. It exists by averaging over induced subgraphs. For $t\ge2$ this fraction is at least each $D_i(t)$. Logs are natural.

**Theorem.** Put $G=211381/100000$. Then
$$
\limsup_{t\to\infty}\frac{-\log c_t^{(3)}}{t^2}\le G<\log(207/25).
$$
Consequently $c_t^{(3)}\ge (25/207)^{t^2}$ for all sufficiently large $t$. This uses no conjecture, Ramsey-number estimate or prior numerical certificate. We do not obtain a practical threshold for $t$.

The recursion analysis (Part E) proves that the ordinary Conlon recurrence, and even a game charging only the eventual output colour on all words, have exponential base strictly between 8.321 and 8.322. The new bound comes from taking the first $\lfloor t/2\rfloor$ steps to identify a possible costly output, retaining a second set only later and only for a colour that has already made substantial progress. The stopping condition uses several different estimates for the *other* colours. The charges used to count a clique may depend on its eventual colour even though the actual walk cannot. In particular the walk never needs an all-words two-column guarantee at the initial diagonal.

The remaining parts give the prefix inequalities (Part B), the later counting lemma (Part C), the score (Part D), and directed arithmetic (Part F). All terminating decimals in proof conditions are exact rationals.

### 1. A deterministic way to count choices

We use ordered cliques throughout. For each colour $i$ maintain the prefix $P_i$ of already chosen pivots of that colour. All remaining row candidates extend every prefix in its colour. In the *original graph of this walk* let $M_i$ be the number of ordered target tuples of colour $i$ beginning with $P_i$. If there are $W$ eligible pivots and no prefix is complete, one can pick a single pivot $v$ so that, for all three colours, the corresponding count after appending $v$ is at most $4M_i/W$. Indeed the counts summed over these $v$ are at most $M_i$ for each colour, and at most a quarter of the candidates can violate any one bound. Zero counts cause no problem. We may now use any permitted colour for this pivot, changing only its prefix and count.

Hence if the output is $i$, and at the end a set of size $n e^{-b}$ supplies normalized density at least $e^{-C}$ of completions of remaining order $r_i$, then
$$
-\log D_i(k_i)\le C+r_i b+\sum_{i\text{ pivots}}\log(4n/W).
\tag{1}
$$
For a completed prefix use $r_i=C=0$. The same formula holds when a separate subproof is used in that final set, since all its completions concatenate injectively with the fixed prefix. It suffices that the set extend **the output prefix**. This works when an extension set has retained no information about pivots of other colours, provided those other outputs are sought there at their original orders and their prefixes from this walk are discarded. In that case use no terms in the sum for such an output and use its full order in place of $r_i$.

We first fix the orders and take $n$ arbitrarily large. At fixed orders all rules below have positive constant lower bounds, depending on the orders, for the fractions of vertices available at each required choice. There are only finitely many steps. Thus all applications to residual sets are valid for sufficiently large $n$. We then let orders tend to infinity. In inequalities with costs divided by $t^2$, we suppress errors tending to zero in this order of limits.

### 2. Ordinary walks and comparison with several estimates

With $W$ current rows and positive probabilities $p_i$ summing to one, every pivot has at least $p_j(W-1)$ neighbours of some colour $j$. Choose the pivot as above, use such a colour and pass to its neighbours. Charge $-\log p_j$. Thus the log loss of row size is at most that charge plus $-\log(1-1/W)$. If the walk is interrupted, it can be completed inside the row set, retaining *all* prefixes. For any proposed output $i$, collecting terms of (1) shows that each charge in the interrupted part is paid exactly as many times as the number of $i$ vertices still needed **after** that step. This includes the vertices to be found later. The extra cost for factors of 4 is $O(t)$, and the terms from $W-1$ vanish for fixed orders as $n$ grows.

For finitely many predictions of the probabilities from the past, choose the mixture with initially equal weights and multiply each weight by its predicted probability of the observed letter before renormalizing. For any prefix the product of mixture probabilities equals the average of the corresponding products. Thus on that prefix the total charge is at most any predictor's charge plus the logarithm of the number of predictors. This argument works for history-dependent predictions and for words selected by the algorithm itself. The additional error after charging for remaining orders is $O(t\log N)$ with $N$ predictions. Indeed, for post-step orders $w_1\ge\cdots\ge w_m\ge0$ and cumulative charges $C_j$, the weighted bill is
$$
w_m C_m+\sum_{j<m}(w_j-w_{j+1})C_j .
\tag{2}
$$
The comparison prediction can even be different for each prefix in this expression.

Here is a useful ordinary completion rule. Normalize by a size parameter $k$ and let the target orders in units of $k$ for one possible output and its two opponents be $u,x,y$. Define
$$
L_{a,b}(w)=-w\log(1-e^{-a/w}-e^{-b/w}),\quad
I(a,b;u)=\int_0^u L_{a,b}(w)\,dw,\quad I(a,b)=I(a,b;1).
$$
Use $L(0)=0$. The rates are positive with positive log argument at the largest required $w$. At current residual output order $w k$ give the opponents probabilities $e^{-a/w},e^{-b/w}$, the balance to the output. Each opponent step costs $ka$ or $kb$ after weighting. The output steps cost at most the right Riemann sum for $I$ times $k^2$. Include one or more such predictors for **each** possible output. Continue until some target is reached, and use (2) for the actual output. This gives the disjunction of bounds with respective costs, in units of $k^2$,
$$
a x+b y+I(a,b;u)+o(1).
\tag{3}
$$
We can take the minimum over the included predictions for that output. At a partial stop the same calculation bounds the output bill so far using the numbers of opponents already chosen and integrating only over the traversed output interval. Since $L$ is continuous increasing, these Riemann errors are uniform for bounded orders with fixed admissible rates. The rate pair can also be scaled by the starting output order, yielding the bound $h u(x+y)+u^2 I(h,h)$ for common scaled rate $uh$. This last assertion follows by substituting $w=u v$. If the order is zero we already have a completion. Formula (3) does not demand a predetermined output.

### 3. The initial half of an order

Normalize by $t$ and take $\lfloor t/2\rfloor$ ordinary steps, with the mixture described below. Analyze each colour $i$ separately. If $v$ units of it were chosen, set
$$
U=1-v,\quad S=.75+v/2,\quad E=S/.856.
$$
The other two residual orders are $S+D,S-D$ up to rounding, with $|D|$ half their difference. Use the following condition on a colour:
$$
.02\le v\le .065,\qquad |D|\le .04E . \tag{4}
$$
At most one colour satisfies (4). Indeed both other pivot counts then exceed $.065$ in the limit.

For an output $i$ include all the common-rate predictors $h$ specified by the prefix certificate. Its bill so far, divided by $t^2$, is at most
$$
P_h(v)=h(.5-v)+I(h,h)-I(h,h;U)
$$
up to $o(1)$. In fact one can subtract $2U D^2/(.5-v)$, interpreted as zero for $v=.5$. To see this, include variants of each predictor which preserve the combined opponent probability but split it in a fixed ratio $z:1-z$. If the actual two counts are $l,m$, take the variant $z=(l+1)/(l+m+2)$. All these variants for possible counts give polynomially many predictions. Use this variant only in comparing the final prefix term $w_m C_m$ of (2), using the unmodified estimates for earlier terms. The improvement in total unweighted charge is at least
$$
(l+m)\big[z_0\log(2z_0)+(1-z_0)\log(2(1-z_0))\big]-2
$$
where $z_0=l/(l+m)$ when the sum is positive. This follows from $(l+m)\log(1+2/(l+m))\le2$, omitting zero-count terms. The bracket is at least $2(z_0-1/2)^2$ by its second derivative and continuity. This proves the saving including its weight $U$. No sign assumption on the individual log ratios is involved.

Also include the three constant predictors with probabilities $(.1,.45,.45)$ and its permutations. When (4) holds for $i$, either other output has prefix bill at most
$$
-v\log(.1)-(.5-v)\log(.45)+
\tfrac12\big((.5-v)/2-.04E\big)^2\log(.45)+o(1).
\tag{5}
$$
Indeed each such output has made at least $(.5-v)/2-.04E$ units of progress. Already just the reduction on its own steps, with charges $-\log(.45)$, saves the indicated triangular sum.

If no colour satisfies (4), use ordinary completion with the common scaled rate from the prefix certificate for each proposed output. The outside-window and imbalance tests in Part B bound the total by $G+o(1)$ for every output. Otherwise name the unique such colour green. Its bound before the next phase is $P_h(v)$ and the other bounds are (5). For this branch we can discard the imbalance saving.

### 4. Green steps or a counting argument with a second set

Keep the other two residual orders fixed. Let $w$ be the remaining green order in units of $t$, initially $U$. Until $w$ reaches $E$, set $s=S/w$. The prefix tests give $.77\le s\le .856$. For a non-green colour with residual order $w(s+d)$, test its ordinary edge density inside the current rows against
$$
p(d)=.45+.322d .
$$
The two values of $d$ are opposite and have absolute value at most $.04$. If either density reaches its threshold, name that colour red, the other blue. Apply the counting lemma (Part C) to the current set, using $k=wt$ as scale. The new contribution to (1), normalized by $t^2$, is at most
$$
w^2 g(S/w)+o(1),\qquad g(s)=.51815+1.60544s .
$$
The earlier prefixes are all retained through this application.

If neither reaches threshold, green density is above $.10$. For $\eta_t=1/t$, at least $\eta_t$ of the rows have green degree at least $(.10-\eta_t)(W-1)$ by averaging. Choose among them by Section 1, take a green step and repeat. The extra cost for the limited choice of pivot is $O(t\log t)$ overall. Each other order is at most $.896w$, so for **any** output, steps from $U$ down to $w$ charge at most
$$
-(U^2-w^2)\log(.1)/2+o(1)
$$
in normalized units, by summing the remaining green orders. At $E$ use ordinary completion with the common rates $E\kappa$ where $\kappa$ comes from the prefix certificate. For green this costs $E^2(2\kappa\cdot .856+I(\kappa,\kappa))$. For another output of order $E y$ it costs no more. Indeed $y\in[.73,1]$, and $\int_y^1 L_{\kappa,\kappa}\ge\kappa(1-y)$ by the certified endpoint comparison.

For either initial bill the prefix tests cover ordinary completion at $E$ and book completion at both endpoints $U,E$. Between them the sum of the green-step charge and the book bound is a quadratic in $w$ with quadratic coefficient $.51815+\log(.1)/2<0$. **An endpoint comparison alone for this concave function would not suffice.** Its derivative is
$$
w\big(2\cdot .51815+\log(.1)+1.60544 s\big).
$$
The forced interval check (Part B) controls the possible interior maximum by completing the square for $v<.035$ and using monotonicity for $v\ge .035$. This covers every possible entry time into the book, closing the estimate for every output.

### 5. Limits and rounding

All fixed thresholds and mesh points can be used with floors in the actual integer orders. Equivalently, take any sequence $t\to\infty$ and host orders sufficiently large for each $t$. At the initial cut use the actual green count divided by $t$, and the actual half-difference of the other counts in (4). Replacing the actual average by $S$ changes it by $O(1/t)$. Here is the exact stopping rule. With $D$ signed towards the first non-green colour, keep $S=S(v)$ and $E=S/.856$. For current green integer order $m$, test densities only while $m>Et$. Use $d=\max(-.04,\min(.04,D/(m/t)))$ for the first colour and $-d$ for the other. The thresholds sum to $.90$. Either qualifying colour may become red, with $d$ oriented accordingly. Use the true orders in all counts. At any book entry $.770\le S/(m/t)\le .856$. Projecting the perturbed average ratio to this interval and the half-difference ratio to $[-.04,.04]$ changes them by $O(1/t)$. On the all-green branch stop forcing at the first $m\le Et$. Then $Et-1<m\le Et$, and the ordinary completion rule is scaled by the actual $m$. Subsequences with a fixed branch and convergent normalized counts suffice by compactness. The inequalities for adjacent branches include equalities at their common boundaries. All book estimates are continuous on the closed ranges used and permit such perturbations. The imbalance term extends continuously to zero at $v=.5$ since $|D|\le(.5-v)/2$ in the limit. Thus no integrality convention affects the leading bound.

More explicitly one may choose for each $t$ a sufficiently large lower cutoff on $n$ so all required row counts exceed the score cutoff, neighbourhood rounding errors have total normalized cost at most $1/t$, and all residual walks have sufficient host size. This is possible since all ordinary predictions are strictly positive at fixed positive integer orders, only finitely many rate choices are used, each forced step retains a fixed positive fraction for large $t$, and the compact book family has uniform constants. For any sequence of hosts above those cutoffs the preceding subsequence argument gives limsup cost at most $G$. Taking the minimum over colourings and then passing to the increasing density limit proves the theorem. The strict base comparison is verified in both numerical routes.

More precisely, for every $\epsilon>0$ and all sufficiently large $t$, every colouring at every $n\ge N(t,\epsilon)$ has monochromatic fraction at least $\exp(-(G+\epsilon)t^2)$. Otherwise one could choose a violating sequence above the cutoffs and pass to the subsequence just described, contradicting the cost bound. Taking $0<\epsilon<\log(207/25)-G$ yields the finite statement
$$
25^{t^2}\binom nt \le 207^{t^2}\cdot\#\{\text{monochromatic }t\text{-sets}\}
$$
with the same order of quantifiers.

## Part B. Prefix costs and the interval of forced moves

All decimals here are exact rationals. Put
$$
G=2.11381,\quad L=1/2,\quad f=0.856,\quad
g(s)=0.51815+1.60544s,\quad Q=\log 10.
$$
We divide all orders and step counts by the initial order $t$ and all total counting costs by $t^2$. We work in the limiting continuous variables. The conclusions have strict margins on a finite cover. A displacement of $O(1/t)$ from rounding the lengths therefore costs $o(1)$ in these units.

After an ordinary prefix of length $L$, consider a prospective output colour $i$. Let $v$ be its number of steps, in the normalized units. Denote the residual order of $i$ by $U$ and the other residuals by $S+D,S-D$. Thus
$$
0\le v\le L,\qquad U=1-v,\quad S=3/4+v/2,\quad |D|\le (L-v)/2,\quad E=S/f .
$$
The window for $i$ is
$$
0.02\le v\le 0.065,\qquad |D|\le 0.04E. \tag{1}
$$
Within (1) the other two step counts are each at least $(L-v)/2-0.04E>0.065$, since $E\le U\le1$ and $L-v\ge0.435$. Hence at most one colour qualifies.

### Prices and the imbalance term

For $h>\log 2$ write
$$
\ell_h(u)=-u\log(1-2e^{-h/u}),\quad \ell_h(0)=0,\qquad
I(h,h)=\int_0^1\ell_h(u)\,du .
$$
The following estimates use the ordinary simultaneous prefix comparison from the counting proof. At residual order $u$ of $i$, compare against probabilities $1-2e^{-h/u}$ for $i$ and $e^{-h/u}$ each for the others. The cost is the negative log probability multiplied by the still-needed order of the output colour. Replacing that order after a step by the order before the step changes the leading estimate by zero, since the prices in this prefix are bounded. In the comparison, each other colour costs $h$ per unit of steps, and the steps of $i$ integrate $\ell_h$ from $U$ to 1. This gives
$$
P_h(v)=h(L-v)+\int_U^1\ell_h(u)\,du .
$$

There is an additional saving
$$
\frac{2UD^2}{L-v} \qquad(v<L). \tag{2}
$$
In detail, if $C_j$ is the cumulative unweighted log charge through step $j$ and $w_j$ the nonincreasing remaining output fraction after that step, summation by parts writes the weighted sum through step $N$ as
$$
w_N C_N+\sum_{j=1}^{N-1}(w_j-w_{j+1})C_j.
$$
Use the symmetric comparison above in the sum. Only in the term $w_N C_N$, with $w_N=U$ up to rounding, split the total probability $2e^{-h/u}$ between the two other colours in their observed relative frequencies $r,1-r$ in the prefix. This estimate is retrospective, as permitted by the simultaneous unweighted comparison. Relative to the symmetric split, the **aggregate** unweighted cost drops, after division by $t$, by
$$
(L-v)\big[r\log(2r)+(1-r)\log(2(1-r))\big]\ge 2D^2/(L-v).
$$
Indeed $|r-1/2|=|D|/(L-v)$ and the bracket has minimum zero at $1/2$ and second derivative $1/(r(1-r))\ge4$. Use continuous limits at zero and one. To use only finitely many positive comparator probabilities, any prescribed tolerance is enough. For each $r\in[0,1]$ some split strictly inside $(0,1)$ achieves loss within that tolerance of the empirical optimum, including the endpoints by limits. Continuity in $r$ and compactness give a finite list. If $v=L$ there is no saving to claim. The argument does not assign the common factor $U$ to individual signed changes of log costs.

For either other output in (1) a useful separate prefix cost is
$$
P_{\mathrm{other}}(v)=vQ-(L-v)\log(0.45)
 +\frac12\left((L-v)/2-0.04E\right)^2\log(0.45). \tag{3}
$$
Use the constant comparison probabilities $0.10,0.45,0.45$ with the first on $i$. The unweighted cost bounds the weighted one. At the other output's own steps the previous steps in its colour already discount the cost. For $j$ such steps these discounts total at least $\binom j2(-\log(0.45))$ before normalization. Using $j/t\ge(L-v)/2-0.04E+o(1)$ proves (3).

### Certified inequalities

The fixed parameters are $k=0.79350$, $\kappa=0.78318$. For each $v$ there is a choice of $h$ from the rows of `prefix.json`, described below. At shared boundaries use the adjacent row appropriate for the case at hand.

**Outside (1)**, the prospective output $i$ satisfies
$$
P_h(v)-\mathrm{saving}+2kSU+U^2I(k,k)<G. \tag{4}
$$
For $v\notin[0.02,0.065]$ the saving is zero. For $v$ in that interval and $|D|>0.04E$ one may use $2U(0.04E)^2/(L-v)$ by (2). The last two terms of (4) are the ordinary continuation for output $i$ with each alternative assigned price parameter $kU$ in the original units.

**Inside (1)**, $0.770\le S/U\le f$, and each of the following holds for **both** $P=P_h(v)$ and $P=P_{\mathrm{other}}(v)$.
$$
\begin{aligned}
P+U^2g(S/U)&<G,\\
P+Q(U^2-E^2)/2+E^2g(f)&<G,\\
P+Q(U^2-E^2)/2+E^2\big[2\kappa f+I(\kappa,\kappa)\big]&<G.
\end{aligned} \tag{5}
$$

Here is the continuum argument for the interval of forced moves. Only the order of $i$ decreases, from $U$ to some $x\in[E,U]$. Each step of price at most $Q$ costs at most its current order in colour $i$ times $Q$ for any output, since both other orders are at most $S+0.04E\le0.896E$. The leading cost is at most $Q(U^2-x^2)/2$. One has $S/x\in[0.770,f]$ and $|D|/x\le0.04$. The total if the book bound applies is at most
$$
P+Q(U^2-x^2)/2+x^2g(S/x).
$$
Its derivative in $x$ equals $x(2\cdot0.51815-Q+1.60544 S/x)$. The factor in parentheses decreases with $x$, so endpoint tests **alone** would not exclude an interior maximum. The following extra checks cover that possibility. Write $A=0.51815$, $B=1.60544$, and let $Q^+$ denote the upper bound on $Q$ used in the respective verifier. Substituting $Q^+$ is safe on $[E,U]$. Put $R=Q^+-2A$. Both computations establish $0<R<B\, S(0.035)/U(0.035)$, where $S(v),U(v)$ denote the affine functions above. The primary check even uses the smaller ratio $0.79$. Hence when $v\ge0.035$ the upper polynomial is increasing in $x$ and the first line of (5) suffices. For each cell starting below $0.035$ in the window, both programs bound a possible interior maximum for each prefix cost $P$.

The primary check completes the square and verifies
$$
P+Q^+U^2/2+(BS)^2/(2R)<G.
$$

The recount writes $x=U-z$ with $z\ge0$. The increase from the initial value is $(RU-BS)z-Rz^2/2$, at most $(R-0.770B)_+^2/(2R)$ since $U\le1$. It checks the first line of (5) with this extra term added.

Consequently the bound $G$ holds strictly throughout the forced interval for both prefix costs, including an interruption immediately at entry or on the final step.

For an ordinary continuation at $E$, the support parameter is $\kappa E$. The third line of (5) handles output $i$. To see that it also covers an output with remaining order $wE$ for $w\in[f-0.04,f+0.04]$, divide by $E^2$ and compare its ordinary continuation
$$
\kappa(1+2f-w)+\int_0^w\ell_\kappa(u)\,du
$$
with $2\kappa f+I(\kappa,\kappa)$. Both verifiers establish $\ell_\kappa(0.73)>\kappa$. The recount uses the equivalent condition $3e^{-\kappa/0.73}>1$. Since $w\ge0.73$ and $\ell_\kappa$ increases, the integral from $w$ to 1 pays for $\kappa(1-w)$.

### How the continuum checks work

The file `prefix.json` gives $k$ and $\kappa$ in units of $10^{-5}$ and rows $[i,j,H]$ for $a=i/1000$, $b=j/1000$, $h=H/10^5$. All prices must be greater than $\log 2$. The partition covers $[0,1/2]$ exactly and has cuts at $0.02,0.065$. Inside the window the interval tests for $S/U$ and the positivity of $(L-v)/2-0.04E$ reduce to affine endpoint inequalities after multiplication by positive denominators. In the imbalance case the lower bound used for (2) on a cell $[a,b]$ is $2(1-b)(0.04E(a))^2/(L-a)$, by monotonicity of the three factors. The outer cells use no imbalance correction.

All logarithms, exponentials and integrals are enclosed in the outward direction described in Part F. The required integrands $\ell_h$ increase and are convex, since the series
$$
\ell_h(u)=\sum_{j\ge1}\frac{2^j}j u e^{-jh/u}
$$
has increasing convex terms with zero limit at zero. In fact the second derivative of $u e^{-c/u}$ equals $c^2 e^{-c/u}/u^3$ for $c>0$. The integral enclosures used for $I$ are upper bounds.

The two checks use different majorants on each cell.

1. In `verify_prefix.py`, $P_h$ is concave since $P'_h(v)=\ell_h(1-v)-h$ decreases. Use its tangent at the midpoint clipped into $[0.02,0.065]$. A composite trapezoidal sum with 64 equal panels bounds the short integral there from above. For the slope use its upper enclosure and add the full slope enclosure width to the intercept, valid since the tangent point is within one unit of every $v$ under test. Each resulting upper polynomial $F$ has degree at most two. If $x,y,z$ are its values at the left endpoint, midpoint and right endpoint, its Bernstein coefficients on that interval are $x,2y-(x+z)/2,z$. Their maximum bounds $F$ because the basis functions $(1-\lambda)^2,2\lambda(1-\lambda),\lambda^2$ are nonnegative and sum to one on the normalized cell.
2. In `prefix_recount.py`, first bound $\int_{1-a}^1\ell_h$ by subtracting a lower integral bound from an upper one. On $[a,b]$ replace $\ell_h(1-v)$ by the chord through **upper** endpoint values $y,z$. Integrating that chord up to $v=a+\lambda(b-a)$ gives the extra upper term $(b-a)\lambda(y+(z-y)\lambda/2)$. The recount reconstructs the quadratic polynomials on $[0,1]$ and checks the larger endpoint and any interior maximum by the exact vertex formula.

Each implementation reports 74 comparisons. These consist of 11 ordinary bounds, six bounds on each of nine window cells, two possible interior-maximum bounds on each of three early window cells, and three scalar comparisons for the endpoint slope and forced quadratic. The tally excludes domain, coverage and auxiliary sign tests.

## Part C. Counting with a late common neighbourhood

### 1. The local result

Use the conventions of Part A. Work on $n$ vertices in green, red and blue. For orders $k,xk,yk$, respectively, take $k\to\infty$ with
$$
x=s+d,\quad y=s-d,\quad .77\le s\le .856,\quad |d|\le .04.
$$
In particular $.73\le x,y\le .896$. Assume the red edge density is at least $p=.45+.322d$. Then some colour hits its specified target with ordered normalized count at least
$$
\exp\{-(g+o(1))k^2\},\qquad g=g(s)=.51815+1.60544s .
\tag{B}
$$
As usual, $n$ is sufficiently large after fixing orders. The conclusion holds along sequences converging to the indicated state, including $o(1)$ perturbations in the density and normalized orders. The proof gives uniform errors on the closed parameter rectangle. All the inequalities checked below use the local normalization $k$, including when this lemma is entered during a longer walk.

Only the red pivots have a separate extension set. The price of a red move for the purpose of counting **green** depends on how many green vertices are still needed. This dependence comes from averaging several different bounds for the colour orders in the extension set. The same walk counts blue using a rescaled clock, and red using a third schedule indexed by its actual stopping time.

### 2. The boundary in the extension set

Let $(A_i,B_i,I_i)$ for $1\le i\le9$ be the rates and ceilings in the witness file `book.json` described in Section 6 below. Use $L,I$ from Section 2 of Part A. We require
$$
A_i,B_i>0,\quad e^{-A_i}+e^{-B_i}<1,\quad I_i\ge I(A_i,B_i),
\quad L_{A_i,B_i}(.73)>B_i.
$$
Set
$$
b_i=A_i x+B_i y+I_i-g>0,\qquad
\Delta(t)=\max_{0\le i\le9}(A_i t-b_i),\qquad A_0=b_0=0 .
$$
This is a nonnegative continuous nondecreasing function with $\Delta(0)=0$. Let $h=.707$ and let $I_*\ge I(h,h)$, with $2e^{-h}<1$.

Start with $X=Y=V$. Red moves take red neighbours in both sets. Green and blue moves restrict only $X$ in their respective colours. The rows $X$ remain a subset of $Y$ and extend all three prefixes. The set $Y$ extends every red pivot in red and excludes these pivots. Test for a completed prefix first. Otherwise, after $tk$ red steps, stop for extension if
$$
\Delta(t)>0,\qquad |Y|\ge n e^{-k\Delta(t)} .
\tag{S}
$$
Before a pivot we therefore have $\log(n/|Y|)\ge k\Delta(t)$, including the case of zero boundary.

At (S) select a maximizing positive-index plane $i$. Inside $Y$ run the ordinary completion rule from Part A for orders $1,x-t,y$ in local units. For green pay
$$
\Delta(t)+A_i(x-t)+B_i y+I_i=g
$$
or less, including the cost of rescaling $Y$. For blue use the same rates with red and green as opponents. The cost is at most
$$
y\Delta(t)+A_i(x-t)+B_i+I(A_i,B_i;y)\le g
$$
because the missing integral from $y$ to 1 is at least $(1-y)B_i$. For either output the earlier pivots in this local walk are discarded. No adjacency to them is needed. For red the cost **in addition to the red spine** is at most
$$
(x-t)\Delta(t)+h(x-t)(1+y)+I_*(x-t)^2 .
\tag{R}
$$
This is the common scaled-rate estimate with opponents green and blue. It also gives zero if all red vertices have already been chosen.

### 3. One walk supporting multiple schedules

Use the score lemma (Part D) with $J=8$. The finite menu and its admissibility are given in Sections 4–6. It is fixed by the starting $d$. At any stage choose the price by the rule below, choose a retained pivot by the deterministic counting argument of Part A Section 1, and take any permitted colour. Let $C$ be the cumulative sum of charges up to a prefix. From initialization, score retention and the number of retained rows, the logarithmic loss at the next pivot obeys
$$
\log(4n/W)\le C-8 k\Delta(t)+O(1).
\tag{L}
$$
Indeed $W\ge\Psi/|Y|^8$ and $\Psi\ge c_0 n^9 e^{-C}$ for a uniform $c_0>0$. The sign in (L) comes from the upper bound on $|Y|$. Even ignoring this credit, $W$ and $\Psi/|Y|^8$ grow at least linearly in $n$ for fixed orders. Also $|Y|$ grows at least linearly, since $\Psi\le n|Y|^8$ and $C=O(k)$. Thus the score cutoff and any completion in $Y$ are justified. At most $k(1+x+y)+O(1)$ steps are needed.

Here is a direct simultaneous price rule. Let $M$ bound all charges in the finite menu uniformly in $d$, and $N$ be the menu length. Split steps into blocks of $b=\lceil\sqrt k\rceil$. Reset uniform weights at the start of each block. Play the weighted average of the price triples, then multiply each weight by $\exp(-\eta q)$ where $q$ is the price of the observed colour at that menu entry and $\eta=b^{-1/2}$. Renormalize. Convexity in Part D permits every played triple. For every full or partial block the charge is at most that of any fixed entry plus
$$
(\log N)/\eta+b\eta M^2/2.
$$
Indeed use $e^{-z}\le1-z+z^2/2$ for $z\ge0$ and $\log(1+z)\le z$ in the log of the total unnormalized weight, and bound below by the contribution of one entry. Consequently on every prefix the charge exceeds that of a schedule changing entries at most $D$ times by at most $O(k^{3/4})+DMb$, by paying the full cost on blocks containing a switch. All schedules below have uniformly bounded $D$, even after the terminal time has been observed. The conclusion is pointwise on the realized colour word. The error summed over the output positions is $o(k^2)$.

Apply (L) at the pivots of the actual output colour. A scheduled move price contributes once for each **later** pivot of this output, by summing cumulative charges. The credit in (L) is evaluated at the actual number of prior red pivots at each output position. The counting lemma does not charge a completed green or blue prefix for a hypothetical continuation. At a red extension it charges the earlier move prices only for red spine vertices, with (R) paying separately for the rest.

### 4. The two outputs without a separate extension set

The witness has $n_W=192$ bins on $(0,1]$, right-closed, of equal length. Let $A(v),b(v)$ take values $A_i,b_i$ on quarter $i$, $1\le i\le4$, ordered from low to high $v$. The four $A_i$ are nonincreasing. Put
$$
\bar A(v)=v^{-1}\int_0^v A(r)\,dr.
$$
This is nonincreasing. The menu for bin $j$ ending at $v_j=j/n_W$ assigns prices in the order red, green, blue
$$
(8\bar A(v_j),\ W_j(d),\ c/v_j).
$$
Include the swap of green and blue, valid by symmetry of the price test. Write
$$
M_W=\sum_j\frac{2j-1}{2 n_W^2} W_j(d),\qquad
c y+M_W+8\int_0^1 b(v)\,dv < g .
\tag{W}
$$

Suppose green completes. At every step use as comparison bin the one containing its current fraction $v$ still needed. The sum of the contributions of green moves to the normalized bill is at most $M_W+o(1)$ by summing $v W_j$ on the uniform grid. Each blue move contributes at most $c/k$ since $v\le v_j$, hence all blue moves cost at most $c y$. A red move at $v$ costs at most $(8/k)\int_0^v A$ since $v\bar A(v_j)\le v\bar A(v)$. Write $t(r)$ for the number of red moves already made, divided by $k$, as the green fraction passes $r$ from above. More precisely, on each interval $((l-1)/k,l/k]$ use the count just before the green move with $l$ still needed. Each red move at $v$ is included on exactly $(0,v]$. After summing, and incorporating the credit in (L), the net red terms are at most
$$
8\int_0^1\big(A(r)t(r)-\Delta(t(r))\big)\,dr
\le 8\int_0^1 b(r)\,dr .
$$
This proves the required cost by (W).

If blue completes use the swapped menu, indexing by the fraction of **its own actual** order remaining. The green contribution is at most $cy$, the blue contribution is $y^2 M_W+o(1)$, and the last display has the common factor $y$. Since $y\le1$ and the offsets and prices are positive, (W) applies again. This rescaling does not require $X$ to extend a blue prefix after a stop in $Y$.

### 5. Red completion or an extension in red

Let $Tk$ be the final number of red spine pivots. For $T>0$ use the remaining fraction of these pivots as the clock. For $n_R=224$ bins and $v_j=j/n_R$, the second menu in order red, green, blue is
$$
(R_j(d),\ c_g/v_j,\ c_q/v_j),\qquad
\sum_j \frac{2j-1}{2 n_R^2}R_j(d)\le K(d).
$$
Use any fixed entry after the last spine pivot. Green and blue contribute at most $T(c_g+y c_q)$ jointly. Red contributes at most $K(d)T^2+o(1)$, by summing the corresponding fraction-weighted prices, and the credit is $8\int_0^T\Delta(t)\,dt+o(1)$. Riemann errors remain uniform as $T$ shrinks. For $m=Tk\ge1$ the price quadrature error is bounded by a constant times $T^2/m$, since the step function times the clock has bounded variation. For the credit use the uniform Lipschitz bound for $\Delta$. A zero-red extension is excluded by (S), and the estimates also hold by continuity for vanishing red fraction.

Adding (R), it remains to check for $0\le T\le x$ that
$$
(c_g+y c_q)T+K(d)T^2-8\int_0^T\Delta(t)\,dt+
(x-T)\big[\Delta(T)+h(1+y)\big]+I_*(x-T)^2 < g .
\tag{C}
$$
The certificate below verifies this entire continuum. This completes the proof of (B). For input ratios within $o(1)$ of the rectangle, choose projected $(s,d)$ once at entry. Hold the menu, offsets and boundary fixed at these parameters. Use the true integer orders throughout the stopping tests and suffix counts. After $m$ red pivots let $T=m/k$. The true residual red order is nonnegative even when $x-T$ for the projected parameters is negative. Apply the ordinary rule at the true residual order first, using its actual scaled rate, or count an empty suffix directly. Only in the resulting polynomial replace the normalized residual by $x-T$, at additive cost $o(1)$ because its coefficients are bounded. For $T>x$ compare the polynomial at $T$ and $x$ by uniform continuity. Thus no rate is evaluated at a negative order and no price test is used outside the rectangle. The blue clock also uses the true order, whose ratio to $k$ is eventually at most one. Strict price and integral domain margins absorb the perturbations. All charges are uniformly bounded, so changing $o(k)$ steps or opponents costs $o(k^2)$.

### 6. Finite certificate and both checks

In `book.json` divide every integer by $10^{10}$ except the indices in `cuts`. The arrays `heat` and `area` contain the nine pairs and their ceilings. The value `residue` is $I_*$. The fields `c,cg,cq` are $c,c_g,c_q$. The two values in `cap` specify $K(d)$ by affine interpolation at $d=\pm.04$. Rows of `winner` and `red` have fields $[z,Y_-,Y_+,P_-,P_+]$. Use the indicated $z$ throughout, and interpolate the witness $Y$ and price $P$ at the two endpoints of $d$. Here $Y$ plays the role of the variable $y$ in Part D (1), independent of the blue order. The price $P$ is $W_j$ or $R_j$ respectively. All other prices follow from the formulas above. Strict endpoint tests suffice by the last paragraph of Part D. All offsets, (W) and the cap inequalities are affine in the parameters, so testing corners suffices. The swap uses the same fee.

For (C), split $[0,.896]$ into 20 equal closed panels, using the corresponding row of `cuts`. On each panel, for each $T$, divide $[0,T]$ into 100 equal intervals. On piece $j$ integrate just the indicated affine lower support of $\Delta$ to obtain in total
$$
H=\frac{T}{100}\sum_{j=1}^{100}
\left[A_{i_j}T\frac{2j-1}{200}-b_{i_j}\right]\le\int_0^T\Delta .
$$
Use $H$ for the integral. Use each of the ten affine possibilities for $\Delta(T)$ in succession, testing that the left side minus $g$ is negative. This suffices on $T\le x$ since one possibility is the true value. All tests are imposed on the whole rectangular prism, including any extra portion $T>x$.

Each polynomial has degree at most two separately in $s,d,T$. Its tensor Bernstein coefficients on the prism are strictly negative. To see sufficiency, on coordinates normalized to $[0,1]$ the three degree-two basis functions $(1-z)^2,2z(1-z),z^2$ are nonnegative and sum to one. The primary verifier converts endpoint and midpoint values $l,m,r$ to coefficients $l,2m-(l+r)/2,r$ along each axis. The recount polarizes the products directly. For a coordinate interval $[a,b]$ use the pairs $(a,a),(a,b),(b,b)$. Replace a linear coordinate by the pair mean and its square by the pair product, independently per axis. These are exactly the Bernstein coefficients of the monomials $z,z^2$ after the affine change of variable. Thus a product of affine factors has its product-of-means value plus each same-coordinate slope product times the pair product minus the squared mean for that coordinate. $K(d)T^2$ separates. This gives $20\cdot10\cdot27=5400$ coefficients in each implementation.

## Part D. A common score for three pivot colours

This is the one-column input to the counting argument. It combines the single-column moment method and the support-penalty form of the every-row argument of Thomas Shanahan, *Multicolor Ramsey Bounds by Simultaneous Common Neighborhoods*, with the convex price method of his *Lower bounds for the Ramsey multiplicity of complete graphs*, Sections 3–4. The underlying score starts from Guantao Chen, Qiong Fan and Chunxiang Wang, [*A new upper bound for diagonal Ramsey numbers $R(n,n)$*](https://arxiv.org/abs/2612.04894v1), arXiv:2612.04894v1, Section 2. For two colours and a pair $(X,Y)$, they choose row and column weights to maximize a weighted sum of red-edge indicators, each minus a constant. Their red move restricts both sets, their blue move restricts only $X$, and under their conditions one of the two keeps a fixed fraction of the score. Their proof already treats every row of positive weight. The version here has three colours, a support penalty and a convex set of prices for one score. The proof below is self-contained. We minimize the alternative price at fixed active price, which also gives a short proof of convexity.

### Statement

In a three-edge-colouring of a finite complete graph write $N_i(v)$ for the open colour-$i$ neighbourhood. Sets $X,Y$ may overlap. Write $d(X,Y)$ for the number of ordered pairs of colour 1 in $X\times Y$ divided by $|X||Y|$, counting a diagonal pair as absent. Let $J>0$ and $0<p<1$. A finite nonempty menu consists of triples $(a,b,c)$ with witnesses $y,z\in(0,1)$ satisfying

$$
\begin{aligned}
a&>-J\log p+L(y,z), &
 L(y,z)&=-\log(1-y)+y(1-z)/z,\\
e^{-b}+e^{-c}&<e^{-B(p,J,y,z)}, &
 B(p,J,y,z)&=-\log y-(1-z)(1-y)+J D(p,z),\\
D(p,z)&=q_*\log(q_*/p)+(1-q_*)\log(1-z),&
q_*&=p+(1-p)z.
\end{aligned} \tag{1}
$$

There are constants $0<P<p$, $\tau>1$, an integer $m\ge2$ and one score $\Psi$ for **all** triples in the convex hull of the menu. An empty set in either slot gives zero. For nonempty sets,

$$
(d(X,Y)-P)_+^\tau |X||Y|^J \le \Psi(X,Y)\le |X||Y|^J. \tag{2}
$$

At a positive score there is a set of at least $\Psi(X,Y)/|Y|^J$ retained rows in $X$, selected independently of the price. Whenever $\Psi(X,Y)\ge m^2|Y|^J$ and $X,Y$ are nonempty, **every** retained row $v$ and **every** price in that hull admit at least one of the following moves.

| Colour | New pair | Lower bound on new score |
|---|---|---|
| 1 | $(X\cap N_1(v),Y\cap N_1(v))$ | $e^{-a}\Psi(X,Y)$ |
| 2 | $(X\cap N_2(v),Y)$ | $e^{-b}\Psi(X,Y)$ |
| 3 | $(X\cap N_3(v),Y)$ | $e^{-c}\Psi(X,Y)$ |

Thus the price may change at each step without changing the score. This conclusion does not authorize changing $p$ or $J$ mid-walk. If $d(X,Y)\ge p$, the initial constant in (2) can be taken as $(p-P)^\tau$. If $X=Y$ has $n$ vertices and the usual unordered density is at least $p$, then $d(X,Y)\ge(1-1/n)p$, so $((p-P)/2)^\tau$ suffices for large $n$. More generally a density $p-o(1)$ suffices with the same smaller constant.

### Convexity and a scalar inequality

By continuity in (1) and finiteness, choose $P<p$ positive and $K=J+\eta$ with $\eta>0$ so that (1) still holds on the given menu with $P,K$ replacing $p,J$. In this section set

$$
l=a+K\log P,\qquad \mu=e^{-b}+e^{-c},\qquad D(z)=D(P,z).
$$

For $l>0$ and each $z\in(0,1)$ there is a unique $y=y(l,z)\in(0,1)$ with $L(y,z)=l$, since $L$ increases strictly from zero to infinity in $y$. Define
$$
B_*(l)=\min_{0<z<1} B(P,K,y(l,z),z).
$$
We justify the minimum and its convexity. We have $D'(z)=(1-P)\log(1+z/(P(1-z)))$, strictly increasing from zero to infinity, and $D(0)=0$. The defining equation for $y$ gives
$$
L_y=1/(1-y)+(1-z)/z,\qquad y_z=y/(z^2 L_y)>0,\qquad
B_y=-1/y+(1-z).
$$
At fixed $l$ the total $z$ derivative of the expression being minimized is
$$
1-y+KD'(z)+B_y y_z=KD'(z)-(1-z)(1-y)/z. \tag{3}
$$
It is strictly increasing with strictly positive derivative. Its limits have opposite signs since $y\le lz/(1-z)$ near zero and $D'(z)$ diverges at one. The unique minimizer $z(l)$ is smooth by implicit differentiation. For fixed $z$ expression (3) increases strictly with $l$, so $z(l)$ decreases. At the minimum,
$$
1-y(l,z(l))=K z(l)D'(z(l))/(1-z(l)).
$$
Thus $y(l,z(l))$ increases with $l$. Differentiating the minimum gives $B_*'(l)=B_y/L_y=-z(l)(1-y)/y$, an increasing function. In particular $B_*$ is convex. It is positive because $-\log y>1-y$ and $D(z)\ge0$.

By (1) at $P,K$, every menu entry has $l>0$ and $-\log\mu>B_*(l)$. Indeed raising its witness $y$ to solve $L=l$ decreases $B$. These strict conditions persist on the whole hull since $-\log(e^{-b}+e^{-c})$ is concave by Hölder's inequality. In particular $\mu<1$.

For every triple in the hull and $0<u\le\mu$, define
$$
A_P(u)=\frac{1-u}{Ku}\big(l+\log(1-u)\big).
$$
Then
$$
l+\log(1-\mu)>0,\qquad
P e^{A_P(u)}+(1-P)e^{-P A_P(u)/(1-P)}>(\mu/u)^{1/K}. \tag{4}
$$
To prove this, take the minimizing $z,y$ above. For every real $A$, concavity of $\log$ with weights $P+(1-P)z$ and $(1-P)(1-z)$ gives
$$
\log(Pe^A+(1-P)e^{-PA/(1-P)})\ge zA-D(z).
$$
The function $g(u)=\log u+Kz A_P(u)$ has derivative
$$
g'(u)=\frac{(1-z)u-z(l+\log(1-u))}{u^2}.
$$
Its numerator is strictly increasing and vanishes at $y$. Hence $g(u)-KD(z)\ge g(y)-KD(z)=-B_*(l)>\log\mu$. This proves the exponential comparison. Setting $u=\mu$ in the bound for $g$ gives $Kz A_P(\mu)>KD(z)\ge0$, as required. The first margin in (4) is uniformly positive by compactness of the hull.

### Defining and restricting the score

For an integer $m$ large enough let $\tau=mK>1$, $q=m/(m-1)$, $A_{ij}=\mathbf 1_{j\in N_1(i)}$. For a probability vector $\nu$ on $Y$, set
$$
x_i=\sum_{j\in Y}\nu_j(A_{ij}-P),\quad
T=\sum_{i\in X}(x_i)_+^\tau,\quad
s=|\operatorname{supp}\nu|,\quad
\Psi(X,Y)=\max_{\nu} T\,\|\nu\|_q^{-\tau}s^{-\eta}.
$$
The norm uses counting measure. The support penalty is upper semicontinuous, so compactness gives a maximizer. The displayed objective also works for any nonzero nonnegative vector since it is homogeneous of degree zero. For uniform weights Jensen's inequality gives the lower bound in (2). For arbitrary probability weights Hölder gives $\|\nu\|_q^{-\tau}\le s^K$. At a positive maximum retain the rows with $x_i>0$. Since $T$ is at most their number, $\Psi\le T|Y|^J$ proves both the row count and the upper bound. For disjoint row sets the score on their union is at most the sum of their scores by using the same maximizer on both.

At a positive maximum put
$$
\alpha_i=(x_i)_+^\tau/T,\qquad r_j=\nu_j^{q-1}/\sum_k\nu_k^q,\qquad \rho_j=\nu_j r_j.
$$
Both $\alpha$ and $\rho$ are probability distributions. All formulas involving reciprocals are on their respective supports. Varying one positive coordinate of the homogeneous objective in both directions leaves the support size unchanged. Differentiation of its logarithm yields
$$
r_j=\sum_{i:x_i>0}\alpha_i (A_{ij}-P)/x_i. \tag{5}
$$
Rows at zero excess have zero derivative because $\tau>1$. For $C\subseteq X$ with $u_C=\alpha(C)>0$, put
$$
D_C(j)=\frac{1}{u_C r_j}\sum_{i\in C:x_i>0}\alpha_i (A_{ij}-P)/x_i.
$$
Then $\mathbb E_\rho D_C=1$ directly, and $D_X=1$ pointwise by (5).

For $V\subseteq Y$ one has
$$
\frac{\Psi(C,V)}{\Psi(X,Y)}
\ge u_C\left(\int_V(D_C)_+^m\,d\rho\right)^K. \tag{6}
$$
Indeed use trial weights $\nu_j f_j$ with $f\ge0$ supported in $V$. On the positive rows of $C$ the new excess divided by $x_i$ has $\alpha_i/u_C$ average $\int f D_C\,d\rho$. Jensen's inequality lower bounds the new numerator by $T u_C(\int fD_C\,d\rho)_+^\tau$. The norm ratio is $(\int f^q\,d\rho)^{1/q}$. Taking $f=\mathbf1_V(D_C)_+^{m-1}$ gives (6), since $\tau/m=K$ and the support only shrinks. A zero integral gives a trivial bound without a trial. In particular at $V=Y$ the score ratio is at least $u_C$.

### Why every retained row is eligible

For a nonempty subset $V$ of the support of $\nu$, take $C=X$ and $f=\mathbf1_V$ in the preceding calculation, now keeping the support gain. Since this trial is available at the original maximum,
$$
1\ge (s/|V|)^\eta\rho(V)^K.
$$
Under $\rho$ let $Z=\log(s\rho_j)$. The event $Z>t$ has cardinality at most $s e^{-t}$, and the event $Z<-t$ has mass at most $e^{-t}$. Thus for $t\ge0$
$$
\Pr(Z>t)\le e^{-\eta t/K},\qquad \Pr(Z<-t)\le e^{-t}.
$$
Since $\nu_j/\rho_j=e^{-Z/m}/\mathbb E_\rho e^{-Z/m}$, the two laws approach each other in total variation uniformly as $m\to\infty$. Indeed
$$
\mathbb E_\rho|e^{-Z/m}-1|\le\frac{K}{m\eta}+\frac1{m-1}
$$
by bounding $1-e^{-Z/m}$ by $Z/m$ on $Z\ge0$ and integrating $m^{-1}e^{t/m}\Pr(Z<-t)$ for the other tail. Consequently for **each** retained pivot $v$, writing $V=Y\cap N_1(v)$, we have $h:=\rho(V)\ge P-o(1)$ since $\nu(V)>P$.

### The three moves

If no uniform choice of sufficiently large $m$ works, take failures along $m\to\infty$ with $\Psi\ge m^2|Y|^J$, triples in the hull and retained pivots $v$. Then $T\ge m^2$. Let $U=X\cap N_1(v)$ and $C=X\setminus(U\cup\{v\})$. Write $t=\alpha(U)$, $u=\alpha(C)$ and $s_v=\alpha_v$. We have
$$
s_v\le m^{-2},\qquad s_v/x_v=x_v^{\tau-1}/T\le m^{-2}.
$$
By row subadditivity, failure of both alternatives implies $\Psi(C,Y)<\mu\Psi(X,Y)$. Thus $u<\mu$ by (6), with the zero mass case immediate. For positive $u$,
$$
\int (D_C)_+^m\,d\rho <(\mu/u)^{1/K}. \tag{7}
$$
Also $t=1-u-s_v$ stays bounded below by a positive constant since $\mu$ has maximum less than one. Failure of colour 1 and (6) give $\int_V(D_U)_+^m\,d\rho < (e^{-a}/t)^{1/K}$. Hölder's inequality gives
$$
\int_V D_U\,d\rho\le h e^{-L_m/m},\qquad
L_m=(a+\log t)/K+\log h.
$$
The quantities $L_m$ are bounded and uniformly positive for large $m$ by (4), $h\ge P-o(1)$ and $t\ge1-\mu-m^{-2}$. Integrating (5) on $V$, and bounding the singleton's absolute contribution by $s_v/x_v$, gives
$$
u\int_V D_C\,d\rho\ge uh+ht(1-e^{-L_m/m})-m^{-2}. \tag{8}
$$
At $u=0$ the left side means zero. The last two terms together exceed $c_0/m$ for a fixed $c_0>0$ when $m$ is large. This excludes $u=0$ and also $h=1$ by the mean-one identity.

Pass to a subsequence where the triple converges in its hull, $u\to u_0\in[0,\mu_0]$ and $h\to h_0\in[P,1]$, with $a_0,\mu_0$ the limiting active price and aggregate. If $u_0=0$, Jensen on $V$ and (8) lower bound the left side of (7) by $(P/2)(1+c_0/(mu))^m$. For a fixed integer $d>1/K$ and $m\ge 2d$, the term of degree $d$ is at least $(P/2)(c_0/(2u))^d/d!$ including the prefactor. This contradicts (7).

Otherwise put
$$
d_m=\frac{t}{u}(1-e^{-L_m/m})-\frac{1}{hum^2},\qquad
A=\frac{1-u_0}{u_0}\left(\frac{a_0+\log(1-u_0)}{K}+\log h_0\right).
$$
Then $m d_m\to A\ge A_P(u_0)>0$, using the limiting triple in (4). The average of $D_C$ on $V$ is at least $1+d_m$. By Jensen on $V$ and its complement and the global mean one, (7)'s left side is at least
$$
h(1+d_m)^m+(1-h)\left(1-\frac{h d_m}{1-h}\right)_+^m.
$$
Indeed the same expression with the actual excess of the average in place of $d_m$ is the Jensen bound, and this expression increases for nonnegative excess by differentiation. If $h_0<1$ the limit of the display is $H(h_0,A)$, where
$$
H(h,A)=h e^A+(1-h)e^{-hA/(1-h)}.
$$
At $h_0=1$ the first term alone tends to $H(1,A)=e^A$. For $A>0$ the function increases in $A$ and in $h$ up to this continuous endpoint. The former follows by differentiation, the latter from $e^{A/(1-h)}\ge1+A/(1-h)$ in the $h$ derivative. Thus the lower limit is at least $H(P,A_P(u_0))$, which exceeds $(\mu_0/u_0)^{1/K}$ by (4), again contradicting (7).

This rules out the sequence of failures, so one fixed $m$ works throughout the convex hull, independently of graph order, clique orders, maximizers and retained pivots. Any accepted move leaves positive score and strictly decreases the row set.

### Uniformity across starting states

For fixed $J$, the same $m,\tau$ and a common displacement $p-P>0$ work for any compact continuously parameterized family of menus of fixed finite length satisfying (1) strictly throughout, including the witness data. The threshold $P$ and hence the score may be chosen for the starting state and then held fixed for its whole walk. Indeed compactness gives common $\eta$ and $p-P$ in the initial perturbation. The set of pairs of starting parameters and convex combinations is compact by taking the product with the coefficient simplex. This gives the uniform first margin in (4), the upper bound below one for $\mu$ and a positive lower bound for $P$. In the failure argument one takes a subsequence on this product, using the limiting $P$ in the final comparison. The tail bounds were independent of the starting parameter. A finite union of such families works by choosing the perturbations sufficiently small and $m$ sufficiently large for all of them.

For example, along a line segment of $p,a,b,c,y$ with fixed $z,J$, endpoint feasibility in (1) implies strict feasibility throughout. The active right side is convex in $(p,y)$, as is $B$, since $D_{pp}(p,z)=z^2/[p^2(p+(1-p)z)]>0$. The left side of the alternative test in the form $-\log(e^{-b}+e^{-c})>B$ is concave.

## Part E. The exact exponential rate of Conlon’s multicolour recursion

### 1. Result and scope

All logarithms are natural. Fix an integer $r\ge 2$ and put $b=r-1$.
For $k=(k_1,\ldots,k_r)$ with positive integer entries write $m=\max_i k_i$.
The recursion of David Conlon, [*On the Ramsey multiplicity of complete graphs*](https://www.its.caltech.edu/~dconlon/Multiplicity.pdf), Combinatorica **32** (2012), 171–186, Theorems 4 and 5 of the linked preprint, is

$$
M(k)=
\begin{cases}
1 & \min_i k_i=1,\\
\left(\sum_i M(k-e_i)^{-1/m}\right)^{-m} & \min_i k_i>1.
\end{cases}
$$

Here $e_i$ denotes the $i$th unit vector. Let $c_t^{(r)}$ be the limiting minimum fraction of monochromatic $t$-sets in an $r$-edge-colouring of the complete graph, taking the number of vertices to infinity first. For $h>\log b$ define

$$
z_h(u)=b e^{-h/u},\qquad
L_h(u)=-u\log(1-z_h(u)),\qquad
\Phi_b(h)=bh+\int_0^1 L_h(u)\,du .
$$

At $u=0$ take $z_h=L_h=0$. Put $\Gamma_r=\inf_{h>\log b}\Phi_b(h)$.

**Theorem.** For each fixed $r$, as $t\to\infty$,

$$
-\log M(t,\ldots,t)=\Gamma_r t^2+
O_r\!\left(t^{3/2}\sqrt{\log t}\right),
\qquad
\limsup_{t\to\infty}\frac{-\log c_t^{(r)}}{t^2}\le \Gamma_r .
$$

The first formula holds also for the more permissive game in Section 3 in which one charges only for the surviving output order, even if the eventual output colour is announced in advance. The theorem determines the leading cost of these counting rules. It gives no matching upper bound on actual multiplicities.

As $r\to\infty$, after taking the fixed-$r$ limit,

$$
\Gamma_r=(r-1)\log(r-1)+
\frac{\pi^2}{6\log(r-1)}+
O\!\left(\frac{1}{\log^2(r-1)}\right).
$$

In particular, no fixed $\alpha<1$ gives $M(t,\ldots,t)\ge r^{-\alpha r t^2}$ uniformly in $r$ for sufficiently large $t$ depending on $r$. Section 7 gives the quantifiers. The numerical comparisons for two and three colours are separate from the proof below.

### 2. The graph implication

The minimum fraction at fixed $t\ge 2$ is nondecreasing in the host order by averaging over induced subgraphs. Thus its limit exists. We recall a proof that $c_t^{(r)}\ge M(t,\ldots,t)$, including the unequal-order assertion needed for induction.

On $n$ vertices let $D_i(s)$ count ordered tuples of $s$ distinct vertices spanning a colour-$i$ clique, divided by $n^s$. A singleton counts for every colour. For each fixed $k$ we claim that some $i$ satisfies

$$
D_i(k_i)\ge M(k)-o_{n\to\infty}(1),
$$

with the error uniform in the colouring. Induct on $\sum k_i$. The boundary is immediate. Otherwise let $M_i=M(k-e_i)$ and $p_i=(M(k)/M_i)^{1/m}$. The positive numbers $p_i$ sum to one. Assign each vertex a colour in which it has degree at least $p_i(n-1)$. Some colour $i$ receives at least $p_i n$ vertices.

In each of those colour-$i$ neighbourhoods apply the induction hypothesis at $k-e_i$. Their orders tend uniformly to infinity. If even one outputs $j\ne i$, keeping its tuples gives

$$
D_j(k_j)\ge p_i^{k_j}M_i-o(1)\ge M(k)-o(1).
$$

Otherwise prepend each assigned vertex to the tuples from its own neighbourhood. Different first entries give disjoint tuples, so

$$
D_i(k_i)\ge p_i\,p_i^{k_i-1}M_i-o(1)\ge M(k)-o(1).
$$

The replacement of $(n-1)/n$ by $1$ costs $o(1)$ for fixed orders. At equal orders the monochromatic fraction is at least any one of these normalized counts.

### 3. A stronger obstruction for accounting by output colour

Start with $k=(t,\ldots,t)$, $t\ge2$. At each prefix a rule gives positive $p_1,\ldots,p_r$ with $\sum p_j\le 1$. A letter $j$ decreases $k_j$ by one. Stop the first time any coordinate hits one, and call that coordinate $i$ the output. Every such word must be accounted for. At a step starting at $k$ and choosing $j$, charge

$$
(k_i-\mathbf 1_{i=j})\log(1/p_j).
$$

Thus a choice counts only against the number of output vertices still needed *after* that choice. The probabilities may depend on the whole preceding word. For the announced-output game fix $i$ at the outset and test only words ending with that output. Write $V_t$ for the infimum over rules of the worst total charge, for either version. The choice of announced colour is immaterial by symmetry.

Let $A(k)=-\log M(k)$. Using the probabilities of Section 2 gives $m\log(1/p_j)=A(k)-A(k-e_j)$. The actual coefficient is at most $m$, so telescoping gives $V_t\le A(t,\ldots,t)$. In the game with coefficient exactly $m$ and unrestricted outputs the optimum is $A$ even at finite orders. Indeed, at any state, any rule must use some $p_j$ at most the corresponding value of Section 2. An adversary always choosing such a $j$ gets at least the telescoping cost.

Section 6 gives the reverse asymptotic estimate already for the announced-output game. This argument concerns tests required on **all** words. It makes no assertion that an extremal colouring realizes the words selected there, and imposes no constraint on proofs using additional stops, information about common neighbours, or a different charging rule.

### 4. The minimizing parameter

Write $w_h(u)=z_h(u)/(1-z_h(u))$. For $h$ in any compact subinterval of $(\log b,\infty)$ the denominator stays uniformly positive. Differentiating under the integral gives

$$
\Phi_b'(h)=b-\int_0^1 w_h(u)\,du .
$$

The integral is continuous and strictly decreasing to zero as $h\to\infty$. As $h\downarrow\log b$ it diverges by monotone convergence. For $b>1$ the limiting integrand is asymptotic to $1/((1-u)\log b)$ at the right endpoint. For $b=1$ it diverges at every positive $u$. Thus a unique interior $h_*$ minimizes $\Phi_b$, with $\int_0^1 w_{h_*}=b$. Write $h=h_*$ for Sections 5 and 6.

A convenient alternative expression follows from integrating $L_h'(u)=-\log(1-z_h(u))+(h/u)w_h(u)$ by parts. The lower boundary term vanishes, and

$$
2\Gamma_r=bh-\log(1-b e^{-h}).
$$

For $r=2$ this is the usual one-dimensional Conlon constant in logarithmic form. To check the identification, Conlon’s Theorem 1 starts from $p(0)=e^{-H}$, $H>0$, and

$$
p'(x)=\frac{p(1-p)\log p}{x-(1+x)p}.
$$

As in Section 7 of Thomas Shanahan’s *Lower bounds for the Ramsey multiplicity of complete graphs*, set $v=-\log p$ and $f_0(v)=1/(e^v-1)$. The inverse equation $x'(v)=(x-f_0(v))/v$ has solution

$$
x_H(v)=v\int_v^H f_0(y)y^{-2}\,dy
=\int_{v/H}^1 f_0(v/u)\,du .
$$

For $0<v\le H$ this is strictly below $f_0(v)$, decreases from infinity to zero and has negative derivative. The divergence follows by restricting to $u\in[1/2,1]$ for small $v$. Thus inversion gives the ODE solution with denominator never zero, unique by local smoothness. For fixed $v$ the expression increases to $\int_0^1 w_v(u)\,du$ as $H\to\infty$ with $b=1$. Bracketing $h_*$ above and below shows that the root of $x_H(v)=1$ tends to $h_*$. Hence $\lim_{H\to\infty}p(1)=e^{-h_*}$ and Conlon’s base $(e^{-h_*}(1-e^{-h_*}))^{-1/2}$ is $e^{\Gamma_2}$.

### 5. Upper bound on the cost, including ties of the largest order

For $x\in[0,1]^r$ write $S=\sum_i x_i$, $a=\max_i x_i$. Smooth the maximum using

$$
u=\delta\log\sum_i e^{x_i/\delta},
\qquad
F_\delta(x)=h(S-u)+\int_0^u L_h(v)\,dv+h\delta\log r .
$$

We have $a\le u\le a+\delta\log r$, so $F_\delta\ge0$. Choose $\delta_0>0$ sufficiently small that $b\exp(-h/(1+\delta_0\log r))<1$. On $[0,1+\delta_0\log r]$ both $L_h$ and $L_h'$ are bounded, by the derivative formula and exponential decay at zero.

Let $\lambda_i=e^{x_i/\delta}/\sum_j e^{x_j/\delta}$. For $0<\delta\le\delta_0$,

$$
\partial_i F_\delta=h+(L_h(u)-h)\lambda_i .
$$

This gradient is a convex combination of the $r$ vectors with one entry $L_h(u)$ and all others $h$. Each vector $v$ satisfies $\sum_i e^{-v_i/u}=1$ and has nonnegative entries. Convexity and $a\le u$ give, for $a>0$,

$$
\sum_i e^{-\partial_i F_\delta/a}\le
\sum_i e^{-\partial_i F_\delta/u}\le1 .
$$

This step covers all ties without choosing a persistent largest coordinate. Since $\partial_i\lambda_i=\lambda_i(1-\lambda_i)/\delta$, every pure second derivative of $F_\delta$ has absolute value at most $C_r/\delta$ for a fixed $C_r$.

Take $x=k/t$ for orders $1\le k_i\le t$ and set

$$
P(k)=t^2 F_\delta(k/t)+(C_r/\delta)\sum_i k_i .
$$

At any nonboundary state the one-step Taylor estimate gives $P(k)-P(k-e_i)\ge t\partial_i F_\delta(x)$. As $m=ta$,

$$
\sum_i\exp\left(\frac{P(k-e_i)-P(k)}m\right)\le1.
$$

Equivalently $P(k)\ge m\log\sum_i e^{P(k-e_i)/m}$. The right-hand operation is increasing in every child and is the exact recursion for $A$. Nonnegativity at the boundary proves $A\le P$ by induction. At the diagonal $u=1+\delta\log r$, whence $F_\delta(1,\ldots,1)=\Gamma_r+O_r(\delta)$. Choosing $\delta=t^{-1/2}$ for sufficiently large $t$ yields $A(t,\ldots,t)\le\Gamma_r t^2+O_r(t^{3/2})$.

### 6. Matching lower cost from blocks of words

Announce output $1$. Put $w=w_h$ and $f(v)=(1+v)\log(1+v)-v\log(v/b)$, with $f(0)=0$. This continuous function is concave, since $f''(v)=-1/(v(1+v))$ for $v>0$. Direct substitution gives

$$
u f(w(u))=L_h(u)+h w(u),
\qquad
\int_0^1 u f(w(u))\,du=\Gamma_r .
$$

Partition $[0,1]$ into $B$ equal intervals, processed from right to left. Block $s$, $1\le s\le B$, corresponds to $I_s=[1-s/B,1-(s-1)/B]$ with left endpoint $a_s$. Prescribe integer multiplicities for its letters as follows.

* For letter $1$ take $\lfloor ts/B\rfloor-\lfloor t(s-1)/B\rfloor$.
* For each other letter take $\lfloor(t/b)\int_{I_s} w(u)\,du\rfloor$.

Each letter has total at most $t$ because $\int w=b$. Reduce its total to at most $t-2$ by deleting at most two occurrences if necessary, from any blocks containing them. Every ordering in every block is now admissible. All coordinates remain at least two, and coordinate $1$ at the end of block $s$ is at least $t-\lfloor ts/B\rfloor\ge t a_s$. After the blocks append copies of letter $1$ until it hits one. The suffix has nonnegative cost and every partial ordering is compatible with the announced output.

Within a block with $N_s$ distinct orderings, conditional on any preceding blocks, the products of the assigned probabilities over those orderings sum to at most one. This follows by summing on the prefix tree, since the outgoing probabilities sum to at most one. Choose a block word with product at most $1/N_s$ and continue. During this block every post-step output order is at least $ta_s$, hence the total charge is at least $\sum_s ta_s\log N_s$.

For clarity, write $\bar w_s=B\int_{I_s} w$. Before rounding the target count vector is

$$
v=\frac tB(1,\bar w_s/b,\ldots,\bar w_s/b).
$$

Each actual component differs from the target by at most three, including deletions. The logarithm of the multinomial count differs from
$(\sum v_i)\log(\sum v_i)-\sum v_i\log v_i$ by $O_r(\log(t+1))$ uniformly. Indeed, integral comparison for $\log(n!)$ gives $n\log n-n+O(\log(n+1)+1)$ including zero, with $0\log0=0$. Changing an argument of $x\log x$ by a bounded amount on $[0,rt+O_r(1)]$ costs $O_r(\log(t+1))$ by boundedness near zero and the derivative elsewhere. Consequently

$$
\log N_s\ge (t/B)f(\bar w_s)-O_r(\log(t+1))
\ge t\int_{I_s} f(w(u))\,du-O_r(\log(t+1)),
$$

where the last step is concavity. Since $|u-a_s|\le1/B$ and $f(w)$ is bounded for fixed $r$, this proves

$$
V_t\ge t^2\Gamma_r-O_r(t^2/B+Bt\log(t+1)).
$$

Taking $B=\lceil\sqrt{t/\log(t+1)}\rceil$ completes both asymptotics. The lower estimate still holds if the terminal letter counts are disclosed before play, since all the words used have identical totals.

### 7. Many colours

Suppose $b>1$ and put $D=\log b$, $s=h-D>0$. Substituting $y=h/u-h$ in the integral yields

$$
\Phi_b(h)=bD+bs+\frac1h\int_0^\infty
(1+y/h)^{-3}\,g(y+s)\,dy,
\qquad g(y)=-\log(1-e^{-y}).
$$

The positive series $g(y)=\sum_{n\ge1}e^{-ny}/n$ and termwise integration give $\int_0^\infty g=\zeta(2)=\pi^2/6$ and $\int_0^\infty yg(y)\,dy=\zeta(3)$. Thus letting $s\downarrow0$ gives $\Gamma_r\le bD+\zeta(2)/D$.

For $s\ge 1/b$ we already have $\Phi_b(h)\ge bD+1$, sufficient for all large $b$. Otherwise, using $(1+y/h)^{-3}\ge1-3y/h$ and monotonicity of $g$, the term after $bs$ is at least

$$
\frac1h\left(\zeta(2)-\int_0^{1/b}g(y)\,dy\right)-\frac{3\zeta(3)}{h^2}
=\frac{\zeta(2)}D+O(D^{-2}).
$$

Indeed $1-e^{-y}\ge y/2$ for $0<y\le1$, so the omitted integral is $O((1+D)/b)$, and $D<h<D+1/b$. This proves the expansion.

In particular $\Gamma_r/(r\log r)\to1$. For any fixed $\alpha<1$, each sufficiently large fixed $r$ therefore has $M(t,\ldots,t)<r^{-\alpha r t^2}$ for all sufficiently large $t$ depending on $r$ and $\alpha$. Conversely $M(t,\ldots,t)\ge r^{-r t^2}$ for every $r,t$, by the constant choice $p_i=1/r$ in the exact maximum-order game, with at most $rt$ steps of cost at most $t\log r$. These statements settle the leading dependence for the recursion raised at the end of Conlon’s preprint. They do not preclude a stronger lower bound for $c_t^{(r)}$ or imply a bound on the diagonal Ramsey numbers.

## Part F. Directed arithmetic and comparison constants

The functions `lo` and `hi` enclose the natural logarithm of a positive rational. The functions `em` and `ep` enclose $e^{-x}$ for a nonnegative rational $x$. They return lower and upper endpoints in that order. Inputs, recurrence steps and acceptance predicates use integers and exact rational numbers. The two files implement different series, range reductions and panel grids. They share no routines. The estimates below explain the direction of every rounding.

### Binary calculation in mathbounds.py

One unit is $1/S$ with $S=2^{84}$. An integer representing a function value is scaled by $S$.

* **Logarithm.** Write $x=2^k v$, $1\le v<2$. For $v$ and separately for 2 put $z=(v-1)/(v+1)\le 1/3$. Sum $2z^j/j$ for odd $j$ through 51. The omitted positive tail is at most $2/(53\cdot3^{53}(1-1/9))<1/S$. Round $z$ and its square down. The errors in units are at most 1 and $1+2/3$, respectively. In the recurrence for successive odd powers the error stays below 2, since $1+(1+2/3)/3+2/9<2$. Dividing by $j$ and flooring adds at most one further unit to the error per summand. Hence the computed lower endpoint plus 192 units bounds the true value above. The signed multiple $k\log 2$ uses the appropriate endpoint for its sign.
* **Exponential.** For $0<x<64$ use $v=x/256$ and enclose the degree-20 alternating exponential polynomial by Horner steps $Y\mapsto1-vY/j$, swapping the endpoint roles and rounding out. The alternating tail is nonpositive and has magnitude at most $4^{-21}/21!<1/S$. Subtract one unit at the low end, then square eight times rounding out. All endpoints before squaring are positive, as follows from the Horner steps with $v<1/4$. The final upper bound can be capped at one. At zero both endpoints are one. If $x\ge64$, use $[0,1/S]$ since $e>8/3$ and $(8/3)^3>16$.

### Decimal calculation in maths_recount.py

Here a unit is $1/D$ with $D=10^{23}$.

* **Logarithm.** Invert arguments below one and negate with reversed bounds. Separate powers of ten to reduce to $v\in[1,10]$, including the separate evaluation of $\log 10$. Five successive square roots, each rounded down by integer square root, give a lower approximation to $v^{1/32}$ with error at most two units. Each update contracts the old error by at least a factor of two on $[1,\infty)$ before rounding. Thus $p=1-v^{-1/32}$ is approximated from below within three units. Since $p\le 1/10$, successive positive powers computed with downward rounding have errors at most five units by induction using $1+3+5/10<5$. Sum $p^i/i$ through 24, rounding each term down. The omitted tail is at most $10^{-25}/(25(1-1/10))<1/D$. Including the factor 32, the error is at most $32(25+5\sum_{i=1}^{24}1/i)<4096$ units. This bound is added for each logarithm used.
* **Exponential.** On $0<x<64$ approximate $e^{x/64}$ from below by its positive Taylor sum through degree 26. Rounding each summand down in the recurrence from its predecessor costs at most three units per summand, since after the first summand the multiplier is at most $1/2$. The remaining tail is at most $28/(27\cdot27!)<1/D$. Add 96 units for the upper bound. Invert and square six times, with directed rounding at every stage. At zero use one. At $x\ge64$ use $[0,1/D]$ by the same elementary large-argument estimate.

### Integral enclosures

For a list of one or two strictly positive rates $a_j$, define
$$
L(s)=-s\log\left(1-\sum_j e^{-a_j/s}\right),\qquad L(0)=0.
$$
The function `area(a,b,u,n)` encloses $\int_0^u L(s)\,ds$ with $n$ panels. Passing `None` as $b$ omits the second term. At $u=0$ the result is zero. Otherwise the upper exponential estimates must sum to less than one at the right endpoint. This suffices on the whole interval by monotonicity of the exact sum. A nonpositive logarithm argument encountered in the calculation causes rejection.

Write $g(x)=-\log(1-\sum_j e^{-a_j x})$. It is convex on its domain, as a convex increasing function of the convex sum. Hence $L(s)=s g(1/s)$ is convex by the perspective inequality, or by $L''(s)=g''(1/s)/s^3\ge0$. Exponential decay gives the continuous extension and right derivative zero at the origin. On each panel the midpoint rectangle bounds the integral below by Jensen’s inequality, and the trapezoid bounds it above by convexity. Lower exponentials and an upper logarithm give a lower value of $L$. Upper exponentials and a lower logarithm give an upper value.

The binary grid uses points $u(1-(j/n)^2)$ and sums the two bounds panel by panel. The decimal grid uses $u(1-(j/n)^3)$ and collects the endpoint trapezoid weights at each node separately. Both grids use exact integer indices for endpoints and midpoints. The default is $n=1024$. Changing the number of panels affects sharpness only. Each acceptance comparison uses the actual directed endpoints.

### Enclosing the optimal exponents in Part E

Each module independently runs `benchmark()`. For $b=r-1$ and $\Phi_b(h)=bh+\int_0^1 L(s)\,ds$, with all $b$ rates equal to $h$, use the following exact rational data.

| $r$ | Centre $h_0$ | Step $d$ | Lower base | Upper base |
|---|---:|---:|---:|---:|
| 2 | 0.357773 | 0.000800 | 2.18058 | 2.18059 |
| 3 | 0.761700 | 0.000800 | 8.321 | 8.322 |

Write $M_i,T_i$ for the lower and upper estimates at $h_0+i d$ for $i=-1,0,1$. The three checks are
$$
T_0<\min(M_{-1},M_1),\qquad
2M_0-\max(T_{-1},T_1)>\log(\text{lower base}),\qquad
T_0<\log(\text{upper base}).
$$
The first places the minimizer inside the bracket, by convexity in $h$ from Section 4 of Part E. Reflect that minimizer about the centre. Its reflection is still in the bracket, so its value is at most the larger endpoint upper estimate. Convexity at their midpoint gives $\Gamma_r\ge 2M_0-\max(T_{-1},T_1)$. This proves the claimed strict bounds on $e^{\Gamma_r}$ without evaluating the minimizer numerically. These constants measure the recurrence and counting game in Part E.

## Part G. Verification and references

### Reproducing the finite calculations

The directory `code/` of the [accompanying repository](https://github.com/tee-20190/three-color-ramsey-multiplicity), supplied as `anc/code/` with the arXiv source, contains two integer witnesses, `prefix.json` and `book.json`. From that directory run `python -B -S verify_all.py` with Python 3.10 or newer. The driver expects exactly the files listed in `SHA256SUMS.txt` and that manifest itself. Store any log outside the directory. The calculations use only integers and rational numbers from the Python standard library. Both implementations check 74 prefix comparisons, 832 price triples, 5,400 tensor coefficients, two recurrence brackets and the final base comparison. Each also rejects 24 deliberately corrupted inputs. This tests the numerical inequalities used in Parts A to F. The deductions from those inequalities are given in the text.

### Related work

Conlon introduced the recurrence analysed in Part E. The common score starts from the two-set score of Chen, Fan and Wang. It and the comparison of schedules also build on weighted neighbourhood arguments, as in Kim and Liu, and earlier work on two-colour multiplicity and multicolour Ramsey numbers. The proof does not use a numerical bound for a Ramsey number.

Two other works give lower bounds for Ramsey multiplicity constants in several colours. Draganić and Sudakov prove $c_{H,k}\ge k^{-8k\Delta n}$ for the $k$-colour multiplicity constant $c_{H,k}$ of every graph $H$ with $n$ vertices and maximum degree at most $\Delta$, where $\Delta\ge1$. For $K_t$ in three colours this gives $3^{-24t(t-1)}$. For large $t$ this is weaker than the bound from Conlon’s recurrence, but their theorem is not restricted to cliques.

Brady and Gasarch use the fixed proportion $1/c$ at each step and obtain the $c$-colour lower bound $c^{-(c-1/2)k^2(1-o(1))}$ for $K_k$. For three colours the base is $3^{5/2}<15.59$. This bound is weaker than the one from Conlon’s recurrence, whose base is below $8.322$. They leave a $c$-colour version of Conlon’s sharper analysis for further research. Part E determines the exponential rate of his multicolour recurrence.

Tanaka follows a red and a blue set of common neighbours at the same time, beside an active set, to bound two-colour Ramsey numbers. Here only one additional set is retained, for a single colour.

* David Conlon, [On the Ramsey multiplicity of complete graphs](https://arxiv.org/abs/0711.4999), *Combinatorica* **32** (2012), 171–186, arXiv:0711.4999. See Theorems 4 and 5 of the [author’s manuscript](https://www.its.caltech.edu/~dconlon/Multiplicity.pdf).
* Guantao Chen, Qiong Fan and Chunxiang Wang, [A new upper bound for diagonal Ramsey numbers $R(n,n)$](https://arxiv.org/abs/2612.04894v1), arXiv:2612.04894v1, 3 December 2026, unrefereed preprint. See Section 2 of this version.
* Jaehoon Kim and Hong Liu, [Reading books with weights improves Ramsey upper bounds](https://arxiv.org/abs/2612.22375), arXiv:2612.22375.
* Nemanja Draganić and Benny Sudakov, [Ramsey numbers of sparse graphs: the power of many cliques](https://arxiv.org/abs/2612.02430), arXiv:2612.02430, 1 December 2026, unrefereed preprint. See Theorem 1.8.
* Robert Brady and William Gasarch, [A pedagogical approach to Ramsey multiplicity](https://www.cs.umd.edu/users/gasarch/RAMSEYMULT/main.pdf), manuscript dated 6 September 2023. See Corollary 24 and Section 7.
* Toru Tanaka, [Two simultaneous neighbourhoods and a machine-checked upper bound of $3.115^k$ for diagonal Ramsey numbers](https://hexagonmath.org/2612.02856v1), 2026, unrefereed preprint.
* Thomas Shanahan, [Lower bounds for the Ramsey multiplicity of complete graphs](https://github.com/tee-20190/ramsey-multiplicity-lower-bounds/tree/ec6951b939812efe93d827e36f1a036f349f5093), 2026, Sections 3–5, 7 and 12–13.
* Thomas Shanahan, [Multicolor Ramsey bounds by simultaneous common neighborhoods](https://hexagonmath.org/2612.06657v1), 2026.

### Research disclosure

AI systems assisted with mathematical development, drafting, programming and checks of the argument. The accompanying programs verify finite inequalities. The analytic argument remains open to independent review. No peer review or proof-assistant verification is claimed.
