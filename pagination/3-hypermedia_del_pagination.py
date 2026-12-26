#!/usr/bin/env python3
"""Provide deletion-resilient hypermedia pagination."""

import csv
import math
from typing import List, Dict


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the original and indexed dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Load and return the cached dataset without the CSV header."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]

            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset indexed by its original row positions."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()

            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }

        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None,
                        page_size: int = 10) -> Dict:
        """Return a page of data while skipping deleted dataset rows.

        Args:
            index: The original index at which pagination starts.
            page_size: The requested number of rows per page.

        Returns:
            A dictionary containing data and pagination metadata.

        Raises:
            AssertionError: If the index or page size is invalid.
        """
        indexed_data = self.indexed_dataset()
        total_items = len(self.dataset())

        if index is None:
            index = 0

        assert type(index) is int and 0 <= index < total_items
        assert type(page_size) is int and page_size > 0

        data = []
        current_index = index

        while len(data) < page_size and current_index < total_items:
            if current_index in indexed_data:
                data.append(indexed_data[current_index])

            current_index += 1

        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": current_index
        }

