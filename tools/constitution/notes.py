"""Write constitution/notes.json: the official notes printed in the Revised Laws of Dominica 1990 text of the Constitution.

Run from the repository root, with standard-library Python:  python tools/constitution/notes.py

The notes were read from the official page scan https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (112 pages,
sha256 8f2bab99026f1d47c939d9aa4b2d3215fcb048ffbba05edd6ab02785b1bd8d60): the title page, the notes on page 2, the
footnote on page 81 and every amendment note printed under a marginal note ("[U.K. S.I. 1978 No. 1521].",
"[9 of 1983].", "[22 of 1984]."). The scan was read with Tesseract and every note was checked against the page image;
spacing inside the notes is normalised. The marginal notes themselves are the last or first line of each section file.
"""
import json
from pathlib import Path

NOTES = [
 {
  "provision": "Constitution (title page)",
  "note": "Enacted as Schedule 1 to the Commonwealth of Dominica Constitution Order 1978 (S.I. 1978 No. 1027 (U.K.)). Amended by S.I. 1978 No. 1521 (U.K.); 9 of 1983; *21 of 1984; 22 of 1984. (*See Note on page 2)",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 1)"
 },
 {
  "provision": "Constitution (note on page 2)",
  "note": "Note on the Constitution and on Constitutional Instruments. The Constitution is the Supreme law of the Commonwealth of Dominica and is published as the first law in the Revised Edition of the Laws without reference to a Chapter number. The Constitution (as originally published) is set out in Schedule 1 to the Commonwealth of Dominica Constitution Order 1978, (S.I. 1978 No. 1027 (U.K.)). This Order is made under the West Indies Act (1967 c.4) (U.K.). Other Orders of a constitutional nature made under the West Indies Act 1967, namely – (a) The Dominica Modification of Enactments Order (S.I. 1978 No. 1030); and (b) The Dominica Termination of Association Order (S.I. 1978 No. 1031); and also other Constitutional Instruments made by Order in Council and other Applied Acts are published in the Appendix to the Revised Laws.",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 2)"
 },
 {
  "provision": "Constitution (note on page 2)",
  "note": "Note on Subsidiary Legislation made under the Constitution. The Order to which the Constitution is set out (i.e. the Commonwealth of Dominica Constitution Order 1978 - (S.I. 1978 No. 1027)), Schedule 2 to that Order and all Subsidiary Legislation made under the Constitution are published under Chapter 1:01.",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 2)"
 },
 {
  "provision": "section 7 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 18)"
 },
 {
  "provision": "section 12 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 24)"
 },
 {
  "provision": "section 17 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 30)"
 },
 {
  "provision": "section 19 (marginal note)",
  "note": "[22 of 1984].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 32)"
 },
 {
  "provision": "section 20 (marginal note)",
  "note": "[22 of 1984].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 33)"
 },
 {
  "provision": "section 21 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 34)"
 },
 {
  "provision": "section 42 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 48)"
 },
 {
  "provision": "section 56 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 55)"
 },
 {
  "provision": "section 61 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 61)"
 },
 {
  "provision": "section 62 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 61)"
 },
 {
  "provision": "section 63 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 62)"
 },
 {
  "provision": "section 66 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 63)"
 },
 {
  "provision": "section 73 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 67)"
 },
 {
  "provision": "section 78 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 70)"
 },
 {
  "provision": "section 79 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 70)"
 },
 {
  "provision": "section 83 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 72)"
 },
 {
  "provision": "section 84 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 73)"
 },
 {
  "provision": "section 87 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 78)"
 },
 {
  "provision": "section 88(11)",
  "note": "Note on Act No. 21 of 1984. Act No. 21 of 1984 has impliedly amended section 88(11) of the Constitution by prescribing the age at which the Director of Public Prosecutions shall vacate his office to be sixty-five years.",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 2)"
 },
 {
  "provision": "section 88(6) and (11)",
  "note": "Footnote to the subsections marked *: The age at which the Director of Public Prosecutions shall vacate his office has been prescribed by Act No. 21 of 1984 to be sixty-five years.",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 81)"
 },
 {
  "provision": "section 94 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 87)"
 },
 {
  "provision": "section 98 (marginal note)",
  "note": "[9 of 1983].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 91)"
 },
 {
  "provision": "section 99 (marginal note)",
  "note": "[9 of 1983].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 91)"
 },
 {
  "provision": "section 100 (marginal note)",
  "note": "[9 of 1983].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 91)"
 },
 {
  "provision": "section 109 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 97)"
 },
 {
  "provision": "section 119 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 103)"
 },
 {
  "provision": "section 120 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 104)"
 },
 {
  "provision": "section 121 (marginal note)",
  "note": "[U.K. S.I. 1978 No. 1521].",
  "source": "https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (page 104)"
 }
]

if __name__ == '__main__':
    root = Path(__file__).resolve().parents[2]
    (root / 'constitution' / 'notes.json').write_text(json.dumps({"status": [], "notes": NOTES}, ensure_ascii=False, indent=1) + '\n',
                                                     encoding='utf-8', newline='\n')
