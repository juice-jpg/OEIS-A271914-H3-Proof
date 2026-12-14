# Three rows without isosceles triangles · OEIS A271914 H3

[中文证明](docs/PROOF.zh-CN.md) · [验证说明](VERIFY.zh-CN.md) · [Lean proof](Proof.lean)

For every integer $n \ge 5$, the largest subset of a unit $3\times n$ grid containing no noncollinear isosceles triple has size

$$T(n,3)=2\lfloor n/2\rfloor+2.$$

This is the three-row conjecture recorded by Chai Wah Wu in [OEIS A271914](https://oeis.org/A271914) on 30 November 2016. Right isosceles triangles are forbidden. Collinear triples are allowed, including equally spaced ones.

The target is **H3 alone** from the [R1 reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/oeis-a271914.R1.lean). This project makes no claim about general rectangles, square grids, priority, or upstream acceptance.

## Reproduce

Use Git and a Lean installation managed by elan. Run in the directory containing this file. The first run needs network access for the pinned toolchain, packages and build cache.

```sh
lake exe cache get
lake build
lake env lean Check.lean
```

The last command elaborates an independent restatement with the original extremal function and prints the dependencies of the final theorem. Expected output:

```text
'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]
```

For optional kernel replay, run `lake env leanchecker --fresh Proof`. For the separate finite experiments, run `python3 -B check_h3.py` using Python 3.10+ without optimizations. Lean does not call Python.

## Proof guide

| Declarations in Proof.lean | Argument |
| --- | --- |
| `viewSafe`, `realizeGood`, `realizeCount` | Relate the finite grid to integer coordinates. Translate equal squared distances into a vanishing cross product and count by columns. |
| `mid`, `corner`, `knight` | Prove the three local geometric exclusions, including the two legs of length $\sqrt{5}$. |
| `freeNeighbor`, `count` | Match internal double columns to distinct empty columns. Equality forces the two end columns to be double and every empty column to be used. |
| `advance`, `gap`, `start`, `oddEnd` | In a saturated grid of odd width, the first departure from the single outer row forces an impossible gap. |
| `triple`, `outerBound`, `upper` | Handle columns containing both outer points. When the middle row is empty, each consecutive block of four columns contains two disjoint squares, hence at most four selected points. |
| `modelSafe`, `modelCount` | Place two adjacent points at the left end and, for even widths, also at the right end. Use the opposite outer row everywhere between. |
| `exactT`, `OMA.solution` | Squeeze the supremum between these bounds and split by parity. |

The terminal column is numbered $N=n-1$. The expression $N+2+(N\bmod 2)$ in the Lean proof is the claimed maximum.

## Provenance

The informal argument, Python experiments and Lean formalization were developed with AI assistance. The proof is attributed to the account publishing this project, [juice-jpg](https://github.com/juice-jpg). The standalone copies retain the definitions of [the upstream statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a271914.lean) by Sudharsan Rajendiran and H3 from the reduction by @eltociear. They omit unrelated declarations and use narrower imports. See LICENSE and NOTICE for upstream licensing and credits. The upstream submission consists of the contents of Proof.lean alone, under the filename `proofs/oeis-a271914.R1.H3.lean`.

## Local upstream check

The upstream checker returned **accepted** for `oeis-a271914.R1.H3`. The [verdict](evidence/verdict.json) and [timings](evidence/check-run.log) are local records. The proof file was also replayed [from a fresh environment](evidence/replay-fresh.log). Remote review and merging are tracked separately by the upstream project.
