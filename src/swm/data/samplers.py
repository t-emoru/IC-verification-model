"""
History and horizon sampling.

Spec: TECHNICAL_IMPLEMENTATION.md B.6

    history_frames: 1        # ablated over 1, 2, 4, 10  (I.4)
    mode: random_horizon     # one_step | random_horizon | multi_horizon | whole_horizon
    delta_min: 1
    delta_max: 50
    sampling: log_uniform_or_curriculum

Random-horizon training is what makes arbitrary target-time queries possible;
one-step training is retained as a baseline rather than replaced. The exact
horizon curriculum is tuned on validation and is not treated as a published
optimum. [ENG; M1, N4]
"""
