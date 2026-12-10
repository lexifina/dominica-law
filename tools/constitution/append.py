"""Recreate the amendment of constitution/ (the Constitution of the Commonwealth of Dominica) by Act 4 of 2014.

The original 1978 text, committed before the Revised Laws and Act 4 of 2014 texts are restored on top of it, is
recreated by tools/constitution/scans.py (entries 1978-constitution, 1991-constitution-revised-laws and
2015-constitution-act-4-of-2014).

Run from the repository root, with standard-library Python only:

    python tools/constitution/append.py                # write the amended files into constitution/
    python tools/constitution/append.py --check        # compare constitution/ with what the sources give
    python tools/constitution/append.py --commit       # write them and commit them on HEAD
    python tools/constitution/append.py --check --fetch DIR   # also download the official PDFs, check their sha256

What it does:

1. Reads the Constitution as main first held it (commit BASE: the Revised Laws of Dominica 1990 text, Chap. 1:01,
   Schedule 1, as amended to 1984) and the Constitution of Dominica (Amendment) Act 2014 (Act 4 of 2014) as main
   holds it under acts/constitution-of-dominica-amendment-act-2014/ (commit ACT: the official PDF's text layer).
   Both are read from git, so the working tree may be a sparse checkout.
2. Takes from the Act the words it enacts, dropping its running heads and its own marginal notes: section 5 (new
   section 42(4)(a)), section 8 (new section 106), section 9 (new section 106A) and section 10 (two definitions).
   A label alone on its line, e.g. "(i)", is joined to the line after it; runs of spaces become one; the space after
   an opening quote and before a comma is dropped. Every other character is the Act's, including its slips
   "Dominca" (section 106(4)) and "the the" (section 106A).
3. Applies the Act to the held text, leaving every other word as it was:
   ss. 3, 4, 6, 7: "Caribbean Court of Justice" for "Judicial Committee" in sections 16(4) (twice), 17(1) (the
     definition of "court"), 72(5) and 104(2) (twice);
   s. 5: section 42(4)(a) replaced;   s. 8: section 106 replaced (section-106.md, the new marginal note last);
   s. 9: section 106A inserted (section-106a.md);   s. 10: the two definitions put at the head of section 121(1),
     their alphabetical place.
   Section 11 amends Schedule 2 to the Constitution Order, which constitution/ does not hold; sections 12 to 14
   (limitation, references, transitional) do not amend the Constitution's text.
4. --commit: commits those 8 files on HEAD. Author "Act 4 of 2014", dated noon in Dominica (16:00Z) on 6 March 2015,
   the day appointed under the Act's section 1(3) (S.R.O. 4 of 2015); committer Lexifina, dated now (never before
   HEAD's committer date). constitution/README.md and this file are committed separately, by hand.
5. --check: every file equals what step 3 gives, and the new words equal the Act's text layer, whitespace aside.
   --fetch DIR downloads the Act's official PDF and the Government Printery's copy of S.R.O. 4 of 2015 and checks
   their sha256 against the values recorded here and in constitution/README.md.
"""
import argparse, hashlib, os, re, subprocess, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = "constitution"
BASE = "f16b9043ae658edd59d88792efaa002c43038895"   # Revised Laws text, as amended to 1984 (In-force 1991-01-01)
ACT = "de6a19eb86ec684e6d71be91fcf8d47218b173de"    # Act 4 of 2014 as passed (acts/...-amendment-act-2014)
ACT_DIR = "acts/constitution-of-dominica-amendment-act-2014"
ACT_URL = "https://dominica.gov.dm/laws/2014/Constitution%20of%20Dominica%20(Amendment)%20Act.pdf"
ACT_SHA = "c11a3a7c834d5090c650e13d6e45fe4dd3145b6e78dadc3378e5973d98a618d2"
SRO_PAGE = "https://printery.dominica.gov.dm/Gazettes/Details/7834"
SRO_URL = "https://printery.dominica.gov.dm/ProductDocuments/Download/7810"
SRO_SHA = "7fc79118b4de1ad1b94a62fadc541c5f8137522cd9b910de19f8fbe9c0bab4c3"  # first page only, a scan
CCJ_REPORT = "https://ccj.org/wp-content/uploads/2021/03/2014-2015.pdf"
IN_FORCE = "2015-03-06"
AUTHOR = ("Act 4 of 2014", "act-2014-4@dominica.gov.dm.invalid")
COMMITTER = ("Lexifina", "dominica-law@lexifina.com")
UA = {"User-Agent": "Mozilla/5.0 (compatible; lexifina-law-archive; +https://github.com/lexifina)"}
HEAD_LINES = "\n\nCONSTITUTION OF DOMINICA   ACT 4\n  (AMENDMENT)\n"
CCJ = "Caribbean Court of Justice"
# The Act's marginal notes that its text layer sets inside the new section 106 (a page's foot).
MARGIN8 = "Repeal and replacement\nof section 106 of the\nConstitution.\n“Appeals to\nthe Caribbean\nCourt of\nJustice.\n"


MESSAGE = """The Constitution of the Commonwealth of Dominica: as amended by Act 4 of 2014 (Caribbean Court of Justice), 2015-03-06

The Constitution of Dominica (Amendment) Act 2014 (Act 4 of 2014; assented and gazetted 8 July 2014), brought into
operation by the Constitution of Dominica (Amendment) (Commencement) Order 2015 (S.R.O. 4 of 2015, gazetted
23 February 2015), applied to the Revised Laws text held here. The Caribbean Court of Justice replaces the Judicial
Committee in sections 16(4), 17(1) ("court"), 72(5) and 104(2) (Act ss. 3, 4, 6, 7); section 42(4)(a) is replaced
(s. 5); section 106 is repealed and replaced (s. 8); section 106A is inserted (s. 9, section-106a.md); two definitions
are inserted in section 121(1) (s. 10). The new words are the official PDF's, as this repository holds them in
acts/constitution-of-dominica-amendment-act-2014/, with its slips ("Dominca", "the the") kept; every other word of
these files is the text held before. Section 11 amends Schedule 2 to the Constitution Order, which constitution/ does not hold; ss. 12
to 14 do not amend the Constitution. No later amendment: the Laws of Dominica portal lists none (2026-12-10).
8 files: 7 changed, section-106a.md added. Rebuilt by tools/constitution/append.py.

Kind: constitution
In-force: 2015-03-06
In-force-basis: the day appointed under the Act's section 1(3) by S.R.O. 4 of 2015 (gazetted 23 February 2015); the Government Printery's copy of the Order shows only its first page, so the day is that of Dominica's accession to the appellate jurisdiction of the Caribbean Court of Justice, 6 March 2015 (CCJ Annual Report 2014-2015)
Source: https://dominica.gov.dm/laws/2014/Constitution%20of%20Dominica%20(Amendment)%20Act.pdf
Source-sha256: c11a3a7c834d5090c650e13d6e45fe4dd3145b6e78dadc3378e5973d98a618d2
Commencement-order: https://printery.dominica.gov.dm/Gazettes/Details/7834
"""


def git(*args, env=None):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True, env=env).stdout.decode("utf-8")


def base(name):
    return git("show", f"{BASE}:{OUT}/{name}")


def act(n):
    return git("show", f"{ACT}:{ACT_DIR}/section-{n:03d}.md").replace("\r\n", "\n").replace(HEAD_LINES, "\n")


def between(text, start, end):
    i = text.index(start) + len(start)
    return text[i:text.index(end, i)]


def tidy(text):
    text = re.sub(r"^(\([ivx]+\))\n", r"\1 ", text, flags=re.M)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"“ ", "“", text).replace(" ,", ",")
    return "\n".join(l.strip() for l in text.strip().split("\n"))


def note(text, words):
    """The Act's marginal note for a new section, found in its text layer (opening quote, words over several lines)."""
    flat = re.sub(r"\s+", " ", text)
    assert "“" + words in flat, words
    return words


def new_words():
    s5, s8, s9, s10 = act(5), act(8), act(9), act(10)
    a42 = tidy(between(s5, "substituting the following -\n“", "”."))
    assert MARGIN8 in s8
    s106 = tidy(between(s8.replace(MARGIN8, ""), "by the following -\n", "”.")).replace("106.\n(1)", "106. (1)", 1)
    s106 += "\n" + note(s8, "Appeals to the Caribbean Court of Justice.")
    s106a = tidy(between(s9, "the following new section -\n", "”."))
    s106a += "\n" + note(s10, "Abolition of appeals to the Judicial Committee.")
    defs = tidy(between(s10, "alphabetical order -\n“", ";”.") + ";")
    return {"42": a42, "106": s106, "106A": s106a, "121": defs}


def swap(text, start, end, count):
    """CCJ for "Judicial Committee" between start and end (end None: to the end of the file); count must match."""
    i = text.index(start)
    j = text.index(end, i) if end else len(text)
    part, n = re.subn(r"Judicial(\s+)Committee", CCJ, text[i:j])
    assert n == count, (start, n)
    return text[:i] + part + text[j:]


def amended():
    w = new_words()
    files = {}
    files["section-016.md"] = swap(base("section-016.md"), "(4) Where any question is referred", "(5) The High Court", 2)
    files["section-017.md"] = swap(base("section-017.md"), '"coun" means', '"disciplinary law"', 1)
    t = base("section-042.md")
    old = re.search(r"\(a\) section 106 of this Constitution in order to give effect\n.*?Judicial Committee;", t, re.S)
    assert old and t.count("(a) section 106 of this Constitution") == 1
    files["section-042.md"] = t[:old.start()] + w["42"] + t[old.end():]
    files["section-072.md"] = swap(base("section-072.md"), "(5) For the purposes of this section", "Provided that the power", 1)
    files["section-104.md"] = swap(base("section-104.md"), "(2) Where any question is referred", None, 2)
    files["section-106.md"] = w["106"] + "\n"
    files["section-106a.md"] = w["106A"] + "\n"
    t = base("section-121.md")
    anchor = '"Commonwealth citizen" has such meaning'
    assert t.count(anchor) == 1
    files["section-121.md"] = t.replace(anchor, w["121"] + "\n" + anchor)
    return files


def write(files):
    for name, text in files.items():
        with open(os.path.join(ROOT, OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


def fetch(d):
    os.makedirs(d, exist_ok=True)
    for url, name, sha in ((ACT_URL, "act-4-2014.pdf", ACT_SHA), (SRO_URL, "sro-4-2015.pdf", SRO_SHA)):
        path = os.path.join(d, name)
        if not os.path.exists(path):
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        print(f"{name}: sha256 {got}" + (" ok" if got == sha else f" EXPECTED {sha}"))


def squash(text):
    return re.sub(r"\s+", "", text)


def check(files):
    bad = 0
    for name, text in files.items():
        p = os.path.join(ROOT, OUT, name)
        held = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if held != text:
            bad += 1
            print("differs:", name)
    print(f"{len(files) - bad}/{len(files)} files equal the amended text")
    layer = squash("".join(act(n) for n in range(1, 15)).replace(MARGIN8, ""))
    for k, v in new_words().items():
        body = v.rsplit("\n", 1)[0] if k in ("106", "106A") else v
        ok = squash(body) in layer
        bad += not ok
        print(f"new words for {k}: {'equal' if ok else 'DIFFER FROM'} the Act's text layer, whitespace aside")
    return bad == 0


def commit(files):
    write(files)
    git("add", "--", *[f"{OUT}/{n}" for n in files])
    head_ct = int(git("log", "-1", "--format=%ct").strip())
    now = max(int(time.time()), head_ct)
    msg = MESSAGE
    env = dict(os.environ, GIT_AUTHOR_NAME=AUTHOR[0], GIT_AUTHOR_EMAIL=AUTHOR[1],
               GIT_AUTHOR_DATE=f"{IN_FORCE}T12:00:00-04:00", GIT_COMMITTER_NAME=COMMITTER[0],
               GIT_COMMITTER_EMAIL=COMMITTER[1], GIT_COMMITTER_DATE=f"@{now} +0000")
    subprocess.run(["git", "-c", f"user.name={COMMITTER[0]}", "-c", f"user.email={COMMITTER[1]}", "commit", "-q",
                    "-F", "-"], cwd=ROOT, input=msg.encode("utf-8"), env=env, check=True)
    print(git("log", "-1", "--format=%H %an <%ae> %ad"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--commit", action="store_true")
    ap.add_argument("--fetch", metavar="DIR")
    a = ap.parse_args()
    if a.fetch:
        fetch(a.fetch)
    files = amended()
    if a.check:
        sys.exit(0 if check(files) else 1)
    if a.commit:
        commit(files)
    else:
        write(files)
        print(f"wrote {len(files)} files under {OUT}/")


if __name__ == "__main__":
    main()
