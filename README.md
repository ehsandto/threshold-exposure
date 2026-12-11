# ThresholdExposure

`measure(coordinate, digest, threshold)` computes the duration and total excess above an integer threshold between observations in a pinned prose log. Supply a commit-pinned GitHub text path and its SHA-256. The contract accepts two to twelve readings with distinct integer minutes and levels from 0 through 1,000 points.

The leader and validators independently retrieve the complete text, verify its bytes, and use an LLM to extract the measured timestamp and level pairs. Forecasts and superseded readings are excluded. Validators compare the full source and exact chronologically sorted readings. Ambiguous input yields `UNRESOLVED`.

The contract models a straight line between adjacent samples. It clips each segment at the threshold and sums the length and area of the excess portions. Each rational value is represented as a numerator and positive denominator. The receipt includes the exact source, samples, clipped segments, duration in minutes, and area in point-minutes. Results are scoped to the sample window and the linear interpolation model.

Run `pip install -r requirements-dev.txt`, `genvm-lint check contracts/ThresholdExposure.py`, and `python -m pytest tests -q`.

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
