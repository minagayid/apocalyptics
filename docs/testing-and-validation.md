# Testing and validation

The archive should be tested as a recovery system, not merely checked for files.

## Automated checks

- run `python3 tools/validate_operations.py --json` for structure, source
  metadata, links, and drill-record contracts;
- build the offline site from a clean checkout;
- run a second build with `--incremental` and confirm unchanged pages are
  reused while the generated index remains readable;
- verify all internal links and expected pages;
- run shell syntax checks;
- run acquisition dry-runs without network writes;
- validate manifest fields and hashes;
- verify reproducible page counts and release metadata;
- extract and inspect the research paper text.

## Human comprehension tests

Give the language bridge to readers who did not write it. Ask them to:

- recover the number system;
- interpret the symbols for measurement and uncertainty;
- follow a simple non-hazardous procedure;
- distinguish an observation from a claim;
- locate the next archive layer.

Record misunderstandings and revise the Primer.

## Recovery drills

At least once per cycle:

1. choose one cache without consulting the internet;
2. inspect the inventory and environmental indicators;
3. boot a protected reader from offline media;
4. open the static site and a representative archive;
5. verify hashes and restore one file from another copy;
6. locate the printed instructions and teach the procedure to a second person;
7. record failures, uncertainty, and corrective action.

## Engineering claim tests

Any build-related claim must state the test setup, instruments, calibration status, number of repetitions, environmental limits, failures, and reviewer. One successful demonstration is not evidence of production safety.

