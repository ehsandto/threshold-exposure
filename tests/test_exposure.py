import hashlib
import json
import re
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fixtures/observer-log.txt").read_bytes()
PATH = "ehsandto/threshold-exposure/" + "a" * 40 + "/fixtures/observer-log.txt"
DIGEST = hashlib.sha256(SOURCE).hexdigest()
SAMPLES = [[0, 0], [4, 8], [10, 2]]


@pytest.fixture
def exposure(direct_deploy):
    contract = direct_deploy(str(ROOT / "contracts/ThresholdExposure.py"))
    return contract, sys.modules[type(contract._instance).__module__]


def mock(vm, samples=SAMPLES, *, modified=False):
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + PATH) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {},
                                     "body": SOURCE + (b" " if modified else b"")},
    })
    vm.mock_llm(".*THRESHOLD EXPOSURE LOG.*", json.dumps({"samples": samples}))


def test_fractional_crossings_and_exact_area(exposure, direct_vm):
    contract, _ = exposure
    mock(direct_vm)
    record = contract.measure(PATH, DIGEST, 5)
    assert direct_vm.run_validator()
    assert record["source"].encode() == SOURCE
    assert record["samples"] == SAMPLES
    assert record["duration"] == [9, 2]
    assert record["excess"] == [27, 4]
    assert record["segments"] == [
        {"start": [5, 2], "end": [4, 1], "excess": [9, 4]},
        {"start": [4, 1], "end": [7, 1], "excess": [9, 2]},
    ]


def test_validator_compares_exact_samples_and_source(exposure, direct_vm):
    contract, _ = exposure
    mock(direct_vm)
    contract.measure(PATH, DIGEST, 5)
    mock(direct_vm, SAMPLES[::-1])
    assert direct_vm.run_validator()
    mock(direct_vm, [[0, 0], [4, 9], [10, 2]])
    assert not direct_vm.run_validator()
    mock(direct_vm, modified=True)
    assert not direct_vm.run_validator()


def test_only_strict_excess_counts(exposure):
    _, module = exposure
    assert module.measure_exposure([[0, 5], [2, 5], [3, 7], [4, 7], [5, 5]], 5) == {
        "duration": [3, 1], "excess": [4, 1],
        "segments": [
            {"start": [2, 1], "end": [3, 1], "excess": [1, 1]},
            {"start": [3, 1], "end": [4, 1], "excess": [2, 1]},
            {"start": [4, 1], "end": [5, 1], "excess": [1, 1]},
        ],
    }
    assert module.measure_exposure(SAMPLES, 8) == {"duration": [0, 1], "excess": [0, 1], "segments": []}


def test_ambiguity_and_duplicate_timestamps(exposure, direct_vm):
    contract, _ = exposure
    mock(direct_vm, None)
    result = contract.measure(PATH, DIGEST, 5)
    assert result["status"] == "UNRESOLVED"
    assert "duration" not in result
    mock(direct_vm, [[0, 0], [4, 8], [4, 9]])
    with direct_vm.expect_revert("Observer log acquisition or interpretation failed"):
        contract.measure(PATH, DIGEST, 5)
