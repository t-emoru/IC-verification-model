"""
Container-agnostic reading of source archives and writing of evaluation
artifacts.

Handles the deposit's storage formats without assuming a single convention -
the Stage-0 audit must be able to open a file whose internal structure is not
yet known, which is the point of auditing it. [D1]
"""
