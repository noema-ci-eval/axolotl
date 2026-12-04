"""Shared dataset config snippets for e2e tests.

This module exists to avoid pylint R0801 "similar lines" across test files.
"""

DATASETS_ALPACA_TRAIN_10PERCENT = [
    {
        "path": "tatsu-lab/alpaca",
        "type": "alpaca",
        "split": "train[:10%]",
    },
]
