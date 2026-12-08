# Actual clean-room execution evidence

All scientific runs used a fresh virtual environment and a copied repository. `RELEASE_ROOT`, `CLEAN_ENV`, `REVIEW_ENV` and `AUDIT_WORK` are redacted location labels, not hidden required directories. Commands retain their arguments, exit codes, wall times and supervised process-tree RSS. Source hashes in the evidence catalog identify original logs; only path/host metadata is redacted. Logs over 100 kB use gzip.

The `software` and `full` directories are initial attempts, including the incomplete upstream example-setting discovery. `full-final` uses the corrected source subset. Any failure remains visible; inspect the final audit for resolution. The `review` directory is an initial successful archived-result check. Final named runs identify the final execution scope. New profiling measurements are separate from the historical manuscript profiling under `revision_validation/09_profiling`.

A successful subprocess exit alone is insufficient to establish complete regression coverage: final count records explicitly compare tests, failures, errors and skipped tests with the archived XML. Likewise, full benchmark completion is checked against every expected acquisition/discretization checkpoint. Runtime and RSS are platform-dependent measurements, not required to equal archived timings.
