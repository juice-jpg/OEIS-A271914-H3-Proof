import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Int.Interval
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Fin

-- Standalone extract. Imports narrowed and the unrelated combined theorem omitted.
/-!
# OEIS A271914: no-isosceles-triangle point sets in an n X k grid

Source: https://oeis.org/A271914
Credit: Sudharsan Rajendiran

A271914 is the symmetric array `T(n,k)` (`n, k ≥ 1`), read by antidiagonals, where `T(n,k)` is the
maximal number of points that can be chosen in an `n × k` rectangular grid such that no three
distinct points form an isosceles triangle. The entry states the following conjectures:
`T(n,k) ≤ n + k - 1`; the main diagonal `T(n,n)` appears to equal `2n - 2` for `n > 1`;
(Chai Wah Wu, Nov 2016) for `n > 4`, `T(n,3) = n + 1` if `n` is odd and `T(n,3) = n + 2` if `n` is
even; and if `n` is even, then `T(n,k) ≤ n + k - 2` for `k ≥ 2n`. We state all four, as a
conjunction.

Conventions: the grid is `Fin n × Fin k` with integer coordinates; a triangle is three distinct
non-collinear points (collinear triples are not triangles: e.g. `T(1,k) = k` in the data), and it is
isosceles when two of its sides have equal length, i.e. some vertex is at equal squared distance
from the other two. `T n k` is the largest cardinality of a good subset of the grid (a finite
maximum, computed with `Finset.sup`). Natural subtraction in `n + k - 1`, `2n - 2`, `n + k - 2` is
exact in the stated ranges.
-/

namespace OMA.S_oeis_a271914

/-- Squared Euclidean distance between two grid points. -/
def d2 {n k : ℕ} (p q : Fin n × Fin k) : ℤ :=
  ((p.1 : ℤ) - q.1) ^ 2 + ((p.2 : ℤ) - q.2) ^ 2

/-- Collinearity of three grid points (vanishing cross product). -/
def collinear {n k : ℕ} (p q r : Fin n × Fin k) : Prop :=
  ((q.1 : ℤ) - p.1) * ((r.2 : ℤ) - p.2) = ((r.1 : ℤ) - p.1) * ((q.2 : ℤ) - p.2)

/-- No three distinct points of `S` form an isosceles triangle: there is no apex `p` and two other
distinct points `q, r` of `S`, not collinear with `p`, at equal distance from `p`. -/
abbrev Good {n k : ℕ} (S : Finset (Fin n × Fin k)) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, ∀ r ∈ S, ¬ (p ≠ q ∧ p ≠ r ∧ q ≠ r ∧ ¬ collinear p q r ∧ d2 p q = d2 p r)

open Classical in
/-- A271914: `T(n,k)`, the maximal size of a good subset of the `n × k` grid. -/
noncomputable def T (n k : ℕ) : ℕ :=
  ((Finset.univ : Finset (Finset (Fin n × Fin k))).filter Good).sup Finset.card

end OMA.S_oeis_a271914
