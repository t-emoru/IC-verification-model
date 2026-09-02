"""
Lithography hotspot detector.

Spec: TECHNICAL_IMPLEMENTATION.md C.2, F.3 | Evidence: [L5, L6]

Outputs hotspot probability and an optional pattern/risk embedding.

Loss selection follows the benchmark's severe class imbalance. Reporting is
recall/detection, false alarms, PR-oriented and cost-sensitive operating points -
with the ICCAD benchmark's generalisation limitation documented alongside any
number produced from it. Raw accuracy on this benchmark is close to
uninformative, and strong ICCAD-2012 numbers are documented to overstate
performance on harder unseen distributions. [L5, L6]
"""
