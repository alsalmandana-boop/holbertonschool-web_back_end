#!/usr/bin/env python3
"""Provide a helper function for calculating pagination indexes."""

from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for a given page.

    Args:
        page: The page number, starting from 1.
        page_size: The number of items per page.

    Returns:
        A tuple containing the start and end indexes.
    """
    start = (page - 1) * page_size
    end = page * page_size

    return (start, end)
