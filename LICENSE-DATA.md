# Licensing of data

The code is Apache-2.0 (`LICENSE`, `NOTICE`). Data is licensed dataset by
dataset, because each output inherits terms from what it was built from.
`SOURCES.json` is the record: every input with its licence and the
attribution it requires, every output with its inputs and its licence.

## What is under what

- **CC BY 4.0**: everything built without election results. That covers the
  US districting plans, district demographics and compactness scores (from
  public-domain census data), the Brazil and Spain apportionment results, and
  the near-miss lists of roll calls. For the census-only outputs this is a
  choice, not an obligation: CC BY rather than CC0 so that reuse stays
  citable.
- **CC BY-SA 4.0**: everything containing the US block-level election results
  from Dave's Redistricting. That covers the vote scorings in `usa/results/`
  (`index.json`, `enacted_*.json`, `splitline_*.json`), `usa/results/sens/`,
  `usa/results/reweighted.json`, and any map coloured by votes.
- **The site** (`docs/`, polisci.brunoparga.net): markup and stylesheet are
  Apache-2.0, and prose and maps are CC BY 4.0. The maps show district
  boundaries only. Seat counts and margins quoted in the prose are facts, so
  quoting them doesn't make the prose share-alike. The Center for Range
  Voting's map belongs to them and is credited in the footer.

Effect sizes taken from published research are facts too: cite the paper,
never redistribute it.

## Dave's Redistricting asks that its data never be sold

DRA's licence adds one line to CC BY-SA: "You agree not to sell any of this
data under any circumstances." That binds whoever downloads from DRA,
including this project, and nothing here is sold. CC BY-SA forbids extra
conditions on adapted material, so the outputs here are plain CC BY-SA 4.0.

We ask, without making it a condition, that anyone reusing them respect
DRA's wish too. DRA, and the Voting and Election Science Team and others
whose returns it packages, made years of work freely available, and not
selling it is a small thing to give back.

## What we owe our sources

- **Center for Range Voting**: the credit in `NOTICE`, on any reuse of the
  maps, including the ones generated here, since the method is theirs.
- **Election Passport** (David Lublin): cite it in the form its site gives,
  and send the author a copy of any work produced with it. The site states no
  permission to redistribute the files. They are kept in
  `brazil/upstream/electionpassport/` while that permission is asked for.
- **Everyone else**: the attribution string recorded for them in
  `SOURCES.json`, which the site footer carries.

Before adding a country, check the terms of its sources. OpenStreetMap's ODbL
is share-alike and incompatible with CC BY. National statistics offices,
including the UK's (OGL), Germany's (dl-de/by-2-0) and France's (Licence
Ouverte), each require their own attribution wording.
