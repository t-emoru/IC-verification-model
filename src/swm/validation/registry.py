"""
Domain and process -> validator resolution.

Spec: TECHNICAL_IMPLEMENTATION.md F.1 | Evidence: [ENG; M1, L1]

Deliberately domain-specific. Grain-size distributions are meaningless for a
lithography mask; EPE is meaningless for a spinodal field. A single shared
validator could only be the empty intersection of these.
"""
