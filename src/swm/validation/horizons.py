"""
Dual predictability horizons.

Spec: TECHNICAL_IMPLEMENTATION.md F.4 | Evidence: [ENG; M1]

    H_pix = max(h for h in horizons if pixel_metric(h)        <= eps_pix)
    H_sci = max(h for h in horizons if scientific_distance(h) <= eps_sci)

Reads tolerances from `docs/PREREGISTRATION.md` and refuses to report a
confirmatory horizon if they were not frozen beforehand; such a run is labelled
exploratory instead.

The two horizons answer different questions - "when does this stop tracking the
specific trajectory" versus "when does it stop being physically informative" -
and a model can be excellent on one and poor on the other. [M1]
"""
