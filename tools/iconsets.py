# -*- coding: utf-8 -*-
"""Group the set icons that are the SAME product mark traced slightly differently.

Every "( <icon> 20)" in the books is traced off the page and fingerprinted by shape
(faq_seticons._fingerprint), which is what collapses ~500 marks onto a few dozen products. It is
a *quantised* fingerprint, though, so a mark the page rendered a hair differently — a path the
tracer split, a coordinate that rounded the other way — lands on a neighbouring hash: 179 distinct
fingerprints for 59 real products. That is harmless while the icon is only ever drawn (they all
look the same), but useless for *identifying* the product, which is what the ArkhamDB resolver
needs: 46 near-identical hashes each learn their product separately, and most learn nothing at all.

So the traced SVGs are compared as pictures instead of hashes: each is rendered to a small
bitmap and grouped with any other whose bitmap differs in only a handful of pixels. The grouping
is checkable — the resolver reports any group whose references disagree about which product it
is, which is exactly what over-merging two different marks would look like.
"""
import glob
import os

import fitz

import langpack

FAQSETS_DIR = os.path.join(langpack.ROOT, 'assets', 'faqsets')
_N = 24                                # bitmap side; big enough to tell the marks apart
_TOL = 30                              # pixels that may differ (of 576) and still be the same mark


def _bitmap(svg_text):
    doc = fitz.open('svg', svg_text.encode())
    page = doc[0]
    m = fitz.Matrix(_N / page.rect.width, _N / page.rect.height)
    pix = page.get_pixmap(matrix=m, alpha=False, colorspace=fitz.csGRAY)
    return bytes(1 if b < 128 else 0 for b in pix.samples)


def bitmaps(directory):
    """{name: bitmap} for every traced mark in a directory.

    The key is the filename stem — a fingerprint under assets/faqsets/, an art id under
    assets/products/."""
    out = {}
    for path in sorted(glob.glob(os.path.join(directory, '*.svg'))):
        try:
            with open(path, encoding='utf-8') as f:
                out[os.path.basename(path)[:-4]] = _bitmap(f.read())
        except Exception:
            continue                   # an unreadable trace simply stays on its own
    return out


_BLANKS = []


def featureless(bits, tol=_TOL):
    """True if a traced mark is a bare disc or square — a plate whose cut-out shape was lost.

    Every knocked-out "Return to…" mark is a black disc or square until its paper shapes are
    traced, so two different products' failed traces are the SAME picture to same_picture():
    in 1.9.1 a bare disc printed beside "Barricade" (Return to the Night of the Zealot) matched
    the Italian legend's equally bare disc for Return to the Forgotten Age, and the name spread
    to all four books. A blank carries no identity, so it must never be matched."""
    if not _BLANKS:
        for svg in ('<circle cx="50" cy="50" r="50"/>', '<rect width="100" height="100"/>'):
            _BLANKS.append(_bitmap('<svg xmlns="http://www.w3.org/2000/svg" '
                                   'viewBox="0 0 100 100">' + svg + '</svg>'))
    return any(sum(x != y for x, y in zip(bits, b)) <= tol for b in _BLANKS)


_ROUND = []


def same_mark_any_plate(bits, pool, tol=_TOL):
    """Every entry of `pool` that is the same picture as `bits` INSIDE the inscribed circle,
    nearest first.

    Editions disagree about a mark's plate: the German FAQ sets its "Rückkehr zu…" marks on a
    square in the prose and on a disc in its own icon table (Return to the Circle Undone), and
    the corners alone put the two 128 pixels apart, so seven German references stayed nameless.
    Inside the circle they are one drawing. Only a fallback, for when same_picture() finds
    nothing; the caller decides what to do with more than one hit."""
    if not _ROUND:
        r = _N / 2.0
        _ROUND.extend(i for i in range(_N * _N)
                      if ((i % _N) + .5 - r) ** 2 + ((i // _N) + .5 - r) ** 2 <= (r - .5) ** 2)
    hits = []
    for name, b in pool.items():
        d = sum(bits[i] != b[i] for i in _ROUND)
        if d <= tol:
            hits.append((d, name))
    return [n for _, n in sorted(hits)]


def framed_bitmap(svg_text, hi=96):
    """A mark's bitmap with its own ink as the frame: cropped to the drawing, then scaled.

    Traces and hand-made vectors frame one drawing differently — the Grimoire's trace of
    Carolyn Fern's deck mark sits narrower and off-centre in its box, 118 pixels from the
    official vector of the very same drawing, 8 pixels once both are cropped to their ink."""
    doc = fitz.open('svg', svg_text.encode())
    page = doc[0]
    pix = page.get_pixmap(matrix=fitz.Matrix(hi / page.rect.width, hi / page.rect.height),
                          alpha=False, colorspace=fitz.csGRAY)
    w, h, px = pix.width, pix.height, pix.samples
    xs = [i % w for i, b in enumerate(px) if b < 128]
    if not xs:
        return None
    ys = [i // w for i, b in enumerate(px) if b < 128]
    x0, x1, y0, y1 = min(xs), max(xs) + 1, min(ys), max(ys) + 1
    return bytes(1 if px[(y0 + int((j + .5) * (y1 - y0) / _N)) * w
                         + x0 + int((i + .5) * (x1 - x0) / _N)] < 128 else 0
                 for j in range(_N) for i in range(_N))


def same_mark_any_frame(bits, pool, tol=_TOL):
    """Every entry of `pool` (framed_bitmap()s) within `tol` of `bits`, nearest first. A
    fallback like same_mark_any_plate(): the caller only takes an answer all hits agree on."""
    hits = sorted((sum(x != y for x, y in zip(bits, b)), name)
                  for name, b in pool.items() if b is not None)
    return [n for d, n in hits if d <= tol]


def same_picture(bits, pool, tol=_TOL):
    """The entry of `pool` that is the same picture as `bits`, or None.

    groups() asks this of one directory against itself; this asks it of two, which is the only
    reason the marks printed in the prose and the marks printed in the books' own icon LEGEND
    had never been compared — they live in different directories. Same bitmap, same tolerance:
    a mark either is a drawing we already hold or it is not, and which folder the drawing came
    from does not change the answer."""
    best = None
    for name, b in pool.items():
        d = sum(x != y for x, y in zip(bits, b))
        if d <= tol and (best is None or d < best[0]):
            best = (d, name)
    return best[1] if best else None


def groups(directory=FAQSETS_DIR):
    """{fingerprint: group_id} over every traced set icon on disk.

    The group id is the alphabetically first fingerprint in the group, so it is stable across
    builds as long as the art is (a new mark can only ever start a new group or join one)."""
    bits = bitmaps(directory)
    buckets = []                       # [(representative_bitmap, [fp, …]), …]
    for fp in sorted(bits):
        b = bits[fp]
        for rep, members in buckets:
            if sum(x != y for x, y in zip(b, rep)) <= _TOL:
                members.append(fp)
                break
        else:
            buckets.append((b, [fp]))
    out = {}
    for _rep, members in buckets:
        gid = members[0]
        for fp in members:
            out[fp] = gid
    return out
