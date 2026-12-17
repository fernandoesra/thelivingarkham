# -*- coding: utf-8 -*-
"""Apply the curated text corrections (tools/text_fixes.json) to the built data.

The parser is deliberately faithful: it copies the book's words, and it does not guess. That
leaves two kinds of blemish a content audit turns up, and this is where each is answered, once,
visibly, instead of being hidden inside the parser:

  * extraction — the PDF says the right thing but its text layer breaks it, typically a word split
    across a line break ("carta de Ju-\\ngador" -> "carta de Ju gador") or a hyphen lost at one;
  * source — the official PDF itself carries a typo ("el mazo de u jugador"). We correct it rather
    than teach it, and the rule records that we are knowingly diverging from the printed text.

A third kind, `seticonFixes`, swaps a product SYMBOL the official PDF misprints in a card
reference ("Fate of the Vale (v.III) (<symbol> 159)" carrying another product's mark).

Every rule must match at least once, or the build says so: a rule that stops matching means the
source was reprinted and the correction is now either wrong or unnecessary.

Also strips the icon font's private-use glyphs out of the PLAIN `title` strings. Those titles are
what the search index and every fallback read; the rich `titleRuns` carry the real icon runs, so
the glyph in the plain copy is a tofu box that only ever leaks into search.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIXES = os.path.join(HERE, 'text_fixes.json')
_PUA = re.compile(r'[-]')


def _raw():
    if not os.path.exists(FIXES):
        return {}
    with open(FIXES, encoding='utf-8') as f:
        return json.load(f)


def load():
    """The per-language find/replace rules (the other keys are config, not rules)."""
    return {k: v for k, v in _raw().items()
            if not k.startswith('_') and k not in ('dropDuplicateLead', 'seticonFixes')}


def _seticon_rules(lang):
    """Product symbols the official PDF misprints in a "<card> (<symbol> <number>)" reference."""
    return (_raw().get('seticonFixes') or {}).get(lang, [])


def _mark_key(r):
    return 'seticon ' + r['card'] + ' ' + r['from']


def _fix_marks(runs, rules, hits):
    """Swap a misprinted product symbol for the card's own. A rule fires only on the exact mark it
    names, right after the card's printed name and right before the printed number, so the same
    mark used correctly anywhere else is never touched. A rule with 'numTo' also corrects the
    printed NUMBER beside that mark (the mark may be right and only the number wrong: then 'from'
    and 'to' are the same mark). Done here and not as a find/replace, because the number sits in a
    run of its own (" 262) ") that another reference can share word for word."""
    for i, r in enumerate(runs or []):
        if r.get('kind') != 'seticon':
            continue
        # the number may sit one run further on, behind a run holding only the space after the mark
        nxt = ''.join(x.get('t') or '' for x in runs[i + 1:i + 3] if x.get('kind') != 'seticon')
        before = ''.join(x.get('t') or '' for x in runs[max(0, i - 3):i])
        for k, rule in enumerate(rules):
            if (r.get('fp') == rule['from'] and re.match(r'\s*' + re.escape(rule['num']) + r'\b', nxt)
                    and rule['ref'] in before[-(len(rule['ref']) + 8):]):
                r['fp'] = rule['to']
                r['pn'] = rule['pn']
                if rule.get('numTo'):
                    num = re.compile(r'\b' + re.escape(rule['num']) + r'\b')
                    for x in runs[i + 1:i + 3]:
                        if x.get('kind') != 'seticon' and num.search(x.get('t') or ''):
                            x['t'] = num.sub(rule['numTo'], x['t'], count=1)
                            break
                hits[k] += 1
                break


def _dup_leads(lang):
    return (_raw().get('dropDuplicateLead') or {}).get(lang, [])


def _drop_dup_lead(blocks, words):
    """Drop a bold lead run that merely repeats the word starting the text after it.

    The parser folds a bold sub-heading into the paragraph beneath it, so the word renders
    twice ("Errata Errata will be added…"). Only fires when the repeat is real."""
    n = 0
    for b in blocks or []:
        runs = b.get('runs') or []
        if len(runs) < 2:
            continue
        first = runs[0]
        if first.get('kind') != 'text' or not first.get('bold'):
            continue
        w = (first.get('t') or '').strip()
        if w not in words:
            continue
        rest = ''.join(r.get('t', '') for r in runs[1:] if r.get('kind') == 'text').lstrip()
        if rest.startswith(w):
            b['runs'] = runs[1:]
            n += 1
    return n


def _strip_pua(s):
    """Drop private-use icon glyphs from a plain title and tidy the space they leave."""
    if not s or not _PUA.search(s):
        return s
    return re.sub(r'[ \t]{2,}', ' ', _PUA.sub('', s)).strip()


# Hits accumulate across calls: apply() runs once per CORPUS (the Grimoire, then the FAQ), and a
# correction naturally belongs to only one of them — so "matched nothing" is only meaningful once
# every corpus has been through. report_unused() is what says it, at the end of the build.
_SEEN = {}


def report_unused(quiet=False):
    """Warn about corrections that matched nothing anywhere — a stale rule, or a reprinted source."""
    seen_langs = {lang for (lang, _find) in _SEEN}      # only languages this build touched
    stale = [(lang, r['find']) for (lang, rules) in load().items() if lang in seen_langs
             for r in rules if not _SEEN.get((lang, r['find']))]
    stale += [(lang, _mark_key(r)) for (lang, rules) in (_raw().get('seticonFixes') or {}).items()
              if not lang.startswith('_') and lang in seen_langs
              for r in rules if not _SEEN.get((lang, _mark_key(r)))]
    if stale and not quiet:
        print(f'  [warn] {len(stale)} correction(s) in tools/text_fixes.json matched nothing — the '
              f'source may have been reprinted, so the fix is now wrong or unnecessary:', file=sys.stderr)
        for lang, find in stale:
            print(f'         {lang}: {find!r}', file=sys.stderr)
    return stale


def apply(sections, lang, quiet=False):
    """Rewrite text in place. Returns (replacements, pua_stripped)."""
    rules = load().get(lang, [])
    hits = [0] * len(rules)
    pua = [0]
    marks = _seticon_rules(lang)
    mhits = [0] * len(marks)

    def fix(s):
        for i, r in enumerate(rules):
            if r['find'] in s:
                hits[i] += s.count(r['find'])
                s = s.replace(r['find'], r['replace'])
        return s

    def fix_runs(runs):
        for r in runs or []:
            if 't' in r and isinstance(r['t'], str):
                r['t'] = fix(r['t'])
        if marks:
            _fix_marks(runs, marks, mhits)

    def fix_blocks(blocks):
        for b in blocks or []:
            fix_runs(b.get('runs'))

    def fix_title(e):
        if isinstance(e.get('title'), str):
            t = _strip_pua(e['title'])
            if t != e['title']:
                pua[0] += 1
            e['title'] = fix(t)

    words = _dup_leads(lang)
    dropped = [0]
    for s in sections:
        fix_title(s)
        fix_blocks(s.get('intro'))
        dropped[0] += _drop_dup_lead(s.get('intro'), words)
        for e in s.get('entries', []):
            fix_title(e)
            fix_runs(e.get('titleRuns'))
            fix_blocks(e.get('blocks'))
            dropped[0] += _drop_dup_lead(e.get('blocks'), words)
        # the ultimatums viewer keeps its cards beside the entries
        ub = s.get('ub') or {}
        for bucket in ('ultimatums', 'boons', 'refractions'):
            for it in ub.get(bucket, []):
                if isinstance(it.get('name'), str):
                    it['name'] = fix(it['name'])
                fix_runs(it.get('subtitle'))
                fix_blocks(it.get('blocks'))
        # icon tables and anatomy keys carry prose too — headings included, which is where
        # the Italian edition misprints its starter-deck table's name
        for g in s.get('groups', []) or []:
            if isinstance(g.get('title'), str):
                g['title'] = fix(g['title'])
            for it in g.get('items', []) or []:
                if isinstance(it.get('name'), str):
                    it['name'] = fix(it['name'])
        for k in s.get('keys', []) or []:
            for it in k.get('items', []) or []:
                fix_runs(it.get('desc'))

    for i, r in enumerate(rules):
        key = (lang, r['find'])
        _SEEN[key] = _SEEN.get(key, 0) + hits[i]
    for i, r in enumerate(marks):
        key = (lang, _mark_key(r))
        _SEEN[key] = _SEEN.get(key, 0) + mhits[i]
    total = sum(hits)
    if not quiet:
        print(f'  text fixes {lang}: {total} replacement(s)'
              + (f', {sum(mhits)} misprinted symbol(s)' if sum(mhits) else '')
              + (f', {pua[0]} title(s) de-glyphed' if pua[0] else '')
              + (f', {dropped[0]} duplicated lead(s) dropped' if dropped[0] else ''))
    return total, pua[0]


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    for lang, rules in sorted(load().items()):
        print(f'{lang}: {len(rules)} correction(s)')
        for r in rules:
            print(f'  [{r.get("kind","?"):10}] {r["find"]!r} -> {r["replace"]!r}   ({r.get("note","")})')
    for lang, rules in sorted((_raw().get('seticonFixes') or {}).items()):
        if lang.startswith('_'):
            continue
        print(f'{lang}: {len(rules)} misprinted symbol(s)')
        for r in rules:
            print(f'  [{r.get("kind","?"):10}] {r["ref"]} ({r["from"]} {r["num"]}) -> {r["to"]}   card {r["card"]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
