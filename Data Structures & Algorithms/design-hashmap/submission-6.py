class MyHashMap:
    EMPTY = -1
    DELETED = -2

    def __init__(self):
        # Prime, about 2x the maximum number of operations
        self.size = 20011
        self.keys = [self.EMPTY] * self.size
        self.values = [0] * self.size

    def _find(self, key: int) -> int:
        """Return the index of key, or -1 if absent."""
        i = key % self.size
        while self.keys[i] != self.EMPTY:
            if self.keys[i] == key:
                return i
            i = (i + 1) % self.size
        return -1

    def put(self, key: int, value: int) -> None:
        i = key % self.size
        first_deleted = -1

        while self.keys[i] != self.EMPTY:
            if self.keys[i] == key:
                self.values[i] = value
                return
            if self.keys[i] == self.DELETED and first_deleted == -1:
                first_deleted = i
            i = (i + 1) % self.size

        # Key is absent: reuse a deleted slot if one was passed
        if first_deleted != -1:
            i = first_deleted
        self.keys[i] = key
        self.values[i] = value

    def get(self, key: int) -> int:
        i = self._find(key)
        return self.values[i] if i != -1 else -1

    def remove(self, key: int) -> None:
        i = self._find(key)
        if i != -1:
            self.keys[i] = self.DELETED