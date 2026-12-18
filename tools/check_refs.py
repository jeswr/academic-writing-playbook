#!/usr/bin/env python3
"""Deterministic reference checks for a playbook-layout paper.md.

Runs on every build. Exit status 1 if any hard check fails.

Hard checks
  H1 every citation [n] in the text has a reference entry, and every entry is cited;
  H2 references are numbered 1..N without gaps or duplicates;
  H3 every DOI resolves in Crossref (or DataCite via doi.org) and its title, first-author
     surname and year match the entry (title similarity >= 0.85 after normalising);
  H4 entries without a DOI are found in Crossref or OpenAlex by title (similarity >= 0.85) with a matching
     year, unless the entry is a web resource (a URL and no venue), which goes to H5;
  H5 every URL in the references and the text answers with HTTP status < 400.
Soft checks (reported, never fail the build)
  S3 URLs the build machine's network policy cannot reach are listed, not failed;
  S1 citations first appear in numeric order (splncs04 style);
  S2 an entry carries both a DOI and an arXiv id (prefer the published version).

Usage: check_refs.py paper.md [--json report.json] [--offline] [--exceptions ref-exceptions.json]
Entries that no registry holds (CEUR papers without DOIs, technical reports) are accepted only
through a ref-exceptions.json (beside the paper, or --exceptions PATH): each item names the title, the reason, and how and when a person
or a lookup verified it. An exception never hides an H1, H2 or H5 failure.
Results are cached in .refcache.json beside the paper so repeated builds are fast and
reproducible; delete the cache to re-query.
"""
import json, re, sys, os, time, difflib, unicodedata, urllib.request, urllib.parse, urllib.error

UA = 'paper-reference-check/1.0 (deterministic build check)'

def norm(s):
    s = (s or '').replace('\u2019', "'").replace('\u2018', "'")
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()

def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()

class Net:
    def __init__(self, cache_path, offline=False):
        self.path, self.offline = cache_path, offline
        self.c = json.load(open(cache_path)) if os.path.exists(cache_path) else {}
    def save(self):
        json.dump(self.c, open(self.path, 'w'), indent=1, sort_keys=True)
    def get(self, url, kind='json', method='GET'):
        key = method + ' ' + url
        if key in self.c:
            return self.c[key]
        if self.offline:
            return {'error': 'offline'}
        req = urllib.request.Request(url, method=method, headers={'User-Agent': UA, 'Accept': 'application/json' if kind == 'json' else '*/*'})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=25) as r:
                    body = r.read() if kind == 'json' else b''
                    out = {'status': r.status, 'json': json.loads(body) if kind == 'json' else None}
                    break
            except urllib.error.HTTPError as e:
                out = {'status': e.code, 'json': None}
                if e.code in (429, 502, 503):
                    time.sleep(2 * (attempt + 1)); continue
                break
            except Exception as e:  # network
                out = {'error': str(e)[:200]}
                time.sleep(1)
        if 'status' in out:
            self.c[key] = out
        return out

def parse(md):
    body, _, refs = md.partition('\n## References')
    entries = {}
    for line in refs.splitlines():
        m = re.match(r'^\s*\[(\d+)\]\s*(.+)$', line)
        if m:
            n = int(m.group(1))
            entries.setdefault(n, []).append(m.group(2).strip())
    body_nc = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    cites = []
    for m in re.finditer(r'\[(\d+(?:\s*[,–-]\s*\d+)*)\](?!\()', body_nc):
        for part in re.split(r'\s*,\s*', m.group(1)):
            if re.search(r'[–-]', part):
                a, b = re.split(r'\s*[–-]\s*', part)
                cites += list(range(int(a), int(b) + 1))
            else:
                cites.append(int(part))
    urls = re.findall(r'https?://[^\s)\]>"]+', md)
    urls = [u.rstrip('.,;`*') for u in urls]
    urls = [u for u in urls if not re.match(r'https?://(localhost|127\.0\.0\.1)', u) and not re.search(r'/ns/|#$', u)]
    return entries, cites, sorted(set(urls)), body_nc

def fields(text):
    doi = re.search(r'(?:doi\.org/|doi:\s*)(10\.\d{4,9}/[^\s,;]+)', text, re.I)
    doi = doi.group(1).rstrip('.') if doi else None
    arxiv = re.search(r'arxiv(?:\.org/abs/|:)\s*(\d{4}\.\d{4,5})', text, re.I)
    year = re.findall(r'\((\d{4})\)|\b(19\d\d|20\d\d)\b', text)
    years = [int(a or b) for a, b in year]
    first = re.match(r'\s*([^,:]+?)(?:,|:)', text)
    surname = first.group(1).split()[-1] if first else ''
    # title: text after "Authors:" up to the next ". "
    t = re.search(r':\s*(.+?)\.\s', text + ' ')
    title = t.group(1) if t else text
    return doi, arxiv.group(1) if arxiv else None, years, surname, title

def main():
    args = sys.argv[1:]
    path = args[0]
    offline = '--offline' in args
    jout = args[args.index('--json') + 1] if '--json' in args else None
    md = open(path).read()
    net = Net(os.path.join(os.path.dirname(os.path.abspath(path)), '.refcache.json'), offline)
    entries, cites, urls, body = parse(md)
    fails, warns, rows = [], [], []

    nums = sorted(entries)
    dup = [n for n, v in entries.items() if len(v) > 1]
    if dup: fails.append(f'H2 duplicate reference numbers: {dup}')
    if nums and nums != list(range(1, nums[-1] + 1)):
        fails.append(f'H2 reference numbers not 1..N: missing {sorted(set(range(1, nums[-1] + 1)) - set(nums))}')
    undefined = sorted(set(cites) - set(entries))
    uncited = sorted(set(entries) - set(cites))
    if undefined: fails.append(f'H1 cited but not defined: {undefined}')
    if uncited: fails.append(f'H1 defined but never cited: {uncited}')
    order, seen = [], set()
    for c in cites:
        if c not in seen: seen.add(c); order.append(c)
    if order != sorted(order): warns.append('S1 first citations are not in numeric order')

    # Exceptions: --exceptions PATH, else ref-exceptions.json beside the paper, else beside this script.
    exc_path = next((args[i + 1] for i, a in enumerate(args[:-1]) if a == '--exceptions'), None)
    if not exc_path:
        beside_paper = os.path.join(os.path.dirname(os.path.abspath(path)), 'ref-exceptions.json')
        exc_path = beside_paper if os.path.exists(beside_paper) else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ref-exceptions.json')
    exceptions = json.load(open(exc_path)) if os.path.exists(exc_path) else []
    for n in nums:
        text = entries[n][0]
        ex = next((e for e in exceptions if norm(e['title']) and norm(e['title']) in norm(text)), None)
        if ex:
            rows.append({'n': n, 'status': 'ok (exception)', 'notes': [ex['reason'] + ' | verified: ' + ex['verified']]})
            continue
        doi, arxiv, years, surname, title = fields(text)
        row = {'n': n, 'doi': doi, 'status': 'ok', 'notes': []}
        if doi and arxiv and not doi.lower().startswith('10.48550'):
            warns.append(f'S2 [{n}] has both a DOI and an arXiv id')
        if doi:
            r = net.get('https://api.crossref.org/works/' + urllib.parse.quote(doi))
            meta = (r.get('json') or {}).get('message') if r.get('status') == 200 else None
            if meta is None:
                r2 = net.get('https://api.datacite.org/dois/' + urllib.parse.quote(doi))
                d = (r2.get('json') or {}).get('data', {}).get('attributes') if r2.get('status') == 200 else None
                if d:
                    meta = {'title': [t.get('title', '') for t in d.get('titles', [])][:1],
                            'author': [{'family': c.get('familyName') or c.get('name', '')} for c in d.get('creators', [])],
                            'issued': {'date-parts': [[d.get('publicationYear')]]}}
            if meta is None:
                row['status'] = 'FAIL'; row['notes'].append(f'DOI {doi} does not resolve in Crossref or DataCite ({r.get("status") or r.get("error")})')
            else:
                mt = (meta.get('title') or [''])[0]
                s = max(sim(mt, title), sim(mt, text[:len(mt) + 80]) if mt else 0)
                fam = norm((meta.get('author') or [{}])[0].get('family', ''))
                yr = ((meta.get('issued') or {}).get('date-parts') or [[None]])[0][0]
                if s < 0.85: row['status'] = 'FAIL'; row['notes'].append(f'title mismatch ({s:.2f}): registry says "{mt[:90]}"')
                if fam and norm(surname) and fam.split()[-1] != norm(surname).split()[-1] and fam not in norm(text):
                    row['status'] = 'FAIL'; row['notes'].append(f'first author mismatch: registry says {fam}')
                if yr and years and yr not in years and (yr - 1) not in years and (yr + 1) not in years:
                    row['status'] = 'FAIL'; row['notes'].append(f'year mismatch: registry says {yr}')
                elif yr and years and yr not in years:
                    row['notes'].append(f'year off by one (registry {yr}; online-first vs issue date)')
        else:
            is_web = bool(re.search(r'https?://', text)) and not re.search(r'\bIn:|Proc\.|Journal|Conference|Lecture Notes|LNCS|vol\.|pp\.', text)
            if is_web:
                row['notes'].append('web resource: checked by URL (H5)')
            else:
                q = urllib.parse.quote(re.sub(r'[^\w\s-]', ' ', title)[:180])
                cands = []
                r = net.get(f'https://api.crossref.org/works?query.bibliographic={q}&rows=5&select=title,issued,DOI')
                for it in ((r.get('json') or {}).get('message') or {}).get('items') or []:
                    cands.append(((it.get('title') or [''])[0], ((it.get('issued') or {}).get('date-parts') or [[None]])[0][0], it.get('DOI'), 'Crossref'))
                r = net.get(f'https://api.openalex.org/works?search={q}&per_page=5&select=title,publication_year,doi')
                for it in (r.get('json') or {}).get('results') or []:
                    cands.append((it.get('title') or '', it.get('publication_year'), (it.get('doi') or '').replace('https://doi.org/', ''), 'OpenAlex'))
                best = max(cands, key=lambda c: sim(c[0], title), default=None)
                if not best or sim(best[0], title) < 0.85:
                    row['status'] = 'FAIL'; row['notes'].append('no DOI and not found in Crossref or OpenAlex by title: add a DOI or check the entry')
                else:
                    y = best[1]
                    if years and y and y not in years:
                        row['status'] = 'FAIL'; row['notes'].append(f'year mismatch with {best[3]} ({y})')
                    if best[2]: row['notes'].append(f'{best[3]} has DOI {best[2]}: consider adding it')
        if row['status'] == 'FAIL':
            fails.append(f'H3/H4 [{n}] ' + '; '.join(row['notes']))
        rows.append(row)

    skipped = []
    for u in urls:
        if u.startswith('https://doi.org/'):
            continue  # covered by H3
        r = net.get(u, kind='head', method='HEAD')
        st = r.get('status')
        if st is None or st >= 400:
            r = net.get(u, kind='head', method='GET'); st = r.get('status')
        if (st is None and 'agent proxy' in (r.get('error') or '')) or (st == 403 and u.startswith('https://github.com/')):
            skipped.append(u); continue
        if st is None or st >= 400:
            fails.append(f'H5 URL does not resolve ({st or r.get("error")}): {u}')
    if skipped:
        warns.append(f'S3 {len(skipped)} URL(s) not reachable from this build environment (network policy), not checked: ' + ', '.join(skipped))
    net.save()
    print(f'References: {len(nums)} entries, {len(set(cites))} cited numbers, {len(urls)} URLs')
    for w in warns: print('WARN', w)
    for f in fails: print('FAIL', f)
    print('PASS' if not fails else f'{len(fails)} failing check(s)')
    if jout:
        json.dump({'fails': fails, 'warns': warns, 'rows': rows}, open(jout, 'w'), indent=1)
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
