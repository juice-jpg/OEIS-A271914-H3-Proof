import OMAStatements.S_oeis_a271914

-- Credit: @eltociear
-- Each H becomes its own step once this file is accepted. Proving all of them closes the problem.

-- Standalone extract from the upstream reduction. Only H3 is needed here.
namespace OMA.R_oeis_a271914_R1

open OMA.S_oeis_a271914

/-- Step H3: the third column: n + 1 for odd n, n + 2 for even n -/
def H3 : Prop :=
  (∀ n : ℕ, 4 < n → (Odd n → T n 3 = n + 1) ∧ (Even n → T n 3 = n + 2))

end OMA.R_oeis_a271914_R1
