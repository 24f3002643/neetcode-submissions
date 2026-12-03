class MyHashSet:

    def __init__(self):
        self.buckets = [0 for i in range(31251)]

    def add(self, key: int) -> None:
        bucket_idx = key // 32
        bit_pos = key % 32

        self.buckets[bucket_idx] |= 1 << bit_pos
        

    def remove(self, key: int) -> None:
        bucket_idx = key // 32
        bit_pos = key % 32

        self.buckets[bucket_idx] &= ~(1 << bit_pos)

    def contains(self, key: int) -> bool:
        bucket_idx = key // 32
        bit_pos = key % 32

        return (self.buckets[bucket_idx] & (1 << bit_pos)) != 0
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
