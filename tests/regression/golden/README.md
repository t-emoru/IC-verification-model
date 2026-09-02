# tests/regression/golden/

Golden metric ranges, one file per tracked configuration.

## Format

Ranges, not point values. Exact floats differ across GPU model, driver, precision
mode and library version; asserting on them produces failures that carry no
information and teach reviewers to ignore the suite.

## Updating a baseline

A baseline changes only through an explicit commit that states:

1. what changed in the model, data or pipeline;
2. why the new range is correct rather than merely current;
3. the run IDs supporting the new range (>=3 seeds).

An unexplained baseline update is indistinguishable from a regression being
absorbed. [ENG; M.5]
