# ThresholdExposure — Exact Exposure from Published Observer Logs

**Contribution type**

Builder → Intelligent Contracts

ThresholdExposure computes how long a signal exceeds a threshold and integrates the amount above it. The leader and validators independently fetch the complete commit-pinned observer log, verify its SHA-256, and use an LLM to extract the measured timestamp and level pairs. Validators compare the exact source and normalized readings. Each accepted measurement can change the crossing times and exposure.

The contract uses piecewise-linear interpolation and exact rational arithmetic. Its receipt contains the full evidence, total duration, integrated excess, and per-segment contributions. The fictional demonstration models a signal above five points and distinguishes measured observations from an explicitly labeled forecast.

GenLayer StudioNet finalized both transactions with validator majority agreement. The verified result was 9/2 minutes above the threshold and 27/4 point-minutes of integrated excess. GenVM lint and four local tests passed.

- [Repository](https://github.com/ehsandto/threshold-exposure)
- [StudioNet contract](https://explorer-studio.genlayer.com/address/0xfD75717cBe5a698e1031Ce16a6A206b9281ee48D)
- [Live proof and receipts](LIVE_PROOFS.md)
