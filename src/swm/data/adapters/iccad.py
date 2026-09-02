"""
ICCAD-2012 style hotspot benchmark adapter - OPTIONAL perception stage. [L4]

Highly imbalanced classification. Two splits are always produced: the benchmark
split for literature comparison, and a harder design/OOD probe, because strong
ICCAD-2012 results are documented to fail on harder unseen pattern distributions
and a benchmark-only split cannot reveal that. [L5, L6]

Reporting follows recall/false-alarm/PR and cost-sensitive operating points.
Accuracy on a heavily imbalanced benchmark is close to uninformative. [L5, L6]
"""
