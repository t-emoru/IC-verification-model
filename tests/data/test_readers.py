"""
Tests for the Stage-0 raw readers and preview tooling.

Spec: TECHNICAL_IMPLEMENTATION.md B.1, M.2, M.3

These run on synthetic fixtures and need no corpus, so they stay in the fast
suite. The important assertions are not that a figure was produced but that the
readers are HONEST: a prefix read must equal the eager read, blank frames must be
detected, an ambiguous shape must be flagged rather than guessed, and a layout
construct the parser does not understand must be reported rather than dropped.
"""

from __future__ import annotations

import io
import zipfile

import numpy as np
import pytest

from swm.data.readers import glp as glp_reader
from swm.data.readers import npz_stream as ns
from swm.visualization.preview import microstructure as micro
from swm.visualization.preview import style


@pytest.fixture
def arrays():
    rng = np.random.default_rng(0)
    return rng.random((9, 6, 8, 8)).astype(np.float32)


@pytest.fixture
def npz_compressed(tmp_path, arrays):
    p = tmp_path / "c.npz"
    np.savez_compressed(p, train=arrays)
    return p


@pytest.fixture
def npz_stored(tmp_path, arrays):
    p = tmp_path / "s.npz"
    np.savez(p, train=arrays)
    return p


# --- headers ---------------------------------------------------------------


def test_headers_report_shape_without_loading(npz_compressed, arrays):
    h = ns.array_headers(npz_compressed)["train"]
    assert h.shape == arrays.shape
    assert h.dtype == arrays.dtype
    assert h.compressed
    assert h.nbytes == arrays.nbytes


def test_headers_handle_uncompressed(npz_stored, arrays):
    h = ns.array_headers(npz_stored)["train"]
    assert h.shape == arrays.shape and not h.compressed


# --- partial reads ---------------------------------------------------------


@pytest.mark.parametrize("start,count", [(0, 1), (0, 4), (3, 2), (8, 5)])
def test_prefix_read_matches_eager_read(npz_compressed, arrays, start, count):
    """A streamed slice must be bit-identical to the full load it avoids."""
    got = ns.read_slice(npz_compressed, "train", start=start, count=count)
    assert np.array_equal(got, arrays[start : start + count])


def test_prefix_read_works_on_stored_and_npy(tmp_path, npz_stored, arrays):
    npy = tmp_path / "a.npy"
    np.save(npy, arrays)
    assert np.array_equal(ns.read_slice(npz_stored, "train", 2, 3), arrays[2:5])
    assert np.array_equal(ns.read_slice(npy, None, 2, 3), arrays[2:5])


def test_out_of_range_and_bad_key_raise(npz_compressed):
    with pytest.raises(IndexError):
        ns.read_slice(npz_compressed, "train", start=99, count=1)
    with pytest.raises(KeyError):
        ns.read_slice(npz_compressed, "nope", start=0, count=1)


def test_eager_load_guard(monkeypatch, npz_compressed):
    """The size guard must fire before memory is exhausted, not after."""
    monkeypatch.setattr(ns, "MAX_EAGER_BYTES", 8)
    with pytest.raises(MemoryError, match="guard"):
        ns.read_full(npz_compressed, "train")
    assert ns.read_full(npz_compressed, "train", allow_large=True).shape[0] == 9


def test_nested_npz_read(tmp_path, arrays):
    outer = tmp_path / "outer.zip"
    with zipfile.ZipFile(outer, "w") as z:
        b = io.BytesIO()
        np.savez_compressed(b, arr_0=arrays[0])
        z.writestr("0/gt.npz", b.getvalue())
    assert ns.list_nested(outer) == ["0/gt.npz"]
    assert np.array_equal(ns.read_nested_npz(outer, "0/gt.npz"), arrays[0])


# --- axis inference --------------------------------------------------------


def test_axis_inference_confident_cases():
    a = micro.infer_axes((510, 201, 64, 64))
    assert a.layout == "(N, T, H, W)" and a.confident
    assert (a.n_sequences, a.n_frames) == (510, 201)

    b = micro.infer_axes((30400, 1, 64, 64))
    assert b.confident and "T=1" in b.note  # grain-growth pre-cut clips


def test_axis_inference_flags_ambiguity_rather_than_guessing():
    """Non-square frames are reported as unverified, not silently accepted."""
    assert not micro.infer_axes((510, 201, 64, 32)).confident
    assert not micro.infer_axes((7, 3, 2, 5, 9)).confident


# --- blank-frame detection -------------------------------------------------


def test_blank_detection_discriminates():
    """
    The deposit blanks input frames in prediction arrays. Missing that makes a
    model look like it predicted an empty field.
    """
    assert style.is_blank(np.zeros((8, 8)))
    assert style.is_blank(np.full((8, 8), 0.5))  # constant is also blank
    assert not style.is_blank(np.random.default_rng(0).random((8, 8)))


# --- glp parsing -----------------------------------------------------------


def test_glp_reports_unknown_constructs(tmp_path):
    """
    An unrecognised construct must surface in `unparsed`. Silently dropping
    geometry produces a picture that looks right and is incomplete.
    """
    p = tmp_path / "t.glp"
    p.write_text(
        "BEGIN\nCNAME c\nLEVEL M1\n"
        "RECT 1 0 0 100 200 ;\n"
        "PGON 1 500 0 700 0 700 300 500 300 ;\n"
        "SOMETHING_NEW 1 2 3\n"
        "END\n"
    )
    layout = glp_reader.parse(p)
    assert len(layout.rects) == 1
    assert len(layout.polygons) == 1  # odd leading layer id handled
    assert any("SOMETHING_NEW" in u for u in layout.unparsed)
    assert layout.token_counts["RECT"] == 1


def test_glp_rasterize_returns_none_without_geometry(tmp_path):
    p = tmp_path / "empty.glp"
    p.write_text("BEGIN\nCNAME c\nEND\n")
    assert glp_reader.rasterize(glp_reader.parse(p)) is None


# --- figures ---------------------------------------------------------------


def test_trajectory_preview_writes_figure_and_metadata(tmp_path, arrays):
    src = tmp_path / "train.npz"
    np.savez_compressed(src, arr_0=arrays)
    out = tmp_path / "fig.png"
    meta = micro.preview_trajectory(src, out, n_frames=4)
    assert out.exists() and out.stat().st_size > 0
    assert meta["shape"] == arrays.shape
    assert len(meta["frames"]) == 4
