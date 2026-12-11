"""Recreate the current text of the Constitution of the Commonwealth of Dominica in constitution/ (one file per section).

Run from the repository root with standard-library Python 3.10 or later:

    python tools/constitution/current.py            # write constitution/*.md (README.md, notes.json and
                                                    # order-schedule-02/ are left alone)
    python tools/constitution/current.py --check    # compare constitution/*.md with the rebuilt text

What it does:

1. Starts from the original text as committed in 0b27957 (S.I. 1978 No. 1027, Schedule 1, with the corrections of
   S.I. 1978 No. 1521, read from the official scan): one file per section, sections 5, 50, 58, 63 and 97 included.
2. Restores two words that transcription lost at line starts (s. 8(9) "or", s. 32(4) "he"; on the 1978 scan).
3. Applies the amendments to 1984 in the words of the Revised Laws of Dominica 1990 (Chap. 1:01, pages L.R.O.
   1/1991, https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf): Act 22 of 1984 (s. 19(5) proviso replaced and
   s. 19(5A) inserted; s. 20(2) words inserted, s. 20(3) added, s. 20 marginal note) and Act 9 of 1983 (ss. 98 and
   99 replaced, s. 100(1) paragraphs replaced and s. 100(2) reference changed).
4. Applies Act 4 of 2014 (in force 6 March 2015) in the Act's own words as recorded in a241af9: "Caribbean Court of
   Justice" for "Judicial Committee" in ss. 16(4), 17(1), 72(5) and 104(2); s. 42(4)(a) replaced; s. 106 replaced;
   s. 106A inserted; two definitions at the head of s. 121(1).
"""
import os, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
ORIGINAL, ACT_2014 = '0b27957', 'a241af9e5aab3f46b03e27b033eeecca42de0e67'
def blob(rev, name):
    return subprocess.run(['git', 'cat-file', 'blob', f'{rev}:constitution/{name}'], cwd=ROOT, capture_output=True,
                          check=True).stdout.decode('utf-8')
names = [n for n in subprocess.run(['git', 'ls-tree', '--name-only', f'{ORIGINAL}:constitution'], cwd=ROOT,
         capture_output=True, text=True, check=True).stdout.split() if n.endswith('.md') and n != 'README.md']
F = {n: blob(ORIGINAL, n) for n in names}
def rd(f): return F[f]
def wr(f, s): F[f] = s
def t15(f): return blob(ACT_2014, f)
def edit(f, old, new, n=1):
    s = rd(f); assert s.count(old) == n, (f, old, s.count(old)); wr(f, s.replace(old, new))
# words the 1978 transcription dropped at line starts (checked on the 1978 scan, pages 2926 and 2940)
edit('section-008.md', 'after the judgment other determination', 'after the judgment or other determination')
edit('section-032.md', 'as a Representative if is a Senator', 'as a Representative if he is a Senator')
# Act 22 of 1984: s. 19(5) proviso replaced, (5A) inserted; s. 20(2) words inserted, (3) added
edit('section-019.md', re.search(r'duly elected: Provided that—\n\(a\).*?\n\(b\).*?\n', rd('section-019.md'), re.S)[0],
     'duly elected: Provided that when the question of the election of the President is put to the vote, the votes shall be given by ballot in such manner as not to disclose how any particular member of the House votes.\n'
     '(5A) Where the only candidate for election under subsection (5) of this section does not receive the votes of a majority of all the members of the House, the Speaker shall inform the House accordingly and a new election shall be held to which the provisions of subsections (4) and (5) of this section shall, mutatis mutandis, apply.\n')
edit('section-020.md', 'service of the Government and lives outside', 'service of the Government, or is employed with any intergovernmental organisation or institution of the Commonwealth Caribbean or any international organisation or institution of which Dominica is a member and lives outside')
edit('section-020.md', '\nQualifications for nomination.\n', '\nQualifications for office nomination.\n')
wr('section-020.md', rd('section-020.md') + '(3) Parliament may, by resolution supported by the votes of not less than three-fourths of all the elected members of the House waive the residence qualification laid down in subsection (1) of this section with respect to any particular person to be proposed for nomination.\n')
# Act 9 of 1983: ss. 98, 99, 100 replaced
def body(f, text):
    head = rd(f).split('\n')[:2]; wr(f, '\n'.join(head) + '\n' + text)
body('section-098.md', '98. Every person born in Dominica after the commencement of this Constitution shall become a citizen of Dominica at the date of his birth: Provided that a person shall not become a citizen of Dominica by virtue of this section if at the time of his birth—\n'
     '(a) his father or mother possesses such immunity from suit and legal process as is accorded to an envoy of a foreign sovereign power accredited to Dominica, and is not a citizen of Dominica; or\n'
     '(b) his father or mother is a citizen of a country with which Dominica is at war, and the birth occurs in a place then under occupation by the enemy.\n')
body('section-099.md', '99. A person born outside Dominica after the commencement of this Constitution shall become a citizen of Dominica at the date of his birth if, at that date, his father or mother is a citizen of Dominica by virtue of the provisions of subsection (1) or (2) of section 97 or section 98 of this Constitution.\n')
s = rd('section-100.md').split('\n')
assert s[3].startswith('(a) any person who is married') and s[4].startswith('(b)') and s[11].startswith('(2)'), s[3:12]
s[3:11] = ['(a) any person who, being a Commonwealth citizen, is and for the previous seven years has been ordinarily resident in Dominica;',
          '(b) any person who, having been a citizen of Dominica by virtue of the provisions of subsection (1) or (2) of section 97 or section 98 of the Constitution has renounced his citizenship in order to qualify for the acquisition or retention of the citizenship of another country;',
          '(c) any person under the age of eighteen years who is a child, stepchild or child—adopted in a manner recognised by law of a person who is or was before his death or would but for his death have become a citizen of Dominica by virtue of the provisions of subsection (1) or (2) of section 97 or section 98 of this Constitution.']
wr('section-100.md', '\n'.join(s))
edit('section-100.md', 'subsection (1)(e) of this section applies', 'subsection (1)(c) of this section applies')
# Act 4 of 2014
for f, n in (('section-016.md', 2), ('section-017.md', 1), ('section-072.md', 1), ('section-104.md', 2)):
    edit(f, 'Judicial Committee', 'Caribbean Court of Justice', n)
edit('section-042.md', '(a) section 106 of this Constitution in order to give effect to any agreement between Dominica and the United Kingdom concerning appeals from any court having jurisdiction in Dominica to the Judicial Committee;',
     '(a) section 106 of the Constitution in order to give effect to any international agreement to which Dominica is a party concerning appeals from any Court having jurisdiction in Dominica to the Caribbean Court of Justice;')
defs = ' '.join(t15('section-121.md').split('\n')[1:16]).strip()
assert defs.startswith('“Agreement') and defs.endswith('Court of Justice;'), defs[-40:]
edit('section-121.md', 'requires--- “Commonwealth citizen”', 'requires--- ' + defs + ' “Commonwealth citizen”')
def reflow(f, num):
    lines = t15(f).rstrip('\n').split('\n')
    note, lines = lines[-1], lines[:-1]
    out = []
    for l in lines:
        if out and not re.match(r'\((\d+[A-Z]?|[a-z]|[ivx]+)\) |Provided ', l): out[-1] += ' ' + l
        else: out.append(l)
    wr(f, f'# Section {num}\n{note}\n' + '\n'.join(out) + '\n')
reflow('section-106.md', '106'); reflow('section-106a.md', '106A')

D = ROOT / 'constitution'
if '--check' in sys.argv:
    held = {p.name for p in D.glob('*.md') if p.name != 'README.md'}
    bad = [n for n in sorted(set(F) | held) if n not in held or n not in F or (D / n).read_text(encoding='utf-8') != F[n]]
    print(f'{len(F) - len(bad)}/{len(F)} files match' + (': differ ' + ' '.join(bad) if bad else ''))
    sys.exit(1 if bad else 0)
for p in D.glob('*.md'):
    if p.name != 'README.md' and p.name not in F: p.unlink()
for n, s in F.items(): (D / n).write_text(s, encoding='utf-8', newline='\n')
print(len(F), 'files written')
