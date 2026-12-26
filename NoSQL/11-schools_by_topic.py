#!/usr/bin/env python3
"""Module for finding schools by a specific topic."""


def schools_by_topic(mongo_collection, topic):
    """Return a list of schools teaching the specified topic."""
    return list(mongo_collection.find({"topics": topic}))
