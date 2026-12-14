import Proof

-- Check the expanded statement using the upstream extremal function.
open OMA.S_oeis_a271914
example : ∀ n : ℕ, 4 < n →
    (Odd n → T n 3 = n + 1) ∧ (Even n → T n 3 = n + 2) := OMA.solution

#print axioms OMA.solution
