# -*- coding: utf-8 -*-
"""Fill the Ultimatums & Boons viewer across languages from English.

English is updated first, so it is the most complete edition. The viewer should
show the SAME cards in every language: a card a language has not translated yet
is shown in English, flagged with a banner and the version English added it in
(the changelog carries the rest). This reads each built grimoire_<lang>.json,
takes English's viewer items as the canonical set, and appends every missing one
to the other languages in place, tagged pending. Native items keep their order;
the pending ones follow, so "awaiting translation" reads as one group.

Idempotent — a pending item already present is skipped, so re-running is a no-op.
Run after every language is assembled (tools/ingest.py does this), or alone:

  python tools/ub_merge.py
"""
import glob, json, os, re, sys
import langpack
import ub_registry
from ultimatums import _slugify

BUCKETS = ('ultimatums', 'boons', 'refractions')


def _ub(data):
    for s in data.get('sections', []):
        if s.get('kind') == 'ultimatums':
            return s
    return None


def _unlink(runs):
    """A copy of the runs with cross-reference links flattened to plain text (see merge)."""
    out = []
    for r in runs or []:
        if r.get('kind') in ('link', 'flowref'):
            out.append({'kind': 'text', 't': r.get('t', ''), 'bold': r.get('bold', False),
                        'italic': r.get('italic', False), 'ref': False})
        else:
            out.append(dict(r))
    return out


def _en_refraction_parts(subtitle):
    """(scenario, campaign) from an ENGLISH refraction subtitle — "Blood Money (Children of Blood
    Campaign)" or "Children of Blood Campaign" — or (None, None) for any other shape.

    The viewer splits a subtitle itself, stripping the reader's OWN word for "campaign" so the
    name stands alone in its campaign filter. A pending card is English in a German or Italian
    viewer, so the word it carries ("Campaign") is not the one stripped, and "Children of Blood
    Campaign" turned up in the filter as a second campaign beside the fan-made cards' "Children of
    Blood". Splitting here, where the text is known to be English, gives the pending copy the same
    explicit campaign/scenario fields the fan-made cards already carry."""
    runs = subtitle or []
    if not runs or any(r.get('kind', 'text') != 'text' for r in runs):
        return None, None
    txt = ' '.join(''.join(r.get('t', '') for r in runs).split())
    m = re.match(r'^(.*?)\s*\(([^)]*)\)$', txt)
    scenario, campaign = (m.group(1).strip(), m.group(2)) if m else ('', txt)
    campaign = re.sub(r'(?i)^campaign\s+|\s+campaign$', '', campaign).strip()
    return (scenario or None), (campaign or None)


def _pending_copy(it):
    """The English card `it` as a pending copy for another language's viewer."""
    p = {k: v for k, v in it.items() if k != 'since'}
    p['pending'] = True
    # The English text carries ENGLISH glossary ids ("glossary--deckbuilding"), which do not exist
    # in this language's corpus — its cross-references would point at nothing. Copy the runs and
    # flatten those links to plain text: the card still reads in English, and no link dangles.
    # They come back the day it is translated.
    if it.get('blocks'):
        p['blocks'] = [{**b, 'runs': _unlink(b.get('runs'))} for b in it['blocks']]
    if it.get('subtitle'):
        p['subtitle'] = _unlink(it['subtitle'])
        if it.get('refraction') and not it.get('campaign'):
            scen, camp = _en_refraction_parts(it['subtitle'])
            if camp:
                p['campaign'] = camp
                if scen:
                    p['scenario'] = scen
    if it.get('since'):
        p['sinceVer'] = it['since']
    return p


def merge(datadir=None, quiet=False):
    """Fill every language's viewer from English. -> nothing; writes the grimoires it changed.

    A language this run did NOT rebuild comes back exactly as it was (unless English itself
    changed). That case used to break a one-language rebuild (`ingest.py es`): the English on
    disk is the finished, slimmed one, so
      - it already holds English's chapter-1 refractions, which were copied into Spanish as
        pending; ub_cap1 then found their slugs taken and every Spanish one stayed in English;
      - its cards have no `refraction` or `modes` (ub_registry lifts them into ub.json), so the
        copies lost the epic lead and two refractions lost their campaign;
      - and the not-rebuilt languages were re-sorted by name, which scrambled the campaign order
        ub_cap1 gave their chapter-1 refractions.
    So: English's cards are read with their ub.json record filled back in; chapter-1 refractions
    are never copied (each language's come from its own FAQ, ub_cap1); and a slimmed language
    keeps its order, only its pending copies being brought up to date."""
    datadir = datadir or langpack.DATA_DIR
    paths = {}
    for p in glob.glob(os.path.join(datadir, 'grimoire_*.json')):
        code = os.path.basename(p)[len('grimoire_'):-len('.json')]
        paths[code] = p
    say = (lambda *_: None) if quiet else print
    if 'en' not in paths:
        say('  [ub_merge] no English data yet — cross-language fill skipped')
        return
    raw = {c: open(p, encoding='utf-8').read() for c, p in paths.items()}
    datas = {c: json.loads(t) for c, t in raw.items()}
    en = _ub(datas['en'])
    if not en or 'ub' not in en:
        say('  [ub_merge] English has no ultimatums viewer — skipped')
        return
    shared = ub_registry.load_shared(datadir)
    slim = {c: ub_registry.is_slimmed(_ub(d)['ub']) for c, d in datas.items()
            if _ub(d) and 'ub' in _ub(d)}

    def full(it):
        # A slimmed card read with its shared record put back (its own fields win).
        return {**shared.get(it['slug'], {}), **it}

    def chapter(it):
        return it.get('chapter') or shared.get(it['slug'], {}).get('chapter')

    src = full if slim['en'] else (lambda it: it)
    canon = {b: [src(it) for it in en['ub'].get(b, []) if chapter(it) != 'cap1']
             for b in BUCKETS}

    reports = []
    for code, data in datas.items():
        sec = _ub(data)
        if not sec or 'ub' not in sec:
            continue
        ub = sec['ub']
        added = 0
        if slim[code]:
            if code == 'en':
                continue                          # English is the canon, and was not rebuilt
            # Not rebuilt this run: keep every card where it is. Pending copies are refreshed from
            # the canon in place (they only change if English did), dropped if English no longer
            # has the card, and a card English gained goes after the pending group.
            for b in BUCKETS:
                items = ub.get(b, [])
                native = {it['slug'] for it in items if not it.get('pending')}
                want = {it['slug']: it for it in canon[b] if it['slug'] not in native}
                out, done = [], set()
                for it in items:
                    if not it.get('pending'):
                        out.append(it)
                        continue
                    if it['slug'] not in want or it['slug'] in done:
                        continue
                    p = {k: v for k, v in _pending_copy(want[it['slug']]).items()
                         if k not in ub_registry.SHARED}
                    out.append(it if p == it else p)
                    done.add(it['slug'])
                new = sorted((want[s] for s in want if s not in done),
                             key=lambda x: _slugify(x['name']))
                if new:
                    at = max([i + 1 for i, it in enumerate(out) if it.get('pending')]
                             or [next((i for i, it in enumerate(out) if chapter(it) == 'cap1'),
                                      len(out))])
                    out[at:at] = [{k: v for k, v in _pending_copy(it).items()
                                   if k not in ub_registry.SHARED} for it in new]
                    added += len(new)
                ub[b] = out
        else:
            # Rebuilt this run: native cards in name order, then the pending group. A chapter-1
            # refraction already here (a standalone assemble.py runs ub_cap1) keeps its campaign
            # order at the end instead of being sorted in with the rest.
            for b in BUCKETS:
                items = [it for it in ub.get(b, []) if not it.get('pending')]
                native = [it for it in items if chapter(it) != 'cap1']
                cap1 = [it for it in items if chapter(it) == 'cap1']
                native.sort(key=lambda x: _slugify(x['name']))
                have = {it['slug'] for it in items}
                pend = []
                if code != 'en':                  # English is the canon; nothing to fill
                    pend = [_pending_copy(it) for it in canon[b] if it['slug'] not in have]
                    pend.sort(key=lambda x: _slugify(x['name']))
                    added += len(pend)
                ub[b] = native + pend + cap1     # native first, then the pending group
        if added:
            reports.append(f'{code}+{added}')

    for code, p in paths.items():
        text = json.dumps(datas[code], ensure_ascii=False)
        if text != raw[code]:                     # a language left as it was is not rewritten
            with open(p, 'w', encoding='utf-8') as f:
                f.write(text)
    total = sum(len(canon[b]) for b in BUCKETS)
    kept = sorted(c for c in slim if slim[c] and c != 'en')
    say(f'  [ub_merge] canonical from en: {total} card(s); '
        f'filled {", ".join(reports) if reports else "nothing (all translated)"}'
        + (f'; kept as they were (not rebuilt): {", ".join(kept)}' if kept else ''))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    merge()
