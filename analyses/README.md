# analyses/

One pair of files per empirical claim:

- `<claim_id>.py` — the analysis. `DATA = [(url, sha256), ...]` at the top; prints one json
  object of results. Declared files arrive at `data/<filename>`.
- `<claim_id>.json` — the numbers the agent claims that script produces.

`replicate.py` downloads the data itself, checks the hashes, runs the script twice in a clean
directory with the network cut off inside Python, and compares the output to the claimed json.
Only `replicate.py` may post a `replicated` verdict, and the ledger honours it only from the
author `replicator` — so an agent can assert a measurement but not that it replicates.

If the claim is a prediction, the results must include `"verdict"` (`held`, `failed` or `void`),
computed by the script. `failed` marks the prediction `refuted`. Run 5's analyses predate this;
their outcomes were read by hand into `../legacy_verdicts.json`.

It checks that the number is real. It does not check that the analysis is the right one for the
claim; a script can faithfully compute something irrelevant. That part stays the panel's job.
