# Reviewer quick-start

The low-cost route verifies archived scientific results without repeating feature extraction.

```bash
python3.10 -m venv .venv
.venv/bin/python -m pip install -r environment/requirements-review.txt
.venv/bin/python scripts/release.py review
```

The command checks file integrity, reconciles 2,405,700 raw values with errors, reproduces object-paired bootstrap intervals, regenerates sensitivity summaries and seven tables, verifies manuscript claims, and writes five release figures. It uses one worker. The post-cleanup reviewer command stages took 39.59 seconds on an Apple M1 Pro with the tested lock; installation time is additional and other systems will differ. Results appear in `.runs/review/`, with each command, exit code and elapsed time recorded. Allow several GB of temporary disk space for expanded data and analysis cache; no C build is required.

Read `release_claim_verification.csv` in the generated consolidation directory and the stage logs. A nonzero exit means a failed check; do not regard partially generated figures as a successful verification. Expected interpretations are 41/23/11 directional feature outcomes, 22/24 GLCM reduced means but 17 intervals below zero, conditional performance across classes/bins, and retained NGTDM numerical extremes. These are independently calculated and compared with the checked-in claim registry.

For the implementation itself, install the full lock file, then run `scripts/release.py software`. This compiles both backends, retrieves official hash-verified test fixtures, runs both regression suites and independent mathematical checks. `scripts/release.py demo` produces a small native/aware feature comparison and geometry diagnostics. `scripts/release.py subset` repeats six existing benchmark configurations. Neither command represents full benchmark reproduction.

Use [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for full reproduction and [FINAL_REPRODUCIBILITY_AUDIT.md](FINAL_REPRODUCIBILITY_AUDIT.md) for the actual clean-room execution record, unresolved issues and platform scope.
