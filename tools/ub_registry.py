# -*- coding: utf-8 -*-
"""One record per card for the Ultimatums, Boons & Refractions viewer.

"Ultimatum of Scorched Earth" is one card. It has one picture, one illustrator, one
encounter-set symbol, one campaign symbol, and it belongs to one chapter — none of which
is a translation. Only its NAME and its RULE TEXT are.

Until now every language carried a whole copy of every card, and the copies drifted: the
Italian refraction for The Drowned City had no campaign symbol because the Italian FAQ's
own icon table does not list that campaign, and the German ones had none at all. Nobody
could see it, because a missing icon looks like a design decision.

So the shared half is lifted out into data/ub.json, written once:

    slug -> {cat, refraction, chapter, card, w, h, thumb, tw, th, illus, set, collection,
             fanmade, author}

and each language keeps only what it actually says:

    {slug, name, subtitle, blocks, campaign, scenario, since, sinceVer, pending}

The app puts the two back together when it loads a language (hydrateUB in js/app.js), so
the viewer sees exactly the records it always did. Adding a language now means translating
names and rules; the pictures, the illustrators and the symbols come for free — and cannot
disagree, because there is only one of each.
"""
import json
import os
import collections

import langpack

# What belongs to the card rather than to a language. `set` and `collection` are art ids
# (the encounter-set and campaign symbols); `chapter` is which rulebook the card came from.
# `fanmade`/`author` mark the player-made Cultist Challenges cards — the author is a name,
# not a translation — so they ride along here too and reach every language once. `mode` marks
# a card for a variant of play ('epic' Epic Campaign Mode, 'forbidden'), added in Grimoire 1.2.
SHARED = ('cat', 'refraction', 'chapter', 'card', 'w', 'h', 'thumb', 'tw', 'th',
          'illus', 'set', 'collection', 'fanmade', 'author', 'modes')
BUCKETS = ('ultimatums', 'boons', 'refractions')

REGISTRY = os.path.join(langpack.DATA_DIR, 'ub.json')


def _grim_path(code):
    return os.path.join(langpack.DATA_DIR, 'grimoire_%s.json' % code)


def _ub_of(data):
    for s in data.get('sections', []):
        if s.get('kind') == 'ultimatums' and isinstance(s.get('ub'), dict):
            return s['ub']
    return None


def load_shared(datadir=None):
    """slug -> the card's shared record in data/ub.json (empty if the file is not there yet).

    The steps that run after the languages are built (ub_merge, ub_es) read grimoires from disk,
    and a language this run did NOT rebuild is still slimmed: its cards carry no `chapter`,
    `refraction` or `modes`. They look those up here instead of reading them as absent."""
    path = os.path.join(datadir, 'ub.json') if datadir else REGISTRY
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f).get('cards', {})
    except (OSError, ValueError):
        return {}


def is_slimmed(ub):
    """True when a viewer's own cards have had their shared fields lifted into ub.json — a
    language this run did not rebuild. A freshly assembled one carries `card` on every native
    card (the pending copies may still lack it, so they do not count)."""
    native = [it for b in BUCKETS for it in ub.get(b, []) if not it.get('pending')]
    return not native or not all('card' in it for it in native)


def build(codes=None, quiet=False):
    """Write data/ub.json and slim every language's copy. -> (cards, fields lifted)."""
    def say(*a):
        if not quiet:
            print(*a)

    codes = list(codes or langpack.codes())
    loaded = {}
    for code in codes:
        path = _grim_path(code)
        if not os.path.exists(path):
            continue
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
        if _ub_of(data) is not None:
            loaded[code] = data
    if not loaded:
        say('  ub registry: no built language carries the viewer — skipped')
        return 0, 0

    # Gather every card, then agree on each shared field. Where the languages disagree it is
    # because some of them are MISSING a value, not because they mean different things — an
    # edition whose icon table omits a campaign simply had nothing to point at. The value the
    # most languages carry wins; ties go to the registry's own language order, so the answer
    # does not depend on the order the files happened to be read in.
    seen = collections.OrderedDict()
    for code in codes:
        ub = _ub_of(loaded.get(code) or {}) or {}
        for bucket in BUCKETS:
            for rec in ub.get(bucket, []):
                seen.setdefault(rec['slug'], []).append((code, rec))

    # A card's shared record can be rebuilt here only from a language whose grimoire still
    # carries the fields inline — one just (re)assembled, before THIS step slims it away. On a
    # single-language rebuild (`ingest.py de`), English is not re-assembled and stays slimmed,
    # so an English-only card (a late English boon, the fan-made Cultist Challenges cards)
    # appears only as the other languages' field-less pending copies and would vote to {} —
    # silently blanking its art and its fanmade/author credit in this committed file, for every
    # viewer language at once. So keep the previous record when this run can prove nothing about
    # a card, and keep any card no grimoire in this run mentioned at all. A full rebuild is
    # unaffected: every card's native language is present and votes, so `shared` is never empty.
    prior = {}
    if os.path.exists(REGISTRY):
        try:
            prior = json.load(open(REGISTRY, encoding='utf-8')).get('cards', {})
        except (OSError, ValueError):
            prior = {}

    # The languages that carry the viewer but were NOT rebuilt this run still have a say. Their
    # copies are slimmed, so they cannot vote with their own values; the committed record is what
    # they voted for last time, so it votes once for each of them. Without this, `ingest.py es`
    # let Spanish outvote the other three alone: the four Carcosa refractions took the Spanish
    # book's file for the campaign mark (fc-1-fad9e2ec) instead of the one en/de/it share. A full
    # rebuild has no such language, so the vote is exactly what it always was.
    # Only for a value a language can disagree on, though — one read from its own book (a chapter-1
    # refraction's campaign mark comes from each FAQ's icon table). A value the card registry
    # (assets/ub/index.json) gives is the same in every language by construction, so the rebuilt
    # language's is simply the current one: a new illustrator or symbol must win from any rebuild.
    import glob
    import ultimatums
    try:
        art_reg = ultimatums._registry()
    except langpack.PackError:
        art_reg = {}
    rest = 0
    for path in glob.glob(os.path.join(langpack.DATA_DIR, 'grimoire_*.json')):
        code = os.path.basename(path)[len('grimoire_'):-len('.json')]
        if code in loaded:
            continue
        with open(path, encoding='utf-8') as f:
            if '"kind": "ultimatums"' in f.read():
                rest += 1

    cards, lifted = {}, 0
    for slug, pairs in seen.items():
        shared = {}
        pr = prior.get(slug) or {}
        for key in SHARED:
            votes = collections.Counter()
            for code, rec in pairs:
                v = rec.get(key)
                if v not in (None, ''):
                    votes[json.dumps(v, ensure_ascii=False, sort_keys=True)] += 1
            if not votes:
                continue
            was = (json.dumps(pr[key], ensure_ascii=False, sort_keys=True)
                   if rest and pr.get(key) not in (None, '')
                   and (art_reg.get(slug) or {}).get(key) in (None, '') else None)
            if was is not None:
                votes[was] += rest
            top = max(votes.values())
            best = [v for v, n in votes.items() if n == top]
            if was in best:                       # a tie keeps what is committed
                shared[key] = json.loads(was)
                continue
            shared[key] = json.loads(best[0]) if len(best) == 1 else json.loads(
                next(json.dumps(rec.get(key), ensure_ascii=False, sort_keys=True)
                     for code, rec in pairs if rec.get(key) not in (None, '')))
        # A field this run proved NOTHING about (no language rebuilt here carries it inline) keeps
        # its previously committed value rather than vanishing. The prime case is `chapter`:
        # ub_cap1 only persists its 'both'/'cap2' tags to a grimoire when it ALSO re-adds chapter-1
        # refractions (its `if added:` write), so a rebuild where it adds none leaves a freshly
        # assembled grimoire with the other SHARED fields but no `chapter` — and the coarse
        # `shared or prior` below only rescued a card whose shared was ENTIRELY empty, so chapter:both
        # was silently dropped from ub.json. Fill from prior field by field to reproduce it.
        pr = prior.get(slug) or {}
        for key in SHARED:
            if key not in shared and pr.get(key) not in (None, ''):
                shared[key] = pr[key]
        cards[slug] = shared or prior.get(slug, shared)
    for slug, rec in prior.items():
        cards.setdefault(slug, rec)
    # Keep the committed file's card order; new cards go after it. `seen` follows the first
    # language that carries the viewer, and each grimoire lists its cards in its own alphabet,
    # so the same cards came out reshuffled depending on which languages a run rebuilt. The
    # viewer orders from each grimoire, never from here, so the reshuffle was diff noise only.
    cards = dict([(s, cards[s]) for s in prior if s in cards]
                 + [(s, r) for s, r in cards.items() if s not in prior])

    with open(REGISTRY, 'w', encoding='utf-8') as f:
        json.dump({'cards': cards}, f, ensure_ascii=False)

    for code, data in loaded.items():
        ub = _ub_of(data)
        for bucket in BUCKETS:
            for rec in ub.get(bucket, []):
                for key in SHARED:
                    if key in rec:
                        del rec[key]
                        lifted += 1
        with open(_grim_path(code), 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)

    filled = sum(1 for slug in cards
                 for key in ('set', 'collection')
                 if cards[slug].get(key)
                 and any(r.get(key) in (None, '') for _c, r in seen.get(slug, [])))
    say(f'  ub registry -> data/ub.json: {len(cards)} card(s) written once, '
        f'{lifted} duplicated field(s) removed from the languages'
        + (f'; {filled} symbol(s) a language was missing now come from the shared record'
           if filled else ''))
    return len(cards), lifted


def main():
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    build()


if __name__ == '__main__':
    main()
