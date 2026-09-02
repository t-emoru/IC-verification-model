# configs/experiments/

An experiment file declares a **set** of runs - arms x seeds - and the comparison
that will be made between them. It exists so that a comparison is defined before
it is run, not selected afterwards from whatever finished first.

## Rules

- **Matched everything.** Architecture comparisons hold the manifest, input
  history, target horizons, preprocessing and scientific metrics fixed. A
  comparison that varies two things answers no question. [ENG; T4]
- **>=3 seeds** for any architecture or ablation claim, reported mean +/- std.
  A single lucky run is not a result. [ENG; T4]
- **No family is declared the winner** until it wins under the same split,
  horizon and scientific metrics as its controls. [ENG; T4]
- Preregistered hypotheses live in `docs/PREREGISTRATION.md`. The experiment file
  names the hypothesis it tests.
