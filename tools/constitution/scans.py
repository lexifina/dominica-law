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
}


def git(*a, env=None):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, check=True, env=env).stdout


def files_of(name):
    ins = INSTRUMENTS[name]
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
        del out[f]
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
        print(f'{name}: {len(files) - len(bad)}/{len(files)} files equal the transcription', *bad[:5])
        sys.exit(1 if bad else 0)
    out.mkdir(parents=True, exist_ok=True)
    for k, v in files.items():
        (out / k).write_text(v, encoding='utf-8', newline='\n')
    for k in INSTRUMENTS[name].get('delete', []):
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
        git('add', '-A', '--sparse', ins['dir'], 'tools/constitution/scans.py', f'tools/constitution/scans/{ins.get("base", name)}.txt')
        msg = (f'{ins["subject"]}\n\n{ins["body"]}\n\nIn-force: {day}\nSource: {ins["source"]}\nKind: {ins["kind"]}\n')
        git('-c', 'user.name=Lexifina', '-c', f'user.email={email}', 'commit', '-q', '-m', msg, env=env)
        print(git('log', '-1', '--format=%H').strip())


if __name__ == '__main__':
    main()
