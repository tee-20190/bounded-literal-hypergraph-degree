# A Full Logarithmic Degree Bound for Constraints with Bounded Literal Intersections

**Thomas Shanahan** · [ORCID 0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603) · 28 December 2026

**Research disclosure.** Thomas Shanahan directed this research. AI systems assisted with mathematical arguments, drafting, verification programs and error checking. The manuscript has not been peer reviewed. Computational checks cover selected finite instances and identities.

## Abstract

Consider a finite system of forbidden $m$-words on $N$ variables, where each variable has its own alphabet of $r \ge 2$ symbols, each word prescribes one symbol at each of $m$ distinct variables, and any two distinct words share at most $b$ common literals (variable–symbol pairs). Writing $L_v = \max_c |\{F : F(v) = c\}|$ for the maximum literal load at variable $v$, $\mu = \sum_F r^{-m}$ for the expected number of violated words under a uniform random assignment, and $K = \lceil \log m \rceil$, we prove that for every fixed integer $b \ge 1$, uniformly in $r \ge 2$ and for all sufficiently large $m$, the average-load condition
$$
  \max_F \frac{1}{m}\sum_{v \in F} L_v \le r^{m-b}\big(\log m - 300\log K\big)
$$
guarantees at least $r^N \exp(-(1 + o(1))\mu)$ valid assignments. This includes arbitrary matchings of forbidden words (in particular, ordinary $r$-colouring and $r$-DP-colouring) on $b$-simple $m$-uniform hypergraphs, as well as weakly $b$-linear Boolean $k$-CNFs in the sense of Scheder, while removing the factor $1/2$ in the leading $\log m$ constant for every fixed $b \ge 2$ from our companion variable-intersection bound and weakening the intersection hypothesis from shared variables to shared literals. For fixed $r$ and $b$, the bound improves the $\Omega(r^m/\ln m)$ vertex-degree bound of Kozik (*Random Structures & Algorithms* **48**, 2016) by a factor of $\log^2 m$.

*Regime of novelty for $b \ge 2$.* For $b \ge 2$, the plain symmetric Lovász Local Lemma already allows literal load $r^{m-1}/(em)$, which exceeds the displayed hypothesis once $r^{b-1} \ge e m \log m$ (and the asymmetric Lovász Local Lemma yields the sharp count $\exp(-(1+o(1))\mu)$ directly whenever $r^{b-1}/(m\log m) \to \infty$). Consequently, the regime of the theorem not already covered by the local lemma is $r^{b-1} = O(m\log m)$ when $b \ge 2$, and all $r \ge 2$ when $b = 1$. For $b = 1$ the same leading constant was already proved in our companion manuscript under bounded variable intersections, so the new content there is the weaker literal-intersection hypothesis.

The proof combines a grouped weighted local lemma, a random two-element-list restriction with powered auxiliary-graph neighbourhoods and selective freezing of dense variables, and a block-based binary completion lemma in which short incidence cycles are permitted whenever they stay inside small blocks of size at most $b$ at each clause, with block-aware vetoes, deletion couplings, cooling, reverse-time flag entropy, and Hall repair.

---

## 1. Main result, regime boundaries, and comparisons

For each variable $v$ in a finite ground set of $N$ variables, use its own alphabet of $r \ge 2$ symbols. An *$m$-word* $F$ prescribes one symbol $F(v)$ at each of $m$ distinct variables, and is forbidden. We also write $F$ for its underlying set of $m$ variables when discussing supports. A *literal* is an ordered pair $(v, c)$ consisting of a variable $v$ and its prescribed symbol $c$. Suppose that any two distinct forbidden words share at most $b$ common literals (in particular, they may share more than $b$ variables provided their prescriptions differ). Put
$$
  L_v = \max_c |\{F : F(v) = c\}|, \qquad \mu = \sum_F r^{-m}, \qquad K = \lceil \log m \rceil.
$$
All logarithms are natural unless marked otherwise. Families and alphabets are finite.

**Theorem 1 (Full logarithmic literal-load counting bound).** *Fix an integer $b \ge 1$. Uniformly in $r \ge 2$, for all sufficiently large $m$ (depending only on $b$), any family of forbidden $m$-words on $N$ variables with pairwise literal intersections at most $b$ satisfying*
$$
  \max_F \frac{1}{m}\sum_{v \in F} L_v \le r^{m-b}\big(\log m - 300\log K\big) \tag{A}
$$
*admits at least $r^N \exp(-(1 + o(1))\mu)$ valid assignments of the $N$ variables. Empty families satisfy the conclusion trivially, and the $o(1)$ error tends to $0$ as $m \to \infty$ uniformly in $N$, $r \ge 2$, and the family, with only $b$ fixed.*

**Remark 1.1 (Large-$r$ crossover against the plain Lovász Local Lemma for $b \ge 2$).** While Theorem 1 holds uniformly for all $r \ge 2$, its interest for $b \ge 2$ is concentrated in the regime $r^{b-1} = O(m\log m)$. Join two bad events whenever their words share a variable. For each word $F$ the size of its closed neighbourhood is at most $r\sum_{v\in F}L_v$. Since each bad event has probability $r^{-m}$, the symmetric local lemma applies if the average load on every word is at most $r^{m-1}/(em)$. Thus for $b \ge 2$, the plain symmetric Lovász Local Lemma already allows literal load $r^{m-1}/(em)$, which exceeds the right-hand side of (A) once
$$
  r^{b-1} \ge e m \log m,
$$
and the asymmetric Lovász Local Lemma directly yields the sharp counting fraction $\exp(-(1 + o(1))\mu)$ without using $b$-simplicity whenever $r^{b-1}/(m\log m) \to \infty$. Table 1 lists the explicit crossover values $r_* = (e m \log m)^{1/(b-1)}$ above which (A) loses to the plain symmetric local lemma:

| $b$ | $m$ | Crossover $r_* = (e m \log m)^{1/(b-1)}$ above which plain symmetric LLL beats (A) |
| --- | --- | --- |
| $2$ | $10^3$ | $\approx 1.9 \times 10^4$ ($1.88 \times 10^4$) |
| $2$ | $10^6$ | $\approx 3.8 \times 10^7$ ($3.76 \times 10^7$) |
| $3$ | $10^3$ | $\approx 137$ |
| $3$ | $10^6$ | $\approx 6.1 \times 10^3$ ($6.13 \times 10^3$) |

Accordingly, the regime of Theorem 1 not already covered by the local lemma is $r^{b-1} = O(m\log m)$ when $b \ge 2$, and every $r \ge 2$ when $b = 1$. For $b = 1$ the constant $1$ is already in [Comp] under bounded variable intersections, and for $r = 2$ on linear hypergraphs a logarithmic gain (with constant $1/2$) and the sharp count are due to López Sanz [LS26] (see Section 10).

**Remark 1.2 (Comparison with Kozik [Koz16], companion variable-intersection bounds, and special cases).**
* **Hypergraph $r$-colouring and $r$-DP-colouring:** Theorem 1 applies to arbitrary matchings of forbidden words on each edge of a $b$-simple $m$-uniform hypergraph (where distinct edges share at most $b$ vertices). Distinct words attached to the same edge disagree at every position, so any two distinct words share at most $b$ literals and $L_v$ is at most the ordinary vertex degree $d_v$. Ordinary $r$-colouring is the special case forbidding the $r$ constant words per edge, and $r$-DP-colouring [BK19] corresponds to arbitrary matchings per edge.
* **Explicit comparison with Kozik [Koz16]:** For fixed $r$ and $b$, J. Kozik (*Multipass greedy coloring of simple uniform hypergraphs*, *Random Structures & Algorithms* **48**(1), 2016, 125–146; `arXiv:1310.5984`) proved that any non-$r$-colourable $b$-simple $m$-uniform hypergraph has maximum vertex degree $\Omega(r^m / \ln m)$. At fixed $r$ and $b$, Theorem 1 allows maximum vertex degree $(1 - o(1)) r^{m-b} \log m = \Omega_{r,b}(r^m \log m)$, improving Kozik's vertex-degree bound by a factor of **$\log^2 m$**. Because Kozik's abstract claims no uniformity in growing $r$, we draw no growing-$r$ comparison against [Koz16].
* **Removal of the factor $1/2$ for $b \ge 2$:** Our companion standalone manuscript on $b$-simple hypergraphs [Comp] proved the degree counting bound with leading constant $\alpha_1 = 1$ at $b = 1$ and $\alpha_b = 1/2$ for all $b \ge 2$ under bounded *variable* intersections. Theorem 1 removes the factor $1/2$ for every fixed $b \ge 2$ at the same normalization $r^{m-b}$ and weakens the hypothesis from bounded variable intersections to bounded *literal* intersections (including weakly $b$-linear Boolean $k$-CNFs in the sense of Scheder [Sch10], where $L_v$ is the maximum of positive and negative literal degrees at $v$).
* **Sharpness and limits:** The exponent $-(1 + o(1))\mu$ in the count is sharp in the worst case already on disjoint single-word supports (since $(1 - r^{-m})^{|\mathcal{F}|} = \exp(-(1+o(1))\mu)$; compare also [CWD26, Prop. 1] for random-permutation matching lists). Theorem 1 does not remove the power loss $r^{b-1}$ relative to $r^{m-1}$, nor does it prove a superlogarithmic degree threshold.

### Overview of the block method

The restriction-and-completion architecture builds on our companion $b$-simple hypergraph manuscript [Comp] and on López Sanz [LS26] (binary patterns with small weighted intersections, including linear hypergraphs). The decisive new ingredient removing the factor $1/2$ for $b \ge 2$ is allowing short incidence cycles in the restricted binary system whenever every clause traversed by a short cycle uses two variables belonging to the **same block** of a small partition (blocks of size at most $b$). When testing a flip or hard-round veto at a variable $v$ in a clause $E$, we ignore only $v$'s own block mates in $E$. Globally deleting those positions from $E$ would incur an unacceptable increase in the violation mass $M$, whereas block-relative testing preserves exact exterior ball separation, deleted-branch couplings, and the full leading constant $1$ in $\log m$.

---

## 2. A weighted local lemma

Work on a finite product space of independent inputs. Group finitely many nonnegative bounded random variables $Y_i$ with specified finite input supports into groups $G$. Write $x_i = 2\mathbb{E}[Y_i]$. Suppose $x_i \le 1/2$ for every $i$, and for every $i$ the sum of $x_j$ over all $j$ lying in the same group as $i$ or having support intersecting the support of $i$ (including $j = i$) is at most $(\log 2)/2$. For any subset $S$ of indices, set
$$
  W(S) = \prod_G \left(1 - \sum_{i \in S \cap G} Y_i\right)_+, \qquad Z(S) = \mathbb{E}[W(S)].
$$

**Lemma 2 (Weighted local lemma).** *Under the assumptions above, $Z(S) > 0$ and $Z(S) \ge (1 - x_i) Z(S \setminus \{i\})$ for every $S$ and every $i \in S$. Consequently, for the full product $W$:*
1. $-\log \mathbb{E}[W] \le 2\sum_i x_i$.
2. *Under the probability law tilted by $W/\mathbb{E}[W]$, every group sum $\sum_{i \in G} Y_i$ is strictly less than $1$ almost surely.*
3. *For any nonnegative test function $f$ depending on at most $h$ inputs, its expectation under the tilted law is at most $\exp(2 h \gamma)\mathbb{E}[f]$, where $\gamma$ bounds the sum of $x_i$ over all terms whose support contains any single input.*

*Proof.* Induct on $|S|$. Adding $i$ to $S \setminus \{i\}$ reduces the group factor of $i$'s group by at most $Y_i$ (since $(1 - a)_+ - (1 - a - b)_+ \le b$ for $a, b \ge 0$), so $Z(S \setminus \{i\}) - Z(S)$ is at most the expectation of $Y_i$ times the product of the other group factors. Dropping all terms whose support touches the input support of $i$ in those remaining factors can only increase the product, and by independence the resulting expectation factors as $\mathbb{E}[Y_i]$ times $Z$ evaluated on the surviving terms. Restoring the dropped terms and the remaining terms of $i$'s own group into $Z(S \setminus \{i\})$ via the induction hypothesis costs at most $\prod_j (1 - x_j)^{-1} \le \exp(2\sum_j x_j) \le 2$ (using $-\log(1 - x) \le 2x$ on $[0, 1/2]$). Thus $Z(S \setminus \{i\}) - Z(S) \le 2\mathbb{E}[Y_i] Z(S \setminus \{i\}) = x_i Z(S \setminus \{i\})$, proving the inductive ratio.

Multiplying the ratios over all indices gives $-\log \mathbb{E}[W] \le 2\sum_i x_i$. On the support of $W$, every group factor is strictly positive, so every group sum is strictly less than $1$. For a nonnegative test $f$ on $h$ inputs, drop all terms touching those $h$ inputs from the numerator $f W$, factor by independence, and restore the dropped terms in the denominator via the inductive ratio to pay at most $\exp(2h\gamma)$. Indicators placed in singleton groups recover ordinary conditioning on avoidance. $\square$

---

## 3. Completion with blocks

Put
$$
  w = \lfloor m / K^{140} \rfloor, \quad g = K^{50}, \quad T = K^{20}, \quad
  u = K^{-49}, \quad S = \frac{K^{35}}{w}, \quad R = 10T + 20, \quad B = \log w - 50\log K.
$$
The exponent $140$ ensures $g' w = o(H_0)$ in Section 8. Note the exact scale relations
$$
  Tu = K^{-29}, \qquad wuS = K^{-14}, \qquad TwuS = K^6, \qquad T(wuS)^2 = K^{-8}, \qquad R\log w = o(g).
$$
Throughout Sections 3–9, a generic negligible error denoted $\zeta$ has size $\exp(-\Omega_b(w/K))$, with implied constants allowed to vary between occurrences.

A *binary clause* $E$ specifies a forbidden bit word $b_{E,v} \in \{0, 1\}$ on $s_E \in [w/K, 8w]$ variables, equipped with a *block partition* of $E$. Write $A_E(v)$ for the block of $E$ containing $v$, and set
$$
  k_E = \sum_{\substack{A \subseteq E\text{ block} \\ |A| \ge 2}} |A|, \qquad
  d_{E,v} = 2^{|A_E(v)| - s_E}, \qquad M = \sum_E 2^{-s_E}.
$$

**Lemma 3 (Completion lemma with blocks).** *Suppose that in a finite binary clause system every block has size at most $b$, every clause satisfies $k_E \le w/K^{20}$, and every simple cycle of length at most $g$ in the variable–clause incidence graph uses two variables belonging to the same block at every clause it traverses (where length counts incidence edges). Suppose further that for every variable $v$ and bit $d \in \{0, 1\}$,*
$$
  D_{v,d} = \sum_{E \ni v : b_{E,v} = d} d_{E,v} \le B, \qquad D_v = D_{v,0} + D_{v,1}.
$$
*Then for sufficiently large $m$ (with $b$ fixed), the fraction of valid binary assignments is at least $\exp(-(1 + o(1))M)$, uniformly in the system.*

Drop isolated variables, leaving $n_0 \le 8w 2^{8w} M$ variables, and assume there is at least one clause (otherwise the fraction is $1$). Then $\sum_v D_v = O_b(wM)$ and $(w/K)M \le \sum_v D_v / 2 \le n_0 \log w$.

### Moves and block-aware vetoes

Assign each variable independently a uniform initial bit in $\{0, 1\}$, a single offer time taking each value $t \in \{1, \dots, 2T\}$ with probability $u$ and $\infty$ with probability $1 - 2Tu$, and an independent uniform coin in $[0, 1]$. Call a variable a *satisfier* of $E$ if its current bit differs from $b_{E,v}$, and call a block *satisfying* if it contains at least one satisfier. At an offer round $t$, an offered variable $v$ of initial bit $d$ counts the clauses $E$ that it satisfies in which **no other block** of $E$ satisfies, yielding $B_v$ (evaluated on the pre-round state). Deterministic rate constants $a_{v,d,t}$ will be chosen inductively below.

* **Soft rounds ($1 \le t \le T$):** An offered variable $v$ flips using its coin with probability $a_{v,d,t} x_t^{B_v}$, where $x_t = K^{-10t/T}$.
* **Hard rounds ($T < t \le 2T$):** An offered variable $v$ *proposes* with probability $a_{v,d,t}\mathbf{1}_{B_v = 0}$. For each clause $E$ satisfied at a proposing variable $v$, *veto* $v$ if every pre-round satisfier of $E$ **outside $A_E(v)$** proposes. Simultaneously execute all non-vetoed proposals, with no retest.

Only offered variables can move. **Every hard round preserves every satisfied clause** (with no girth assumption needed): suppose for contradiction that all pre-round satisfiers of a satisfied clause $E$ executed their flips. Pick any pre-round satisfier $v \in E$. Because $v$ proposed, $B_v = 0$, so $E$ had at least one pre-round satisfier outside $A_E(v)$. Every pre-round satisfier outside $A_E(v)$ also executed—hence proposed—so $v$ was vetoed, a contradiction.

Each round's decisions inspect pre-round states within incidence distance at most $4$ (two edges to test $B_v$, two more to test vetoes), so the complete local history through round $2T$ depends only on initial inputs within incidence radius $8T < R$.

### Separation and deletion coupling

A *deleted branch* deletes a specified clause $E$ while keeping all rate constants and all other block partitions unchanged. In the incidence graph with $E$ deleted, the radius-$R$ balls around the distinct blocks of $E$ (unions of balls around their variables) are pairwise disjoint: a path of length at most $2R$ between two distinct blocks of $E$ outside $E$ would close through $E$ into a simple cycle of length at most $2R + 2 \le g$ using two distinct blocks at $E$, contradicting the short-cycle hypothesis.

Moreover, for any fixed variable $v$, all exterior radius-$R$ balls around blocks **other than** $A_E(v)$ across **all** clauses $E \ni v$ are mutually disjoint, avoid $v$, and contain no other clause incident with $v$. Indeed, any exterior path of length at most $R$ from a block $A \ne A_E(v)$ to $v$ via a different clause would form a forbidden cycle through $E$. If two such balls for $E, F \ni v$ intersected, joining their centres gives a walk of length at most $2R$; its segment in the graph with $F$ deleted cannot traverse $E$ (otherwise it yields a short exterior path to $v$ outside $F$), so continuing through $F$ back to $v$ yields a forbidden cycle at $E$. The same arguments hold with larger constant multiples of $R$ in place of $R$.

At its offer round, $v$ has been stationary since time $0$. In any clause $E$ that $v$ initially satisfies, all variables outside $A_E(v)$ have evolved identically to their evolution in the branch deleting $E$: until this round, the stationary satisfier $v$ kept the $E$-test inert for all blocks outside $A_E(v)$, and any discrepancy originating inside $A_E(v)$ cannot reach blocks outside $A_E(v)$ without crossing $E$ by the ball separation proved above (inducting round by round on any first discrepancy). Their tentative tests at this round likewise ignore $E$, and if $v$ does not propose, they continue to agree with the deleted branch through the end of the round (being merely vetoed would not preserve this agreement because $v$'s proposal can trigger vetoes in other blocks).

Deleting any parent clause $E$ at $v$ leaves $v$'s tests through all other clauses unchanged: only clauses $F$ satisfied by $v$'s initial bit are tested, and each reads only the separated exterior balls of $F$ outside $A_F(v)$, unaffected by deleting $E$. Therefore, under the same coins, every flip or proposal of $v$ in the full process also occurs in the $E$-deleted branch, and whenever $v$ starts at $b_{E,v}$ (failing $E$), the two decisions at $v$ agree identically. In particular, failure of $E$ at $v$ at either endpoint of any round in the full process implies failure at $v$ in the $E$-deleted branch. No independence assumption is made *within* any single exterior block.

### Balancing the rates

Inductively over rounds $t = 1, \dots, 2T$, choose deterministic rates $a_{v,d,t}$ so that conditional only on $v$ being offered at round $t$ with initial bit $d$, its actual flip probability is exactly $S$ in the full system and lies in $[S, S(1 + \Delta)]$ in every one-parent deleted branch, where $\Delta = 10 \cdot 2^{b - w/K}$. Before each round, subtracting the two oriented fluxes keeps the marginal bit in any one-parent deleted branch fair to within $2 T u S \Delta$. The base case $t = 1$ is immediate.

For each block $A$ of $E$, let $P_{E,A}$ be the probability in the $E$-deleted branch that every variable of $A$ fails $E$ just before round $t$. For a singleton block, $P_{E,A} = 1/2 + O(TuS\Delta)$; for a nonsingleton block $|A| \ge 2$, comparison with the initial bits and a union bound over earlier flips gives $P_{E,A} = 2^{-|A|} + O_b(TuS)$. By separation across blocks,
$$
  p_{E,v} := \prod_{A \ne A_E(v)} P_{E,A} = d_{E,v}\big(1 + O_b(K^{-14})\big), \qquad
  H_{v,d} = \prod_{E \ni v : b_{E,v} \ne d} \big[1 - (1 - x) p_{E,v}\big],
$$
where $x = x_t$ in soft rounds and $x = 0$ in hard rounds. The relative error uses $k_E TuS \le (w/K^{20}) K^{-29} (K^{35}/w) = K^{-14}$ and $w TuS \Delta = \zeta$. By exterior ball separation, $H_{v,d}$ is the exact expected multiplier conditional on $v$'s offer and initial bit, and $H_{v,d} \ge \exp(-B - o(1)) \ge K^{50}/(2w)$. In a soft round, simply set $a_{v,d,t} = S / H_{v,d}$.

In a hard round, vary all rates $a_{v,d,t}$ across the compact box $\prod [0, 2S/H_{v,d}]$. In any $E$-deleted branch, a given variable of $E$ proposes with unconditional probability at most $4uS$ (its mean tentative multiplier omits only the single factor for $E$ from $H$). Replace each $P_{E,A}$ by the probability that every member of $A$ either fails $E$ pre-round or is a proposing satisfier; this increases $P_{E,A}$ by at most $4|A|uS$. Let $Q(a)$ denote the resulting product $H$ at $x = 0$ with these enlarged block probabilities. By separation, $Q(a)$ is the exact conditional execution multiplier (passing the veto check automatically implies $B_v = 0$). Each enlarged inner product is at most $p_{E,v} \exp(O_b(wuS))$, whence $Q(a) \ge H_{v,d}(1 - O_b(B wuS)) \ge H_{v,d}/2$. Because $Q$ is coordinatewise nonincreasing and continuous in the rates (tentative decisions use fresh coins over a fixed pre-round distribution), the map $a \mapsto S / Q(a)$ is coordinatewise nondecreasing, continuous, and maps the finite box into itself; iterating from $0$ therefore converges to a fixed point, which we adopt.

Deleting a single parent clause in either round omits at most one product factor whose gap from $1$ is at most $2 \cdot 2^{b - w/K}$, restoring the $\Delta$ bound for actual flips. Across all rounds,
$$
  S \le a_{v,d,t} \le 4 K^{-15}, \qquad \big|\log(a_{v,0,t}/a_{v,1,t})\big| = O_b(D_v).
$$
Every soft flip or hard proposal—called a *move* below—has unconditional probability at most $4uS$ in any branch deleting one incident clause.

---

## 4. Short collections and exclusions

In any ordered collection of $t \le w^9$ clauses, call a block of a clause *repeated* if it contains at least one variable appearing in an earlier clause of the collection. We claim there are at most $1.01 t$ repeated blocks. Indeed, form a subgraph of the bipartite incidence graph by keeping all fresh incidences and exactly one repeated incidence from each repeated block. Any simple cycle of length at most $g$ in this retained subgraph would have its latest clause using two retained repeated incidences from distinct blocks, violating the short-cycle condition; hence this subgraph has girth greater than $g$.

Prune vertices of degree $0$ or $1$ iteratively. In the remaining $2$-core of $h \le (1 + 8w)t$ vertices and average degree $\bar{d} \ge 2$, choose a uniformly random directed edge and continue uniformly without immediate backtracking for $\lfloor g/3 \rfloor$ steps. Counting incoming edges shows every directed-edge marginal is uniform; by girth $> g$, the start and end vertices uniquely determine the walk, so its Shannon entropy is at most $2\log h$. On the other hand, the conditional entropy per step is
$$
  \frac{\sum_z d_z \log(d_z - 1)}{\sum_z d_z} \ge \log(\bar{d} - 1)
$$
by convexity of $d \mapsto d\log(d - 1)$ on $d \ge 2$ (adapting the irregular Moore bound argument of Alon, Hoory, and Linial [AHL02]), giving $\bar{d} \le 2 + O(\log w / g)$. Since every surviving variable node has degree at least $2$ and the clause-degree sum is at most twice the clause count plus $O(h\log w / g)$, we get $h = O(t)$ and edges minus vertices in the retained subgraph before pruning is at most $o(t)$, since removing a leaf preserves the difference and removing an isolated vertex increases it (also if the $2$-core is empty). That difference equals the number of repeated blocks minus $t$, proving the claim. Consequently, the total number of repeated variable occurrences in the original collection is at most $1.01 b t$.

Next, omit all occurrences of nonprivate variables (at most $2.02 b t$ incidences). We show how to omit at most $O_b(t)$ further private blocks so that the deleted radius-$R$ balls of all remaining private blocks (each taken as the union of radius-$R$ balls around its variables with its own clause deleted) are pairwise disjoint and avoid every other clause of the collection. First, for each private block whose deleted ball reaches another clause of the collection, record a shortest path from that block to the first other clause reached as a directed arc between clauses, and remove that starting block. Among the remaining private blocks, take a maximal matching of pairs whose deleted balls intersect, join each matched pair by a path through their two deleted balls (neither pair can lie in the same clause by the short-cycle condition), orient each path arbitrarily as an arc between their two clauses, and remove both matched starting blocks. Every arc has incidence length at most $2R + 2$, and distinct arcs leaving any source clause start from distinct blocks of that clause. By averaging, pick a bipartition of the collection retaining at least a quarter of the arcs directed from left to right. Any cycle of length at most $g/(2R + 2)$ in these directed arcs (including parallel edges as length $2$) would connect two distinct blocks of a left clause outside that clause by a walk of length at most $g - 2$, contradicting the short-cycle condition. Thus the kept directed graph has girth greater than $g/(2R + 2)$ and hence $O(t)$ edges by the same entropy bound, proving the $O_b(t)$ block-omission bound.

### Exceptional collections and the good event $G_2$

At the end of round $2T$, call a variable $v$ *unsafe* if it satisfies some clause in which its block is the unique satisfying block, and *safe* otherwise. For each clause $E$, let $j_E$ be its final number of satisfying blocks. *Mark* $E$ if $E$ is violated or contains fewer than three safe singleton-block variables. Call a connected collection of $t \le w^9$ clauses *exceptional* if $\sum_E j_E \le 2t$ and at least $t/12$ clauses are marked. We claim its probability is at most
$$
  e^{-t K^4} \prod_E 2^{-s_E}. \tag{1}
$$
*Proof of (1).* Specify the marked clauses and their marking reasons, all satisfying blocks across the collection, and the at most two possibly safe singleton positions in each shortage-marked clause. Summing binomial coefficients up to $2t$ out of at most $8wt$ blocks yields $\exp(O_b(t\log w))$ specifications. Omit all specified positions, all satisfying blocks, all blocks containing nonprivate variables (still $O_b(t)$ positions), and the $O(t)$ private blocks removed by the exterior-ball separation construction above. Every remaining block now has an independent deleted-branch failure test.

Each remaining nonsingleton block must fail in its deleted branch, costing at most $2^{-|A|}(1 + O_b(TuS))$, which multiplies across the collection to $\exp(O_b(t K^{-14}))$. Each remaining singleton block must fail in its deleted branch, costing at most $1/2 + \zeta$. For a remaining singleton on a violated clause, hard-round preservation forces failure already at the start of the hard phase (probability at most $1/2 + \zeta$), so subtracting from start-of-hard-phase deleted failure the subevent that it starts at the forbidden bit, receives a hard offer, and flips in its deleted branch (which would flip it in full and satisfy the clause permanently) saves at least $TuS/2$ from $1/2 + \zeta$. For a remaining singleton $v$ on a shortage clause $E$, exclude the disjoint event that $v$ starts at the forbidden bit, is never offered, and every other clause $F$ satisfied by $v$ has a final satisfier outside $A_F(v)$ (which guarantees safety together with deleted failure of $E$); by stationarity and exterior ball separation (using only the $E$-deleted ball of $v$), this excluded event has probability at least
$$
  \frac{1 - 2Tu}{2}\prod_{F \ni v : b_{F,v} \ne b_{E,v}} \big[1 - d_{F,v}(1 + O_b(K^{-14}))\big] \ge \frac{K^{50}}{4w}.
$$
Each marked clause originally has at least $w/K - w/K^{20}$ singleton blocks, leaving at least $tw/(13K) - O_b(t)$ remaining singleton tests with this improved bound and saving $\Omega_b(t K^5)$ in the exponent, which absorbs all omissions, marginal errors, and specifications to prove (1).

Let $G_2$ be the event avoiding all exceptional connected collections of size $w^2 \le t \le 100 w^3$ and all *bad stars* of $w^2$ distinct clauses in which the same variable $v$ satisfies and its block is the unique satisfying block. Put $W_v = D_v / 2 \le \log w$. Summing $\prod_E 2^{-s_E}$ over connected $t$-collections containing $v$ via ordered spanning trees costs at most $4^t W_v (8w\log w)^{t-1}$. In a bad star at $v$, all exterior blocks across the $w^2$ clauses fail independently in their deleted branches by separation, contributing at most $(4 W_v)^{w^2}/(w^2)!$. Summing all exclusion probabilities anchored at $v$ gives at most $W_v e^{-3w^2}$, and summing over all anchors costs at most $M e^{-w^2}$.

The maximum variable degree is at most $2^{8w}\log w$, so balls of radius $2R + 4$ and exclusion supports have size $\exp(O(wR)) = \exp(o(w^2))$. Every input used by an exclusion lies within radius $R$ of some anchor, so the exclusion probability sum per input is at most $e^{-2w^2}$. Applying Lemma 2 with twice the exclusion probabilities as weights gives
$$
  -\log \Pr(G_2) \le 4 M e^{-w^2}.
$$
Conditioning on $G_2$ multiplies expectations of nonnegative local functions inside a ball of radius $2R + 4$ by at most $1 + e^{-w^2/2}$, and changes local event probabilities absolutely by at most $e^{-w^2/2}$ (applying the bound also to complements).

---

## 5. Repair

For each clause $E$, let $M_E$ be the set of its safe singleton-block variables if at least three exist, and the set of all its singleton-block variables otherwise. Starting from no active clauses, repeatedly activate any clause all of whose actual final satisfiers lie in the union of $M_F$ over previously active clauses $F$. For each satisfying block of an activated clause, pick one satisfying variable and a witnessing earlier active clause $F$. Call an active clause a *centre* if it is marked or has at least two satisfying blocks, and a *leaf* otherwise. A leaf's unique chosen satisfier is unsafe, so its witness $F$ has a shortage of safe singletons (hence is marked and is a centre); assign the leaf to that centre.

On $G_2$, every connected component in the intersection graph of active clauses always contains fewer than $w^2$ centres. Suppose otherwise; at the first moment a component reaches at least $w^2$ centres, its centre count $c$ satisfies $w^2 \le c \le 8w^3 + 1$ (since a new clause touches at most $8w$ previous components). Collect all $c$ centres, every leaf witnessing any chosen satisfying block of a centre, and—after contracting each centre with its assigned leaves and taking a spanning tree on the contracted groups—at most $2(c - 1)$ connecting leaves realizing the tree edges. This yields a connected subcollection of size $t = O(w^4)$ containing a witness for every satisfying block. In activation order, every satisfying block is repeated, so $\sum j_E \le 1.01 t$. Subtracting the $t - c$ leaf contributions bounds the centre sum by $c + 0.01 t$, whence $t \le c + (c + 0.01 t) + 2(c - 1)$, giving $t \le 5c \le 100 w^3$. Since every unmarked centre has at least two satisfying blocks, at least $(c - 0.01 t)/2 \ge t/12$ centres are marked, making the collection exceptional and contradicting $G_2$.

By the star exclusions in $G_2$, each centre has at most $8w^3$ assigned leaves, so every final active component has at most $w^2(1 + 8w^3)$ clauses, and its first activated clause was violated. In any subcollection of $l$ active clauses of a component, every variable in $M_E$ is a singleton block, so repeated incidences restricted to $M_E$ number at most $1.01 l$ by Section 4. Because $|M_E| \ge 3$, the union of $M_E$ over any $l$ clauses has size at least $3l - 1.01 l \ge l$. By Hall's marriage theorem, pick distinct representatives $v_E \in M_E$ and set each to its satisfying bit for $E$ (breaking ties deterministically). Every inactive clause retains a satisfier outside the union of all active $M_F$. Thus repair produces a valid assignment while modifying at most $w^2(1 + 8w^3)$ times the number of final violations.

---

## 6. Cooling

All expectations in this section are computed prior to conditioning on $G_2$. For a clause $E$ of size $s$ in a given round, call a block *moving* if at least one of its members makes a soft flip or hard proposal. For any specified $j$ moving blocks and at most one additional specified exceptional block, the event that all remaining blocks of $E$ fail at a specified endpoint of the round has probability at most
$$
  C_b\, 2^{-s} (C_b u S)^j. \tag{2}
$$
Indeed, movement in full implies movement in deletion for at least one member of each specified moving block, and failure of every other tested block passes to deletion; distinct blocks then have independent deleted tests. Omitting failure on $j + 1$ blocks costs at most $2^{b(j + 1)}$, each moving block costs at most $4b u S$ by a union bound, and the remaining relative errors are absorbed by the balancing estimates. In particular, because $E$ has at most $s$ blocks, summing over all exact sets of $j \ge 2$ moving blocks (with remaining blocks failing) weighted by $j$ costs $O_b(2^{-s}(s u S)^2)$ by binomial expansion (which is at most $O_b(2^{-s}(w u S)^2)$ since $s \le 8w$).

Let $U_{E,t}$ indicate violation of $E$ immediately before round $t$ (with $t = 2T + 1$ for the end), set $Z_t = \sum_E U_{E,t}$, and put $h_t = 2^s \mathbb{E}[U_{E,t}]$. Deletion gives $h_t \le 1 + O_b(K^{-14})$. In a soft round $t$, the signed change $U_{E,t+1} - U_{E,t}$ equals the sum over flipping members of singleton blocks of the individual changes each alone would produce, up to expected absolute error
$$
  O_b\!\big(2^{-s}((s u S)^2 + k_E u S)\big).
$$
Indeed, whenever $j \ge 2$ blocks move, any discrepancy requires all nonmoving blocks to fail and is bounded by $1 + bj$, contributing $O_b(2^{-s}(s u S)^2)$; when the sole moving block has size at least $2$, summing (2) over such blocks contributes $O_b(2^{-s} k_E u S)$.

For a singleton block $\{v\} \subseteq E$, freeze $v$ at its forbidden bit $b_{E,v}$ up to round $t$. The probability that all other blocks of $E$ fail before round $t$, multiplied by $2^{s-1}$, equals $h_t + O_b(Tu)$: in $h_t$, freezing $v$ has weight $1 - (t - 1)u$ while earlier offers at $v$ contribute $O_b(Tu)$ by deletion on the remaining blocks independently of $v$'s offer time. Given $v$'s offer at round $t$ and initial bit $b_{E,v}$, the flip test at $v$ depends only on the separated exterior balls of other incident clauses away from $v$, so it is independent of the frozen failure test and has mean $S$. For the gain term, $v$ begins satisfying $E$, so all other blocks of $E$ evolve to round $t$ in their $E$-deleted branches; they all fail with probability $2^{1-s}(1 + O_b(K^{-14}))$, and conditional on that event, $v$'s offer, and initial bit, $v$ flips with probability $x_t S(1 + O_b(\zeta))$.

Dividing the resulting expected change by $2^{-s}$ and using $s \le 8w$, $s u S \le 8 w u S = O(K^{-14})$, and $k_E / s \le K^{-19}$ gives
$$
  h_{t+1} - h_t = s u S\big(x_t - h_t + O_b(K^{-14} + K^{-19} + Tu)\big).
$$
Using $h_1 = x_0 = 1$, $|x_t - x_{t-1}| \le 10\log K / T$, and $s u S \ge K^{-15}$ in this contracting geometric recursion yields
$$
  h_{t+1} = x_t + O_b(K^{-4}) \quad (0 \le t \le T), \qquad \mathbb{E}[Z_t] \le M\big(x_{t-1} + O_b(K^{-4})\big) \quad (1 \le t \le T + 1).
$$

---

## 7. Reverse experiment and proof of Lemma 3

Fix the offer schedule. Let $p_v$ be the probability of a soft flip or hard proposal at $v$ given the pre-round state and offers ($p_v = 0$ if $v$ is not offered); choices use independent fresh coins. In a hard round, attach a *flag* to each satisfying block $A$ of each clause $E$, recording the exact subset of proposing satisfiers in $A$ if every pre-round satisfier of $E$ outside $A$ proposed, and $\emptyset$ otherwise. The union of the executed flips and all recorded flag subsets recovers the proposal set exactly, so the forward transition mass including flags equals the product of the corresponding Bernoulli masses.

Define the reverse process starting from independent uniform terminal bits, using the exact same offer schedule. At each round backwards, draw independent flips on the offered variables using the post-round state with the same soft rule or, in a hard round, just the first test $B_v = 0$, replacing a blocked probability ($B_v > 0$) on an offered variable by $\xi = w^{-100}$. In a hard round, after drawing the predecessor state, independently draw each block flag from its marginal forward distribution under fresh independent proposal coins at that predecessor. This forms a properly normalized reverse kernel giving strictly positive mass to every forward-observed flag. Write $\mathcal{L}$ for the log ratio of forward to reverse transition products. We prove
$$
  \mathbb{E}[\mathcal{L} \mid G_2] \le (1 + o(1))M.
$$
Upper bounds on nonnegative local costs may be computed unconditionally and multiplied by $1 + e^{-w^2/2}$ from Section 4.

**Flags and vetoes.** A nonempty flag on block $A$ of $E$ requires a proposing satisfier in $A$ and every satisfier outside $A$ proposing, which forces at least $j \ge 2$ satisfying blocks (by $B_v = 0$). Given the exact set of $j$ satisfying blocks and the flagged block, (2) bounds this event with all $j$ blocks moving and all other blocks failing pre-round. Conditional on the pre-state and offers, any positive nonempty flag outcome has probability at least $S^{bj} 2^{-b}$ (positive proposal probabilities lie in $[S, 1/2]$, and non-proposals need only be specified inside $A$), while the empty-flag entropy term is bounded by the probability of a nonempty flag. Summing (2) with weight $O_b(j^2 \log w)$ over $j \ge 2$ bounds the expected negative log reverse flag mass by $O_b(M T (wuS)^2 \log w) = o(M)$. The same bound controls the expected number of vetoes, each vetoed proposal contributing $\log(p_v/(1 - p'_v)) \le \log 2$ apart from flags (where $p'_v$ is the reverse flip probability).

**No move.** For a non-proposing offered variable $v$, the cost is $\log((1 - p_v)/(1 - p'_v))$, bounded by
$$
  2 \widehat{p}'_v \mathbf{1}_{\{\widehat{p}'_v > p_v\}} + 2\xi \mathbf{1}_{\{\text{hard and reverse blocked}\}},
$$
where $\widehat{p}'_v$ is the pre-leakage reverse probability. The first term requires a satisfied clause $E$ in which all blocks other than $A_E(v)$ failed pre-round and one of them gained a satisfier during the round. Holding $v$ stationary and non-proposing throughout the round keeps all exterior blocks of every clause satisfied by $v$ evolving in their deleted branches through the end of the round; dropping the non-proposal event at $v$ after coupling, the gain costs $O_b(d_{E,v} s_E u S)$ (one deleted move plus failure of the other blocks). Dropping the $E$-factor from $\widehat{p}'_v$ leaves an independent product bounded by $2 H_{v,d}$ (by balancing before and after the round), so multiplying by $a_{v,d,t}$ costs at most $4S$. Reverse blocking costs $O_b(D_v)$ by a union bound over post-round single satisfying blocks in the coupling. Summing with offer probabilities gives
$$
  O_b\!\left(TuS \sum_E s_E 2^{-s_E}(s_E u S) + Tu\xi \sum_v D_v\right) = o(M).
$$

**Actual flips.** Extract $\log(a_{v,d,t}/a_{v,1-d,t})$ from each flip. Unconditionally these opposite logs cancel because both oriented flip probabilities equal $uS/2$; conditioning on $G_2$ costs $O_b(T e^{-w^2/2}\sum_v D_v) = o(M)$ by the absolute local-probability bound.

For soft flips, the remainder is $\beta_t (B'_v - B_v)$ with $\beta_t = 10 t \log K / T$ and $B'_v$ the post-round count. Whenever only a singleton block moves in $E$, this matches $\beta_t(U_{E,t} - U_{E,t+1})$, and both vanish if no block moves; any discrepancy with $j$ moving blocks requires all nonmoving blocks to fail and costs at most $(1 + bj)\beta_t$. By (2), the total expected absolute discrepancy is $O_b(M T((wuS)^2 + (w/K^{20})uS)\log K) = o(M)$. Telescoping the main term and dropping the nonpositive terminal term yields $\sum_{t=1}^T (\beta_t - \beta_{t-1}) Z_t$ ($\beta_0 = 0$), whose conditional expectation is at most $(1 + o(1))M$ by Section 6 (since for $h = 10\log K / T$, $h/(1 - e^{-h}) = 1 + o(1)$).

For hard flips, a remainder occurs only when the flip creates a satisfier in the unique satisfying block of a clause $E$, costing at most $\log(1/\xi)$. If that block is a singleton, $E$ must have been violated before the round (otherwise all pre-round satisfiers would have proposed, impossible by veto), so each such clause is charged at most once by one variable, contributing at most $Z_{T+1}\log(1/\xi)$ with conditional expectation $o(M)$. For a nonsingleton block, apply (2) with that block moving and all other blocks failing post-round (passing to deletion), costing $O_b(MT(w/K^{20})uS\log w) = o(M)$. This proves $\mathbb{E}[\mathcal{L}\mid G_2] \le (1 + o(1))M$.

**End of the proof of Lemma 3.** Compare the forward trajectory conditioned on $G_2$ with the reverse trajectory from uniform terminal bits (both draw the same unconditioned offer schedule; initial and terminal uniform factors cancel, and $G_2$ is determined by the terminal state $Y$). By the log-sum inequality grouping paths by $Y$,
$$
  n_0 \log 2 - H(Y) \le -\log\Pr(G_2) + \mathbb{E}[\mathcal{L} \mid G_2] \le (1 + o(1))M,
$$
where $H$ is Shannon entropy in nats. By (1) for a single clause and local conditioning, Section 5 repair modifies at most $a = 2 w^2(1 + 8w^3) e^{-K^4} M = o(n_0)$ bits in expectation (since $(w/K)M \le n_0 \log w$). By subadditivity and concavity of binary entropy, the difference vector has entropy at most $a\log(e n_0 / a) = o(M)$ (using $n_0 \le 8w 2^{8w} M$). Since the repaired valid assignment and the difference vector determine $Y$, the repaired assignment has entropy at least $n_0\log 2 - (1 + o(1))M$, proving Lemma 3. $\square$

---

## 8. Restriction to a binary system

Put $p = w/m$ and $A = \log w - 60\log K$. Call a variable $v$ *eligible* if $r^{b-m} L_v \le A$. Every word $F$ contains at least $10 m/K$ eligible positions for large $m$, because by (A) the normalized average of $r^{b-m} L_v$ over $F$ is at most $A - 20$ while $A \le K$. Summing over its $r$ symbols bounds the maximum raw word degree per variable by
$$
  D_0 \le m K r^{m - b + 1}.
$$
Independently at each eligible variable, leave a *free slot* with probability $p$. Assign every free slot an independent uniform ordered pair of distinct symbols from $[r]$, and assign every nonfree variable an independent uniform single symbol from $[r]$. Resolving each free pair by an independent fair bit would recover the uniform product law on $[r]^N$. Call a word *live* if every assigned singleton or pair on its variables contains its prescribed symbol.

### Powered neighbourhoods and large-dense words

Set $H_0 = m/K^{70}$ and $g' = (b + 2)(g + 2)$. Form an auxiliary graph on variables by joining two variables if their pair degree in words exceeds $r^{m - b - H_0}$. Its maximum degree is at most $m^2 K r^{1 + H_0}$. Call two distinct variables *near* if their auxiliary graph distance is at most $g'$, and *distant* otherwise. The set $N_v$ of near neighbours of $v$ has size at most $L = (1 + m^2 K r^{1 + H_0})^{g'}$. Call a position $v \in F$ *dense in $F$* if it has at least $b$ near neighbours inside $F$, and *sparse in $F$* otherwise. Because any specified $(b + 1)$-set of variables occurs in at most $r^{b+1}$ words by the literal-intersection bound, the number of words dense at any fixed variable is at most
$$
  D_* = L^b r^{b + 1} \le r^{m / K^{15}}
$$
for large $m$ (using $g' H_0 = o(m / K^{15})$).

Call $F$ *large-dense* if it has at least $m / K^5$ dense positions. For each large-dense word, exclude the event that every dense position's singleton or pair contains its prescribed symbol. These exclusions depend **only** on the dense positions and have probability at most $r^{-m/(2K^5)}$, giving incident weight per input at most $D_* r^{-m/(2K^5)} = \zeta$. Moreover, every dense position has raw degree strictly greater than $r^{m - b - H_0}$, so if the family has $n$ words there are at most $mn / r^{m - b - H_0}$ such variables; hence the total probability sum of large-dense exclusions is at most
$$
  \frac{mn D_*}{r^{m - b - H_0}} r^{-m/(2K^5)} = \mu \zeta.
$$
Discard all large-dense words after recording these exclusions; all remaining classifications stay fixed.

### Selective freezing and heavy-pair deletion

Independently draw a fair bit at each free position to resolve it in case it becomes frozen. *Freeze* a variable if it is dense in **any remaining live word**, fixing its symbol via that fair bit if it is free. ("Live" always refers to the original singletons and pairs.) Frozen variables are never altered again.

Inside a word $F$, a *heavy pair* consists of two sparse near positions. By definition of sparseness, the heavy graph on $F$ has maximum degree at most $b - 1$. Let $a$ be the number of free sparse positions in $F$, and let $k$ count those among them incident with a heavy pair having both ends free. If $k > w / K^{20}$, delete all $k$ of these slots from the binary clause of $F$ alone; otherwise delete none. Compute this deletion **before** freezing, and let $s_0$ be the number of free sparse positions remaining after this deletion alone. Freezing always takes precedence over deletion when testing prescribed symbols.

For each remaining live word $F$ whose frozen positions all receive their prescribed symbols, form a binary clause forbidding the corresponding subword on its nonfrozen, nondeleted free sparse positions (avoiding this subword guarantees avoiding $F$). Write $s$ for its final binary length. Put
$$
  I_F = 2^{a - s_0}, \qquad \zeta_* = \exp\!\big(-\Omega_b((w/K^{20})\log K)\big).
$$
Uniformly even conditional on the free statuses of any fixed set of at most $b$ positions,
$$
  \mathbb{E}[I_F] \le 1 + \zeta_*. \tag{3}
$$
Indeed, a maximal matching in the both-free heavy graph has size at least $k / (2b)$. When $k > w / K^{20}$, discarding matches touching the conditioned positions leaves at least $j = \lceil k/(4b) \rceil$ disjoint free heavy pairs; a union bound gives probability at most $(e b m p^2 / j)^j \le (O_b(K^{-80}))^j$ (since $m p^2 \le w K^{-100}$), absorbing $2^k$ and the tail sum.

Exclude liveness of $F$ whenever $a > 8w$ or $s_0 < 2w/K$. Each exclusion costs at most $r^{-m}\zeta$: averaging first over the fewer than $m/K^5$ dense positions multiplies fixed-symbol probability by at most $(1 + p)^{m/K^5} \le e^{w/K^5}$, while the $l \ge 9m/K$ eligible sparse positions give a binomial average weighted by $2^a$. For $a > 8w$, inserting $4^{a - 8w}$ bounds this by $4^{-8w} e^{7w}$ ($7 - 8\log 4 \approx -4.09 < 0$); for $a < 3w/K$, inserting $4^{3w/K - a}$ bounds it by $4^{3w/K}\exp(-pl/2) \le \exp((3\log 4 - 4.5)w/K)$ ($3\log 4 - 4.5 \approx -0.34 < 0$); in the intermediate range $3w/K \le a \le 8w$, $s_0 < 2w/K$ forces deletion of more than $a/3$ slots and thus a matching of $j = \lceil a/(6b) \rceil$ free heavy pairs, costing at most $(e b l / j)^j (a / l)^{2j} = (O_b(a / l))^j$ given $a$, which absorbs $2^a$ since $a/l = O(Kp)$.

### Geometric exclusions and block formation

For any fixed distinct words $F_1, \dots, F_t$, their joint liveness probability is at most
$$
  r^{-mt + b\binom{t}{2}} \exp(tw). \tag{4}
$$
Indeed, at any single variable, three or more distinct prescribed symbols are impossible; one costs at most $(1 + p)/r$, and two distinct symbols cost at most $2p/(r(r - 1)) \le r^{-2}$ for large $m$. Thus distinct literals cost at most $(1 + p)/r$ multiplicatively, and the literal-intersection bound limits repeated literals to at most $b\binom{t}{2}$.

Exclude the following configurations of distinct live words:
1. Two words sharing at least $b + 1$ variables.
2. Two words both dense at a common variable.
3. A word $F$ meeting two distinct words $G, H$ with $G$ dense at its chosen intersection point with $F$ and $H$ dense at its chosen intersection point with $F$.
4. A simple incidence cycle of length at most $g'$ containing some word whose two cycle junctions are **distant** (this includes a $2$-word cycle).

Every exclusion rooted at a given word sums to at most $r^{-m}\zeta$: choices number at most $m^{b+1} r^{b+1} + m D_*$ for pairs, $m^2 D_*^2$ or $O(m^2 D_0 D_*)$ for triples, and—for cycles—at least **two** words on the cycle have nonadjacent junctions in the auxiliary graph (the distant-junction word plus at least one other, since otherwise the rest of the cycle would form an auxiliary path of length at most $g'$), allowing us to close the cycle with a nonroot word in at most $2t(m D_0)^{t-2} m^2 r^{m - b - H_0}$ ways. Since $g' w + b g'^2 + g'\log m = o(H_0)$ and $H_0 \gg w$ (here $w = \lfloor m / K^{140} \rfloor$ guarantees $g' w = o(H_0)$), (4) bounds the sum by $r^{-m}\zeta$. Across the entire system these geometric and length exclusions sum to at most $\mu\zeta$ in total and at most $D_0 r^{-m}\zeta = \zeta$ per input (using $b \ge 1$).

On avoidance of these exclusions, any live word has at most $b$ of its sparse variables frozen by other words (at most one witness word, intersecting in at most $b$ variables), so every final binary clause length satisfies $s \in [w/K, 8w]$.

**From short cycles to blocks.** In each resulting binary clause $E$, identify two positions if there exists a path of length at most $g$ between them outside $E$ in the binary incidence graph, and take the transitive closure to obtain the block partition of $E$. Every simple cycle of length at most $g$ then uses two positions in the same block at every clause it traverses. Moreover, every block has size at most $b$: otherwise taking a connected subset of $b + 1$ positions in the raw relation joins any two of them by an exterior walk of length at most $bg$; shortening to a simple path and closing via $E$ shows all $b + 1$ positions are pairwise near by the cycle exclusions, impossible because all $b + 1$ are sparse in $F$. The same argument shows each block of size at least $2$ is a clique of near positions in $F$, so $k_E \le w / K^{20}$ by the heavy-pair deletion rule.

---

## 9. Controlling the weighted sign loads and proof of Theorem 1

The final task is bounding the weighted sign loads $D_{v,d} \le B$ despite possible external freezing of sparse positions.

### Exceptional terms at a pivot

Fix a variable $v$. Call a live word $F$ containing $v$ as a sparse position *exceptional at $v$* if $F$ shares some position $x$ distant from $v$ with a distinct live word $G$ dense at $x$. Exclude the existence of $l = \lceil \sqrt{m} \rceil$ such distinct $F_i$ with witnesses $x_i, G_i$ for which **all $2l$ words $F_1, \dots, F_l, G_1, \dots, G_l$ are distinct**. Under the geometric exclusions of Section 8, this distinctness is automatic: each $G_i$ avoids $v$ (by the $2$-word cycle at $v, x_i$), no $x_i$ lies in any other $F_j$ (same reason), and $G_i = G_j$ would yield the $3$-word cycle $v, F_i, x_i, G_i, x_j, F_j, v$ with distant junctions.

For fixed $v$, by (4) the sum of these exclusion probabilities is at most
$$
  (D_0 m D_*)^l r^{-2ml + b\binom{2l}{2}} e^{2lw} \le r^{-ml/2}.
$$
There are at most $mn$ pivots, and any single input touches at most $(1 + m D_0)^2$ pivots (reachable within two words), so these exclusions cost at most $\mu\zeta$ in total and $\zeta$ per input. On avoidance, the fewer than $l$ exceptional terms at $v$ contribute at most $l 2^{b - w/K} < 1$ to either sign load $D_{v,d}$.

### Ordinary terms at a pivot

Fix an eligible variable $v$ and a pair index $d \in \{0, 1\}$. For each word $F$ sparse at $v$, define a local random variable $Z_F$ supported on $F$ itself: require $F$ to be live, $a \le 8w$, $s_0 \ge 2w/K$, all dense positions of $F$ to take their prescribed symbols under their preassigned fair resolutions, and $v$ to be free, nondeleted, with prescribed symbol $F(v)$ at index $d$. If any condition fails, set $Z_F = 0$; otherwise let $s_1$ count retained free sparse positions of $F$ outside $\{v\} \cup N_v$ before freezing, and set $Z_F = 2^{-s_1}$.

On avoidance of all earlier exclusions, every nonexceptional contributing term at $(v, d)$ is bounded above by $Z_F$ (all $s_1$ positions outside $\{v\} \cup N_v$ remain unfrozen and outside $A_E(v)$), and $Z_F \le B_* = 2^{b - 2w/K}$ because $|F \cap (\{v\} \cup N_v)| \le b$. Under the original product law,
$$
  \mathbb{E}[Z_F \mid v, N_v] \le a_* = (1 + \zeta_*) r^{b - m}, \qquad
  \mathbb{E}[Z_F] \le 2^b p\, r^{-m}, \tag{5}
$$
where conditioning fixes all inputs on $\{v\} \cup N_v$. For the conditional estimate, drop all requirements on the at most $b$ positions in $F \cap (\{v\} \cup N_v)$; conditional on free locations, each remaining dense position costs $1/r$ (via its fair resolution) and each remaining sparse position costs $1/r$ after $2^{-s_1}$ weighting, except for a factor $2$ when free and deleted—multiplying by at most $I_F$ and applying (3). For the unconditional bound, restore the pivot test of probability $p/r$ and allow up to $b - 1$ unweighted free positions in $N_v$ (costing at most $2^{b-1}$), again applying (3). Because $\mathbb{E}[Z_F \mid v, N_v] = 0$ unless $F(v)$ equals the symbol at index $d$ of $v$, summing over $F$ gives at most $a_* L_v \le A + 1$ for every conditioning on $\{v\} \cup N_v$.

Set $h = m^4$, $C = B - 2$, and $C' = C - h B_* > 0$. In one group for $(v, d)$, collect the terms
$$
  (C')^{-h} \prod_{j=1}^h Z_{F_j}
$$
over all ordered $h$-tuples of distinct counted words whose remainders $F_j \setminus (\{v\} \cup N_v)$ are pairwise disjoint, declaring support $\bigcup_{j=1}^h F_j$. Under the $2$-word cycle exclusion of Section 8, all positive $Z_F$ at $v$ have pairwise disjoint remainders outside $\{v\} \cup N_v$; hence $\sum_F Z_F > C$ forces the group sum to exceed $1$ (at each of the $h$ draws, at least $C - (h - 1)B_* > C'$ weight remains).

Conditional on $(v, N_v)$, each product factors by independence. Writing $\theta = (A + 1)/C'$, the group expectation is at most $\theta^h \le e^{-2m^3}$ eventually (since $B - A = 10\log K$). For the terms containing a fixed word $F$, retain the exact conditional mean in $F$'s slot, sum over the other $h - 1$ slots (allowing repeats after factoring), and average with (5) to get at most
$$
  h (C')^{-1} \theta^{h-1} \mathbb{E}[Z_F] \le e^{-m^3} r^{-m},
$$
uniformly even for arbitrarily large $r$. Summing over $d \in \{0, 1\}$ and $v \in F$ costs at most $2m e^{-m^3}\mu$ globally and at most $2m e^{-m^3} D_0 r^{-m}$ per input.

### Assembly and completion of Theorem 1

Apply Lemma 2 with each exclusion indicator in its own singleton group alongside all sign groups $(v, d)$. Every support has size at most $m^5$, every group weight is exponentially small, and the per-input weight sum is $\gamma \le \zeta$. Hence the tilted restriction law satisfies every exclusion almost surely, enforces $D_{v,d} \le C + 1 \le B$ in the residual binary system, and has density at most $\exp(o(\mu))$ relative to the product law.

To control the residual mass $M$, observe that
$$
  M \le \sum_F 2^{-s_0} \mathbf{1}_{\{F\text{ live and its dense symbols correct}\}}
        + \sum_{F, x, G} \mathbf{1}_{\{F, G\text{ live}\}},
$$
over remaining words, where in the second sum $G \ne F$ is dense at $x \in F \cap G$. Before tilting, the first sum has expectation at most $(1 + \zeta_*)\mu$ by (3), and the second costs at most $n m D_* r^{-2m + b} e^{2w} \le \mu\zeta$ by (4). Since each summand depends on at most $2m$ inputs, Lemma 2 gives $\mathbb{E}_{\mathrm{tilt}}[M] \le (1 + o(1))\mu$.

Finally, resolve all remaining free pairs by independent fair bits. Because freezing depends only on the singleton and pair assignments, conditional on those assignments every resolution bit is independently fair, so the untilted experiment recovers the exact uniform product law on $[r]^N$. Under the tilted restriction, Lemma 3 guarantees conditional valid fraction at least $\exp(-(1 + o(1))M)$ among the fresh bits. Undoing the $\exp(o(\mu))$ density factor and applying Jensen's inequality yields overall valid fraction at least $\exp(-(1 + o(1))\mu)$, completing the proof of Theorem 1. $\square$

---

## 10. Scope and attribution

The parameter $b$ in this paper denotes the common-literal intersection bound. Note that (A) bounds an average of per-variable *maxima* $L_v = \max_c |\{F : F(v) = c\}|$; replacing the maximum over symbols by the average over symbols would not follow from this proof.

For ordinary $b$-simple hypergraphs where each edge meets at most $\Delta_E$ other edges, $\sum_{v \in F} L_v \le m + b\Delta_E$, so (A) allows edge degree up to $(1 - o(1))(m/b) r^{m-b}\log m$ for arbitrary matchings of forbidden words on $b$-simple supports. For weakly $b$-linear constraints with bounded literal intersections alone, one applies (A) directly.

Classical antecedents include Erdős and Lovász [EL75], Kostochka and Kumbhat [KK09], Kostochka and Rödl [KR10], Scheder [Sch08, Sch10], and Chandrasekaran, Goyal, and Haeupler [CGH10] (bounded variable intersections up to log factors). Sparse recolouring antecedents include Kozik [Koz16] (whose $\Omega(r^m/\ln m)$ vertex-degree bound at fixed $r, b$ is improved here by $\log^2 m$), Kozik and Shabanov [KS16] ($b = 1$, without the $\log m$ gain), and Akhmejanova and Shabanov [AS20] (bounded intersections, order $m r^{m-b}$ without the $\log m$ gain). In an unrefereed preprint on diagonal Ramsey numbers, Gu [Gu26] gives a two-colourability criterion for uniform hypergraphs that takes account of the sizes and multiplicities of their intersections. We cite it from its public abstract only and make no detailed comparison. For large-palette colouring of sparse or uncrowded hypergraphs at fixed rank, see Kostochka–Mubayi–Rödl–Tetali [KMRT01], Frieze–Mubayi [FM13], Dhawan–Methuku–Vo [DMV26], and Yu–Zhang [YZ26]; those $\log r$ thresholds operate in the bounded-rank regime with different limiting conventions, and we make no claim of domination at large $r$ (compare Remark 1.1) or of a $\log(mr)$ threshold.

The closest antecedent for $r = 2$ is the unrefereed manuscript of López Sanz [LS26]. Its main theorem takes distinct $m$-element sets of binary variables, each forbidding one pattern and optionally the complementary pattern. Write $d_v$ for the number of sets containing $v$, and fix $0 < \rho \le 1$, $c > 0$ and $0 < \epsilon < 1$. If
$$
  \max_F \sum_{\substack{G \ne F \\ |G \cap F| \ge 2}} 2^{-|G \setminus F|} \le \exp(-c m^\rho)
  \quad\text{and}\quad
  \max_F \frac{1}{m}\sum_{v \in F} d_v \le (1 - \epsilon)\frac{\rho}{2}\, 2^{m-1}\log m,
$$
it states that the valid fraction is at least $\exp(-(1 + o(1))\mu)$ as $m \to \infty$. Linear hypergraphs satisfy the first condition with $\rho = 1$, since the sum is empty. So for $r = 2$ and $b = 1$, on linear supports with these patterns, both the $\log m$ gain and the sharp count are already stated there, at half of our leading constant.

The theorem of López Sanz [LS26] is not limited to linear hypergraphs, and neither theorem contains the other. Its first condition allows intersections of unbounded size, as in its application to cliques of complete graphs, which no fixed $b$ covers. For $r = 2$ and $b \ge 2$, when that condition holds with $\rho = 1$, it allows average vertex degree on each set up to $(1/2 - \delta)2^{m-1}\log m$ for each fixed $0 < \delta < 1/2$. This is $(1 - 2\delta)2^{b-2}$ times the leading term $2^{m-b}\log m$ of (A). Conversely, a bound $b \ge 2$ on intersections does not imply the first condition. Words that share one common set of $b$ literals and are otherwise disjoint can satisfy (A) while the sum above has order $m\log m$. Theorem 1 needs no such condition.

To the best of our knowledge (based on a bounded literature sweep through December 28, 2026), no earlier source establishes the full leading constant $1$ in $\log m$ at the normalization $r^{m-b}$, uniformly in $r \ge 2$, for $b \ge 2$ under bounded variable or literal intersections alone, that is, with no further condition on the intersections. No formal machine certification of the full asymptotic proof or exhaustive priority claim is asserted. If $m$ is too small for $\log m - 300\log K$ to be positive, (A) imposes no obligation on a nonempty family.

### References

* **[AHL02]** N. Alon, S. Hoory, and N. Linial, *The Moore bound for irregular graphs*, Graphs and Combinatorics **18** (2002), no. 1, 53–57.
* **[AS20]** M. Akhmejanova and D. Shabanov, *Coloring hypergraphs with bounded cardinalities of edge intersections*, Discrete Mathematics **343** (2020), no. 4, 111692; `arXiv:1909.00448`.
* **[BK19]** A. Bernshteyn and A. Kostochka, *DP-colorings of hypergraphs*, European Journal of Combinatorics **78** (2019), 134–146; `arXiv:1807.08178`.
* **[CGH10]** K. Chandrasekaran, N. Goyal, and B. Haeupler, *Satisfiability thresholds for $k$-CNF formula with bounded variable intersections*, `arXiv:1006.3030` (2010; preprint).
* **[Comp]** T. Shanahan, *Sharp Counting and Improved Colouring Bounds for $b$-Simple Hypergraphs and DP-Colouring* (2026; companion manuscript, not peer reviewed), <https://github.com/tee-20190/b-simple-hypergraph-coloring>, establishing the $\alpha_1 = 1$, $\alpha_b = 1/2$ ($b \ge 2$) degree counting bound under bounded variable intersections, together with edge-count and growing-$b$ extensions.
* **[CWD26]** R. Cui, L. Wan, and F. Dong, *DP color functions of hypergraphs*, Journal of Combinatorial Optimization **51** (2026), no. 3, Article 37, 1–14; `arXiv:2503.14879`.
* **[DMV26]** A. Dhawan, A. Methuku, and M.-Q. Vo, *List coloring uncrowded hypergraphs at the shattering threshold*, `arXiv:2606.18048` (2026; preprint).
* **[EL75]** P. Erdős and L. Lovász, *Problems and results on $3$-chromatic hypergraphs and some related questions*, in *Infinite and Finite Sets* (Keszthely, 1973), Colloq. Math. Soc. János Bolyai, Vol. 10, North-Holland, Amsterdam, 1975, pp. 609–627.
* **[FM13]** A. Frieze and D. Mubayi, *Coloring simple hypergraphs*, Journal of Combinatorial Theory, Series B **103** (2013), no. 6, 767–794; `arXiv:0809.2979`.
* **[Gu26]** Q. Gu, *Upper and lower bounds for diagonal Ramsey numbers*, Zenodo, 15 December 2026; DOI `10.5281/zenodo.25225793` (unrefereed preprint).
* **[KK09]** A. V. Kostochka and M. Kumbhat, *Coloring uniform hypergraphs with few edges*, Random Structures & Algorithms **35** (2009), no. 3, 348–368.
* **[KMRT01]** A. Kostochka, D. Mubayi, V. Rödl, and P. Tetali, *On the chromatic number of set systems*, Random Structures & Algorithms **19** (2001), no. 2, 87–98.
* **[Koz16]** J. Kozik, *Multipass greedy coloring of simple uniform hypergraphs*, Random Structures & Algorithms **48** (2016), no. 1, 125–146; DOI `10.1002/rsa.20590`; `arXiv:1310.5984`.
* **[KR10]** A. V. Kostochka and V. Rödl, *Constructions of sparse uniform hypergraphs with high chromatic number*, Random Structures & Algorithms **36** (2010), no. 1, 46–56.
* **[KS16]** J. Kozik and D. A. Shabanov, *Improved algorithms for colorings of simple hypergraphs and applications*, Journal of Combinatorial Theory, Series B **116** (2016), 312–332; `arXiv:1409.6921`.
* **[LS26]** L. López Sanz, *Counting colourings with sparse intersections* (`sparse.tex`, commit `ad46ffb8f159`, 26 December 2026), GitHub repository `llopez-s/erdos-1029-ramsey` (HEAD `488b0a5653f1`, 27 December 2026; unrefereed AI-assisted manuscript).
* **[Sch08]** D. Scheder, *Satisfiability of almost disjoint CNF formulas*, `arXiv:0807.1282` (2008; preprint).
* **[Sch10]** D. Scheder, *Unsatisfiable linear CNF formulas are large and complex*, Proc. 27th International Symposium on Theoretical Aspects of Computer Science (STACS 2010), LIPIcs Vol. 5, pp. 621–632; DOI `10.4230/LIPIcs.STACS.2010.2490`; `arXiv:0905.1587`.
* **[YZ26]** J. Yu and J. Zhang, *A polynomial criterion for DP-coloring of uncrowded hypergraphs*, `arXiv:2607.05256` (2026; preprint).
