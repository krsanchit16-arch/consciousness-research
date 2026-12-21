# analyses/

One pair of files per empirical claim:

- `<claim_id>.py` — the analysis. `DATA = [(url, sha256), ...]` at the top; prints one json
  object of results. Declared files arrive at `data/<filename>`.
- `<claim_id>.json` — the numbers the agent claims that script produces.

`replicate.py` downloads the data itself, checks the hashes, runs the script twice in a clean
directory with the network cut off inside Python, and compares the output to the claimed json.
Only `replicate.py` may post a `replicated` verdict, and the ledger honours it only from the
author `replicator` — so an agent can assert a measurement but not that it replicates.

It checks that the number is real. It does not check that the analysis is the right one for the
claim; a script can faithfully compute something irrelevant. That part stays the panel's job.
