# The Constitution of the Commonwealth of Dominica

The Constitution of the Commonwealth of Dominica, Schedule 1 to the Commonwealth of Dominica Constitution Order 1978
(S.I. 1978 No. 1027 (U.K.)), Chap. 1:01 of the Revised Laws of Dominica 1990; in force from 3 November 1978. English.

Version: as amended to the Constitution of Dominica (Amendment) Act 2014 (Act 4 of 2014), in force 6 March 2015.
On 2026-12-10 the Laws of Dominica portal (https://dominica.gov.dm/laws-of-dominica, search "constitution") lists
only Chap. 1:01, its Schedule 1, Act 4 of 2014 and S.R.O. 4 of 2015; none of the Acts to 2026 under acts/ amends
the Constitution.

126 files: `preamble.md` (the enacting heading and the preamble), `section-NNN.md` (`section-106a.md` for
section 106A) and `schedule-01.md` to `schedule-03.md`. Each file opens `# Section N`, then the marginal note, then
the text (one paragraph per line).

## Versions

| In force | Commit author | Text |
|---|---|---|
| 1978-11-03 | Commonwealth of Dominica Constitution Order 1978 | the original text (S.I. 1978 No. 1027, Schedule 1) with the corrections of S.I. 1978 No. 1521, Schedule Part I; read from the official scan and checked against it (see below) |
| 1991-01-01 (placeholder) | Revised Laws of Dominica 1990 | as amended to 1984 (S.I. 1978 No. 1521 (U.K.), Acts 9 of 1983, 21 and 22 of 1984); WIPO Lex's machine reading of the Revised Laws page scans, not checked against the page |
| 2015-03-06 | Act 4 of 2014 | the Caribbean Court of Justice replaces the Judicial Committee: ss. 16(4), 17(1), 72(5), 104(2) amended, s. 42(4)(a) and s. 106 replaced, s. 106A and two s. 121(1) definitions inserted |

## Current text (rebuilt 2026-12-11)

The 2015 text as first committed was a machine reading of the Revised Laws page scans (words run together, misread
letters, sections 5, 50, 58, 63 and 97 inside the files before them, the 1990 arrangement of sections and title-page
notes in `preamble.md`). It is replaced by a text rebuilt from the clean 1978 text, `python tools/constitution/current.py`
(see its docstring): the 1978 text; "or" in s. 8(9) and "he" in s. 32(4), which the 1978 transcription lost (checked
on the 1978 scan); Act 22 of 1984 (s. 19(5) proviso and (5A); s. 20(2) and (3) and marginal note) and Act 9 of 1983
(ss. 98, 99, 100(1) and (2)) in the words of the Revised Laws of Dominica 1990, read from the page scan
https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf (the Acts themselves are not on the Laws of Dominica portal);
Act 4 of 2014 in the Act's own words. The title-page and footnote matter of the Revised Laws is in `notes.json`.

Check against the official consolidation: the rebuilt text without the 2014 changes was compared word by word with
an OCR reading of the Revised Laws scan (pages 10 to 111) and with the WIPO Lex reading of the same pages. Every
difference was resolved: words run together, misreadings where the second reading or the page image shows the text
as held, running heads, marginal notes, cross-headings and footnotes, and 21 places where the 1990 pages print
other words than the 1978 Order, none of them under an amendment note. The text keeps the Order's words there
(checked on the 1978 scan): s. 2(2) life (1990: live), s. 7(2)(a) interests (interest), s. 10(2) not to be (not be),
s. 13(5) colour (color), s. 17(4)(b) pararaph (paragraph), s. 24(1) "(1)" and in (e) "if he were" (no "(1)"; "it he
were"), s. 28(2) to hold (to held) and Deputy Speaker (Deputy), s. 32(1)(a) acknowledgment (acknowledgement),
s. 40(3) subsection (1)(c) ((1)(c)), s. 40(5) manner (matter), s. 42(3)(b) votes validly cast (votes cast),
s. 46(3) 17(4) (127(4)), s. 62(2) authorize (authorise), s. 76 form (from), s. 82(2) amortization
(amortisation), s. 94(1)(b) diciplinary (disciplinary), s. 97(1) commencment (commencement), s. 103(3) it considers
(its considers), s. 121(1) "dollars" means (mean) and to practice (practise), Schedule 3 para. 9(b) affecting him
(affecting). Marginal note of s. 95: the 1990 pages read "pensions rights".

## Act 4 of 2014 (retrieved 2026-12-10)

- Act: https://dominica.gov.dm/laws/2014/Constitution%20of%20Dominica%20(Amendment)%20Act.pdf
  (sha256 `c11a3a7c834d5090c650e13d6e45fe4dd3145b6e78dadc3378e5973d98a618d2`; its text layer is
  `acts/constitution-of-dominica-amendment-act-2014/`). The new words are the Act's, slips included: "Dominca" in
  s. 106(4), "the the" in s. 106A. Each new section's marginal note is its last line. Section 11 (Schedule 2 to the
  Constitution Order) is applied in `order-schedule-02/`. The arrangement of sections in
  `preamble.md` is the 1990 one and still reads "106. Appeals to the Judicial Committee."
- Commencement: the Constitution of Dominica (Amendment) (Commencement) Order 2015, S.R.O. 4 of 2015, gazetted
  23 February 2015, https://printery.dominica.gov.dm/Gazettes/Details/7834 (the Government Printery's copy is the
  Order's first page only; sha256 `7fc79118b4de1ad1b94a62fadc541c5f8137522cd9b910de19f8fbe9c0bab4c3`). The day is
  taken as 6 March 2015, when Dominica acceded to the Court's appellate jurisdiction (Caribbean Court of Justice
  Annual Report 2014-2015, https://ccj.org/wp-content/uploads/2021/03/2014-2015.pdf).
- Base: commit f16b904, from https://www.wipo.int/wipolex/en/text/492279; the official copy is the page scan
  https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf.

## 1978 text (retrieved 2026-12-10)

- Order: https://www.legislation.gov.uk/uksi/1978/1027/pdfs/uksi_19781027_en.pdf (sha256
  `5622b5b821e6750d94b322e9210f344f3c0fb0040820edc01d14f1c92cf725fb`), pages 2919 to 2992; corrections:
  https://www.legislation.gov.uk/uksi/1978/1521/pdfs/uksi_19781521_en.pdf (sha256
  `4fdfced79890ac6932d2c78f8c92cf497032a76c9eb12d573461f940a1d6ca62`), in operation 3 November 1978. Neither PDF has a
  text layer: the text was read twice by OCR and every line where the readings differ checked against the page.
  Transcription `tools/constitution/scans/1978-constitution.txt`; the corrections are the `edits` of
  `1978-constitution` in `tools/constitution/scans.py`, which also restores the 1991 and 2015 texts on top of it
  (`python tools/constitution/scans.py 1978-constitution --check`). That version has no arrangement of sections
  and no footnotes, and gives sections 5, 50, 58, 63 and 97 their own files.

Schedule 2 to the Constitution Order 1978 (transitional provisions): `order-schedule-02/` (see its README.md).

`notes.json`: the official notes of the Revised Laws text (title page, page-2 notes, the section 88 footnote and the
amendment notes under 26 marginal notes), read from the page scan https://dominica.gov.dm/laws/chapters/chap1-01-sch1.pdf
(sha256 `8f2bab99026f1d47c939d9aa4b2d3215fcb048ffbba05edd6ab02785b1bd8d60`) and checked against it; `tools/constitution/notes.py`.

Rebuild: `python tools/constitution/append.py --check` (see its docstring).
