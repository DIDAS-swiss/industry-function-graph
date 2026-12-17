# Instructions for automated contributors

This file is for tools and automated workflows that write to this repository.
People follow the same rules through [CONTRIBUTING.md](CONTRIBUTING.md).

## Read first

- [CONTRIBUTING.md](CONTRIBUTING.md): which files come from the Accelerate
  upstream and which DIDAS owns.
- [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md): language and editorial rules for
  all text, common to the DIDAS repositories.
- [README.md](README.md): the model, *Adding to the graph* and *Rebuilding*.

## Rules

1. This repository mirrors
   [Accelerate-GmbH/industry-function-graph](https://github.com/Accelerate-GmbH/industry-function-graph).
   A change to `data/`, `build/`, `ontology/`, `generated/`, README.md or
   NOTICE.md is proposed upstream; the sync overwrites it here.
2. Apply EDITORIAL_POLICY.md to every contribution: files, generated text,
   commit messages, issues, pull requests and comments. Review the text against
   section 13 of the policy before submitting it.
3. Do not refer to the tool or model that produced a contribution in its text
   (policy, section 12).
4. Keep corrections of wording and changes of meaning in separate pull
   requests (policy, section 14). A definition in `data/` is published in the
   vocabulary; a change to its wording is a change of the definition.
5. Keep identifiers, classification codes and titles as they are.
6. In a mapping, the Swiss source (Swiss legislation, an official swiyu
   specification, a Swiss Profile, or the Swiss data structure cited) is
   authoritative. Name a European or other foreign claim set as a comparison,
   never as the target or the authority a Swiss concept maps towards (policy,
   sections 8 and 10).
7. Do not present a proposal as a DIDAS position (policy, section 12).
8. Do not merge or approve pull requests.

## Checks before a pull request

```sh
python3 build/validate.py
python3 build/queries.py --check
python3 build/build.py --check
python3 scripts/editorial_check.py --changed origin/main
```
