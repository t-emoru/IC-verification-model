"""
Adapter protocol shared by every corpus.

Defines the minimum contract: enumerate source files, emit manifest rows,
materialise a `ScientificBatch`, and declare which fields the corpus genuinely
provides versus which remain null. The last of these matters - an adapter that
imputes a missing field hides the gap that the Stage-0 audit is meant to surface.
"""
