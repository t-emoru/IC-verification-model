"""
Every loss term at perfect prediction.

Spec: TECHNICAL_IMPLEMENTATION.md M.1

Each term must be exactly zero when prediction equals truth. A nonzero floor
silently rescales every comparison that uses the loss, and it is invisible in
training curves because it shifts all arms alike - until the weights differ.

Also covers masked parameter regression: absent targets must contribute no
gradient rather than a zero-valued target.
"""
