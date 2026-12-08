class MyHashMap:

    def __init__(self):
        self.size = 10_000
        self.map = [None] * self.size
        self.deleted = object()
        self.count = 0
        self.total = 0

    def resize(self):
        old_map = self.map
        self.size *= 2
        self.map = [None] * self.size
        self.count = 0
        self.total = 0

        for item in old_map:
            if item is not None and item != self.deleted:
                self.insert(item[0], item[1])

    def insert(self, key, value):
        index = key % self.size

        while self.map[index] is not None and self.map[index] != self.deleted:
            if self.map[index][0] == key:
                self.map[index] = (key, value)
                return
            index = (index + 1) % self.size

        self.map[index] = (key, value)
        self.count += 1
        self.total += 1

    def contains(self, key, value):
        index = key % self.size

        while self.map[index] is not None:
            if self.map[index] != self.deleted and self.map[index][0] == key:
                return True
            index = (index + 1) % self.size
        
        return False

    def put(self, key: int, value: int) -> None:
        index = key % self.size
        if self.contains(key, value):
            self.insert(key, value)
            return
        
        if (self.total / self.size) > 0.7:
            self.resize()
        self.insert(key, value)

    def get(self, key: int) -> int:
        index = key % self.size
        while self.map[index] is not None:
            if self.map[index] != self.deleted and self.map[index][0] == key:
                return self.map[index][1]
            index = (index + 1) % self.size
        
        return -1

    def remove(self, key: int) -> None:
        index = key % self.size
        while self.map[index] is not None:
            if self.map[index] != self.deleted and self.map[index][0] == key:
                self.map[index] = self.deleted
                return
            index = (index + 1) % self.size
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)