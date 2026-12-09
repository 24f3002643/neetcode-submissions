# Linked list chaining
class Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.next = None

class MyHashMap:

    def __init__(self):
        self.size = 10_000
        self.hash_table = [Node() for i in range(self.size)]

    def put(self, key: int, value: int) -> None:
        bucket_idx = key % self.size
        print(bucket_idx, key, value)
        print(len(self.hash_table))
        temp = self.hash_table[bucket_idx]
        # while temp is not None:
        #     if temp.key == key:
        #         temp.value = value
        #         return
        #     if temp.next is None:
        #         temp.next = Node(key, value)
        #         return
        #     temp = temp.next
        while temp.next is not None:
            if temp.next.key == key:
                temp.next.value = value
                return
            temp = temp.next
        temp.next = Node(key, value)

    def get(self, key: int) -> int:
        bucket_idx = key % self.size
        temp = self.hash_table[bucket_idx]
        while temp is not None:
            if temp.key == key:
                return temp.value
            temp = temp.next
        return -1
        

    def remove(self, key: int) -> None:
        bucket_idx = key % self.size 
        temp = self.hash_table[bucket_idx]
        while temp.next is not None:
            if temp.next.key == key:
                temp.next = temp.next.next
                return
            temp = temp.next
            

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
