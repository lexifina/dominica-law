"""Recreate the texts this repository holds from official page scans (no text layer), and commit them.

Run from the repository root, with standard-library Python 3.10 or later:

    python tools/constitution/scans.py NAME              # write NAME's files from its transcription
    python tools/constitution/scans.py NAME --check      # compare the files with the transcription
    python tools/constitution/scans.py NAME --commit     # write them and commit them on HEAD
    python tools/constitution/scans.py --list            # the instruments below

NAMEs are committed in the order listed (a later entry with 'base' re-uses an earlier transcription and applies its
'edits' and 'delete' to it: the amendments in force on its day).

What it does:

1. Reads tools/constitution/scans/NAME.txt, the proof-read transcription of the official scan named in
   INSTRUMENTS[NAME]['source'] (sha256 there). A line "@@ FILE" starts the file FILE of the instrument's folder;
   the lines after it, up to the next "@@" line, are that file's text. The transcription was made by reading the
   scan twice with Tesseract 5 (English model; 4x and 300 dpi renderings, page segmentation 4 and 3) and checking
   every line on which the two readings disagree, and every line that stops short of the right margin, against the
   page image. Running heads, page numbers, printers' signature marks, footnote letters, marginal references to
   other Acts and line-end hyphens are dropped; each marginal note is set as the line under "# Section N"; a
   cross-heading as "## ..."; table rows as "a | b | c"; spelling and slips are the scan's. In the 1978 scan commas
   and semicolons print like full stops and colons; a "." followed by a lower-case word is read as "," and a ":"
   ending a list item before "and"/"or" or another item as ";".
2. Writes those files into INSTRUMENTS[NAME]['dir'] (LF endings). README.md in that folder is written by hand.
3. --commit: one commit of the folder and this tool, authored by INSTRUMENTS[NAME]['author'] at an address that
   cannot exist, dated noon local time on the in-force day (before 1970: 1970-01-01 12:00 UTC, the true date in the
   In-force trailer); committer Lexifina, dated now and never before HEAD's committer date; trailers In-force,
   Source, Kind.
"""
import datetime as dt
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent / 'scans'

INSTRUMENTS = {
    '1889-interpretation-act': {
        'dir': 'foreign/united-kingdom/1889-interpretation-act',
        'title': 'Interpretation Act 1889 (52 & 53 Vict. c. 63)',
        'author': 'Parliament of the United Kingdom', 'email': 'ukpga-vict-52-53-63@legislation-gov-uk.invalid',
        'in_force': '1890-01-01', 'tz': '+00:00', 'kind': 'reference',
        'sha256': '8733bc5006c790ecc88d8cea601958dbd34e5fc341767d278b4307fcb4fbb05f',
        'source': 'https://www.legislation.gov.uk/ukpga/Vict/52-53/63/pdfs/ukpga_18890063_en.pdf',
        'subject': 'Foreign: Interpretation Act 1889 (reference text, as enacted)',
        'body': 'The Constitution applies it to its own interpretation (section 121(14)).',
    },
    '1967-west-indies-associated-states-supreme-court-order': {
        'dir': 'foreign/united-kingdom/1967-west-indies-associated-states-supreme-court-order',
        'title': 'The West Indies Associated States Supreme Court Order 1967 (S.I. 1967 No. 223)',
        'author': 'Privy Council of the United Kingdom', 'email': 'uksi-1967-223@legislation-gov-uk.invalid',
        'in_force': '1967-02-27', 'tz': '+00:00', 'kind': 'reference',
        'sha256': '6e2212f6c9b485c19dd4e9759e7706602c038a77c056cfe8406f7e518919da38',
        'source': 'https://www.legislation.gov.uk/uksi/1967/223/pdfs/uksi_19670223_en.pdf',
        'subject': 'Foreign: West Indies Associated States Supreme Court Order 1967 (reference text, as made)',
        'body': 'The Constitution names it as the Supreme Court Order (sections 42, 107, 121(3) and Schedule 1).',
    },
    '1978-order-schedule-02': {
        'dir': 'constitution/order-schedule-02',
        'title': 'Schedule 2 to the Commonwealth of Dominica Constitution Order 1978 (transitional provisions)',
        'author': 'Commonwealth of Dominica Constitution Order 1978', 'email': 'si-1978-1027@legislation-gov-uk.invalid',
        'in_force': '1978-11-03', 'tz': '-04:00', 'kind': 'constitution',
        'sha256': '5622b5b821e6750d94b322e9210f344f3c0fb0040820edc01d14f1c92cf725fb',
        'source': 'https://www.legislation.gov.uk/uksi/1978/1027/pdfs/uksi_19781027_en.pdf',
        'edits': [('paragraph-03.md', 'any other member of the House of Assembly', 'any other member of the House')],
        'subject': 'Constitution Order 1978, Schedule 2 (transitional provisions), as in force 1978-11-03',
        'body': ('Schedule 2 to S.I. 1978 No. 1027 (pages 81 to 85 of the scan), with the correction made by the Commonwealth\n'
                 'of Dominica Constitution (Amendment) Order 1978 (S.I. 1978 No. 1521), Schedule Part II, in force the same day:\n'
                 'paragraph 3(9) "of Assembly" deleted.'),
    },
    '2015-order-schedule-02': {
        'base': '1978-order-schedule-02',
        'dir': 'constitution/order-schedule-02',
        'title': 'Schedule 2 to the Commonwealth of Dominica Constitution Order 1978, as amended by Act 4 of 2014',
        'author': 'Act 4 of 2014', 'email': 'act-2014-4@dominica.gov.dm.invalid',
        'in_force': '2015-03-06', 'tz': '-04:00', 'kind': 'amendment',
        'source': 'https://dominica.gov.dm/laws/2014/Constitution%20of%20Dominica%20(Amendment)%20Act.pdf',
        'edits': [('paragraph-03.md', 'any other member of the House of Assembly', 'any other member of the House')],
        'delete': ['paragraph-09.md', 'paragraph-10.md'],
        'subject': 'Constitution Order 1978, Schedule 2: paragraphs 9 and 10 deleted by Act 4 of 2014, 2015-03-06',
        'body': ('Section 11 of the Constitution of Dominica (Amendment) Act 2014 deletes paragraphs 9 (Appeals Order) and 10\n'
                 '(Judicial Committee); in force on the day appointed by S.R.O. 4 of 2015 (see constitution/README.md).'),
    },
    '1978-constitution': {
        'dir': 'constitution',
        'title': 'The Constitution of the Commonwealth of Dominica (Schedule 1 to the Commonwealth of Dominica Constitution Order 1978)',
        'author': 'Commonwealth of Dominica Constitution Order 1978', 'email': 'si-1978-1027@legislation-gov-uk.invalid',
        'in_force': '1978-11-03', 'tz': '-04:00', 'kind': 'constitution',
        'sha256': '5622b5b821e6750d94b322e9210f344f3c0fb0040820edc01d14f1c92cf725fb',
        'source': 'https://www.legislation.gov.uk/uksi/1978/1027/pdfs/uksi_19781027_en.pdf',
        'corrections': 'https://www.legislation.gov.uk/uksi/1978/1521/pdfs/uksi_19781521_en.pdf',
        # S.I. 1978 No. 1521 (in operation 3 November 1978), Schedule Part I: the textual corrections, in its order.
        'edits': [
                  ('section-007.md', 'belongs to that Government', 'belongs to the Government'),
                  ('section-012.md', 'House of Assembly', 'House'),
                  ('section-017.md', 'House of Assembly', 'House'),
                  ('section-021.md', 'nor engage', 'or if he is engaged'),
                  ('section-042.md', 'passed by the House of Assembly unless', 'passed by the House unless'),
                  ('section-042.md', 'the bill in the House of Assembly and', 'the bill in the House and'),
                  ('section-042.md', 'in that House', 'in the House'),
                  ('section-042.md', '(or any office or', '(or any officer or'),
                  ('section-056.md', 'Government of Dominica', 'Government'),
                  ('section-061.md', 'a elected member', 'an elected member'),
                  ('section-062.md', 'House of Assembly', 'House'),
                  ('section-063.md', 'Elections Officer);\n', 'Elections Officer); and\n'),
                  ('section-063.md', 'Board of Appeal); and\n(g) section 108 (which relates to the Parliamentary Commissioner).', 'Board of Appeal).'),
                  ('section-063.md', '89(7), and 108(7)', '89(7), 93(5), and 108(7)'),
                  ('section-066.md', 'subsection (4) of this section', 'subsection (5) of this section'),
                  ('section-073.md', 'Government of Dominica', 'Government'),
                  ('section-078.md', 'laid before the House of Assembly before', 'laid before the House before'),
                  ('section-078.md', 'approved by the House of Assembly, a bill', 'approved by the House, a bill'),
                  ('section-079.md', 'Government of Dominica', 'Government'),
                  ('section-083.md', 'after the House of Assembly first meets', 'after the House first meets'),
                  ('section-083.md', 'before the House of Assembly in accordance', 'before the House in accordance'),
                  ('section-083.md', 'Speaker of the House', 'Speaker'),
                  ('section-084.md', 'Government of Dominica', 'Government'),
                  ('section-087.md', 'to act as in that office', 'to act as Officer'),
                  ('section-094.md', 'Government of Dominica', 'Government'),
                  ('section-109.md', 'Commissioner and staff.', 'Commissioner.'),
                  ('section-119.md', 'or temporary Minister established in accordance with section 59(3) or 62(2) of this Constitution', 'established under this Constitution'),
                  ('section-120.md', 'Minister or temporary Minister', 'Minister'),
                  ('section-121.md', 'Deputy Speaker of the House of Assembly', 'Deputy Speaker'),
                  ('section-121.md', 'class of public office on', 'class of public officer on')
        ],
        'delete': ['section-106a.md'],
        'subject': 'The Constitution of the Commonwealth of Dominica: original text, as in force 1978-11-03',
        'body': ('Schedule 1 to the Commonwealth of Dominica Constitution Order 1978 (S.I. 1978 No. 1027), pages 2919 to 2992\n'
                 '(scan pages 7 to 80), with the textual corrections made by the Commonwealth of Dominica Constitution\n'
                 '(Amendment) Order 1978 (S.I. 1978 No. 1521, Schedule Part I), in operation the same day: sections 7(2)(c),\n'
                 '12(3)(b), 17(4)(b), 21(2), 42(2), (3)(a) and (4)(b), 56(9), 61, 62(2), 63(1) and (3)(d), 66(4)(d), 73(1)(d),\n'
                 '78(1) and (2), 79, 83(4) and (5), 84(13), 87(2), 94(6), 109 (marginal note), 119(3), 120(1), 121(2)(a) and\n'
                 '121(9). Read from the scan (no text layer) twice and checked against the page image where the readings differ;\n'
                 'spelling as printed ("diciplinary", "pararaph", "commencment"). The arrangement of sections and the\n'
                 'footnotes are not reproduced. Sections 5, 50, 58, 63 and 97, which the later text holds inside the files of the\n'
                 'sections before them, have their own files here; section-106a.md (inserted in 2015) is removed.\n'
                 'The texts as in force from 1991 and 2015 follow in the next two commits.'),
    },
    '1991-constitution-revised-laws': {
        'restore': 'f16b9043ae658edd59d88792efaa002c43038895',
        'dir': 'constitution',
        'title': 'The Constitution of the Commonwealth of Dominica: Revised Laws text, as amended to 1984',
        'author': 'Revised Laws of Dominica 1990', 'email': 'revised-laws-1990@dominica.gov.dm.invalid',
        'in_force': '1991-01-01', 'tz': '-04:00', 'kind': 'publisher',
        'source': 'https://www.wipo.int/wipolex/en/text/492279',
        'subject': 'The Constitution of the Commonwealth of Dominica: Revised Laws text, as amended to 1984 (text as held)',
        'body': ('Restores the text exactly as recorded in f16b9043ae65 (the Revised Laws of Dominica 1990 text, pages\n'
                 'L.R.O. 1/1991, as WIPO Lex serves it), after the 1978 version.'),
        'extra': 'In-force-basis: placeholder: 1 January 1991, the date of the Revised Laws pages (L.R.O. 1/1991); the text is as amended to 1984\n',
    },
    '2015-constitution-act-4-of-2014': {
        'restore': 'a241af9e5aab3f46b03e27b033eeecca42de0e67',
        'dir': 'constitution',
        'title': 'The Constitution of the Commonwealth of Dominica, as amended by Act 4 of 2014',
        'author': 'Act 4 of 2014', 'email': 'act-2014-4@dominica.gov.dm.invalid',
        'in_force': '2015-03-06', 'tz': '-04:00', 'kind': 'constitution',
        'source': 'https://dominica.gov.dm/laws/2014/Constitution%20of%20Dominica%20(Amendment)%20Act.pdf',
        'subject': 'The Constitution of the Commonwealth of Dominica: as amended by Act 4 of 2014, 2015-03-06 (text as held)',
        'body': ('Restores the text exactly as recorded in a241af9e5aab (rebuilt by tools/constitution/append.py), after the\n'
                 '1978 version: the text in force today.'),
        'extra': 'In-force-basis: the day appointed under the Act\'s section 1(3) by S.R.O. 4 of 2015 (see constitution/README.md)\n',
    },
}


def git(*a, env=None):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, check=True, env=env).stdout


def restored(name):
    """The top-level .md files of INSTRUMENTS[name]['dir'] (README.md aside) as recorded in commit 'restore'."""
    ins = INSTRUMENTS[name]
    names = [n for n in git('ls-tree', '--name-only', f"{ins['restore']}:{ins['dir']}").split()
             if n.endswith('.md') and n != 'README.md']
    blob = lambda n: subprocess.run(['git', 'cat-file', 'blob', f"{ins['restore']}:{ins['dir']}/{n}"], cwd=ROOT,
                                    capture_output=True, check=True).stdout.decode('utf-8')
    return {n: blob(n) for n in names}


def to_delete(name, files):
    ins = INSTRUMENTS[name]
    if 'restore' not in ins:
        return list(ins.get('delete', []))
    held = [p.name for p in (ROOT / ins['dir']).glob('*.md') if p.name != 'README.md']
    return sorted(set(held) - set(files))


def files_of(name):
    ins = INSTRUMENTS[name]
    if 'restore' in ins:
        return restored(name)
    files, cur = {}, None
    for line in (HERE / f'{ins.get("base", name)}.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('@@ '):
            cur = line[3:].strip()
            files[cur] = []
        elif cur is not None:
            files[cur].append(line)
    out = {k.split('/')[-1]: '\n'.join(v).strip('\n') + '\n' for k, v in files.items()}
    for f, old, new in ins.get('edits', []):
        assert out[f].count(old) == 1, (f, old)
        out[f] = out[f].replace(old, new)
    for f in ins.get('delete', []):
        out.pop(f, None)
    return out


def main():
    args = sys.argv[1:]
    if '--list' in args or not args:
        for k, v in INSTRUMENTS.items():
            print(k, '->', v['dir'])
        return
    name = args[0]
    ins = INSTRUMENTS[name]
    out = ROOT / ins['dir']
    files = files_of(name)
    if '--check' in args:
        bad = [k for k, v in files.items() if not (out / k).exists() or (out / k).read_text(encoding='utf-8') != v]
        bad += [k for k in to_delete(name, files) if (out / k).exists()]
        print(f'{name}: {len(files) - len(bad)}/{len(files)} files equal the transcription', *bad[:5])
        sys.exit(1 if bad else 0)
    out.mkdir(parents=True, exist_ok=True)
    for k, v in files.items():
        (out / k).write_text(v, encoding='utf-8', newline='\n')
    for k in to_delete(name, files):
        if (out / k).exists():
            (out / k).unlink()
    print(f'{name}: {len(files)} files written to {ins["dir"]}')
    if '--commit' in args:
        floor = int(git('log', '-1', '--format=%ct', 'HEAD').strip())
        now = max(int(dt.datetime.now(dt.timezone.utc).timestamp()), floor)
        day = ins['in_force']
        date = f'{day}T12:00:00{ins["tz"]}' if day >= '1970-01-01' else '1970-01-01T12:00:00+00:00'
        email = 'dominica-law@lexifina.com'
        env = dict(os.environ, GIT_AUTHOR_NAME=ins['author'], GIT_AUTHOR_EMAIL=ins['email'], GIT_AUTHOR_DATE=date,
                   GIT_COMMITTER_NAME='Lexifina', GIT_COMMITTER_EMAIL=email, GIT_COMMITTER_DATE=f'{now} +0000')
        txt = f'tools/constitution/scans/{ins.get("base", name)}.txt'
        git('add', '-A', '--sparse', ins['dir'], 'tools/constitution/scans.py', *([txt] if (ROOT / txt).exists() else []))
        msg = (f'{ins["subject"]}\n\n{ins["body"]}\n\nIn-force: {day}\nSource: {ins["source"]}\nKind: {ins["kind"]}\n{ins.get("extra", "")}')
        git('-c', 'user.name=Lexifina', '-c', f'user.email={email}', 'commit', '-q', '-m', msg, env=env)
        print(git('log', '-1', '--format=%H').strip())


if __name__ == '__main__':
    main()
