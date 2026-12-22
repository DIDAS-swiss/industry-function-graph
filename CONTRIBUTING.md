# Contributing

This repository is the DIDAS publication of the Industry Function Graph. The
canonical source is
[Accelerate-GmbH/industry-function-graph](https://github.com/Accelerate-GmbH/industry-function-graph).
The workflow `sync-from-accelerate.yml` mirrors it hourly: it validates the
synchronised tree, opens a pull request for the change, merges that pull request
once GitHub reports it mergeable, and then runs Validate and Deploy Pages on
`main`. A tree that fails validation is not committed and the run fails, so a
person looks at it. The merged pull requests are the record of what was taken
from upstream and when.

## Where a change goes

- **Data, build scripts, README.md, NOTICE.md and `generated/`** come from
  upstream. A change to them is proposed upstream; a change made only here is
  overwritten by the next sync. How to add use cases, flows and credentials is
  in [README.md](README.md), *Adding to the graph*.
- **Publication, synchronisation and the editorial policy** are owned by DIDAS
  and kept by the sync: `.github/workflows/deploy-pages.yml`,
  `.github/workflows/sync-from-accelerate.yml`, `.github/workflows/editorial.yml`,
  [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md), this file,
  [AGENTS.md](AGENTS.md) and `scripts/editorial_check.py`.

## Language and editorial policy

Text contributed through DIDAS follows [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md),
common to the DIDAS repositories: data labels and definitions, documentation,
issues, pull requests, comments and text that `build/build.py` generates.
Section 9 of the policy refers to this graph for classification, conditions,
interfaces and realisation terminology.

`python3 scripts/editorial_check.py --changed origin/main` lists the patterns
from the policy that can be found mechanically (listed expressions, contrasts,
em dashes, sharp s, American spellings) in changed lines. A finding is a prompt
for review: names, quotations and identifiers, such as classification titles,
keep their original spelling. The *Editorial check* workflow runs the same check
on each pull request and reports without failing.

A correction of wording and a change of meaning go in separate pull requests. A
definition in `data/` is published as part of the vocabulary; changing its
wording is reviewed as a change of the definition.
