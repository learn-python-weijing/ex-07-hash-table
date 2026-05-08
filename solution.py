# Exercise 07 — Hash Table (Dictionary)

# ── Part A: Using Python's built-in dict ──────────────────────────────────────

def word_count(text):
    """Count how many times each word appears in text.
    Return a dict like {"hello": 2, "world": 1}.
    Treat words as lowercase, split by spaces.
    """
    pass


def most_frequent(text):
    """Return the most frequently occurring word in text.
    If there's a tie, return any one of them.
    """
    pass


def invert_dict(d):
    """Swap keys and values. Assume all values are unique.
    Example: {"a": 1, "b": 2} -> {1: "a", 2: "b"}
    """
    pass


# ── Part B: Implement a basic HashTable class ─────────────────────────────────

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _hash(self, key):
        """Return a bucket index for the given key."""
        pass

    def set(self, key, value):
        """Insert or update a key-value pair."""
        pass

    def get(self, key):
        """Return the value for a key.
        Raise KeyError if key is not found.
        """
        pass

    def delete(self, key):
        """Remove a key-value pair.
        Raise KeyError if key is not found.
        """
        pass

    def keys(self):
        """Return a list of all keys."""
        pass
