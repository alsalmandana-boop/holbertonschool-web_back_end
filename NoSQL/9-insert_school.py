#!/usr/bin/env python3
"""Module for inserting a document into a MongoDB collection."""


def insert_school(mongo_collection, **kwargs):
    """Insert a new document and return its ID."""
    return mongo_collection.insert_one(kwargs).inserted_id
