# Structure

The law of Dominica from the Government's Laws of Dominica portal, laid out by kind.

```
constitution/          The Constitution, one file per section (section-001.md), as printed in the Revised Laws of 1990
acts/<slug>/           An Act of Parliament as passed, one file per section (acts/domestic-violence-act-2023/section-003.md)
subsidiary/<slug>/     A statutory rule or order as made, one file per section
foreign/               Foreign laws that apply in Dominica, by country
data/                  Tables, held instruments (held.json) and paths.json
tools/                 on.py (the law on a day), check_repo.py, append.py and the builder's scripts
vulnerabilities/, visualisations/
                       global-law's detectors and charts
```

Files: `preamble.md`, `section-NNN.md` (`sec-NNN.md` in the first three instruments), `schedule.md` or
`schedule-NN.md`; each instrument's `README.md` lists its
provisions.

## Layout changes

On 17 December 2026 the three folders that sat at the top of the repository moved beside the other instruments of
their kind, keeping their names: the Electronic Evidence Act 2010 (Act 13 of 2010) and the Electronic Filing Act 2013
(Act 20 of 2013) to `acts/`, and the Citizenship by Investment Regulations 2013 (S.R.O. 43 of 2013) to `subsidiary/`.
The move is one commit of pure renames (`Kind: documentation`); commits before it hold them at their old paths.
`data/paths.json` maps each old folder (the act id) to its folder now, and `tools/on.py` reads an instrument by either
name across the move (`python tools/on.py 2020-01-01 citizenship-by-investment-regulations-2013 schedule`).
