from __future__ import annotations

from typing import Any


def remove_none_values(obj: Any) -> Any:
    """Recursively remove any `None` values from mapping/list structures.

    This helper exists to avoid duplicated implementations across the codebase
    and to keep pylint's duplicate-code checks happy.
    """

    if hasattr(obj, "items"):
        return {k: remove_none_values(v) for k, v in obj.items() if v is not None}
    if isinstance(obj, list):
        return [remove_none_values(elem) for elem in obj]
    return obj
