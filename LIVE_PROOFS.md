# StudioNet verification

Deployment and measurement finalized with validator majority agreement. The deployed code matched the published contract. The measurement receipt contained the complete pinned observer log and all three expected readings.

| Operation | Receipt | Agree votes |
| --- | --- | ---: |
| Deployment | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0xd42dd3aab6f143579b80f4a0821a6697e211962876cf0d9c5e8a126b0ddf75b0) | 3 |
| Measure exposure | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x6ff509957a40786978e3cf34c08c2fc9368ec1a854a8ec9fab9c8680603ec578) | 3 |

The signal was recorded at 0, 8, and 2 points at minutes 0, 4, and 10. The linearly interpolated signal crossed five points at minutes 5/2 and 7. It exceeded that level for 9/2 minutes. The rising and falling portions contributed 9/4 and 9/2 point-minutes, totaling 27/4 point-minutes.

Run `npm ci` and `node scripts/live.mjs --verify-only` to recheck the two receipts, deployed source and exact measurement.

- [Deployed contract](https://explorer-studio.genlayer.com/address/0xfD75717cBe5a698e1031Ce16a6A206b9281ee48D)
- [Exact deployed source](https://github.com/ehsandto/threshold-exposure/blob/2fe0d38fdd43091c257c670f9117228d47d1c4ab/contracts/ThresholdExposure.py)
- [Complete evidence, result, and receipts](PROOFS.json)
