# Exercise 07 — Hash Table (Dictionary)

## What you'll learn
- How key-value pairs work
- Using Python's `dict`
- Building your own simple hash table from scratch

## Your task

This exercise has **two parts**:

1. **Part A** — Use Python's built-in `dict` to solve practical problems (functions at the top of `solution.py`)
2. **Part B** — Implement a basic `HashTable` class using a list of buckets internally

## How to run the tests

```bash
pytest
```

## Hints

### Part A
- `dict.get(key, default)` returns a default value if the key doesn't exist
- You can iterate over a dict: `for key, value in d.items():`

### Part B
- A simple hash function: `hash(key) % num_buckets`
- Each bucket can be a list of `(key, value)` pairs (to handle collisions)
- To find a key: hash it, go to that bucket, search inside the bucket
