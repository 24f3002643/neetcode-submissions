# Boolean Array with linear probing
class MyHashMap:

    def __init__(self):
        self.size = 10_000
        self.mappings = [['EMPTY',-1] for i in range(self.size+1)]
        # "EMPTY" denotes that the location is empty from start
        # "REMOVED" denotes that the location is empty, after a key has been removed from here
        

    def put(self, key: int, value: int) -> None:
        # calculating the bucket index
        index = key % self.size 

        # Here, put can be two operation : 
        # first, updating the value of a key, if the key exists.
        # second, adding the key to hash map, if key does not exists
        # flag and flag_index is used to track the first empty slot, where the content will be added, if the key does not exist
        
        # flag allows to record only the first empty index
        flag = False 
        # flag_index will record first empty index
        flag_index = index
        # to keep track of iteration
        counter = 0
        # while loop till all the indices are iterated
        while counter <= self.size:
            # increment the counter
            counter += 1
            # if the current index contains the key, then update the value
            if self.mappings[index][0] == key:
                self.mappings[index][1] = value 
                return
            # To record the first empty index.
            if flag == False:
                # checking if the index is empty, either after removing the key ("REMOVED"), or empty from start ("START")
                if self.mappings[index][0] in ["EMPTY", "REMOVED"]:
                    # set flag = True, so that this section does not get executed next time
                    flag = True
                    # recording th current empty index
                    flag_index = index
            # incrementing the index
            index = (index+1) % self.size
        # loop termintaed, that means the key does not exist in the hash map
        # so the key needs to be added, only if a slot was empty
        if flag == True:
            self.mappings[flag_index] = [key, value]
        

    def get(self, key: int) -> int:
        # calculating the bucket index
        index = key % self.size

        # if calculated index contains the key, return its value
        if self.mappings[index][0] == key:
            return self.mappings[index][1]
        elif self.mappings[index][0] == "EMPTY":
            return -1
        else:
            # counter to keep track of iteration
            counter = 0

            # while loop till the all the indices are iterated
            while counter <= self.size:
                # incrementing the counter
                counter += 1
                # incrementing the index
                index = (index + 1) % self.size
                # skipping the index from which a key has been removed ("REMOVED" label)
                if self.mappings[index][0] == "REMOVED":
                    continue
                # if index empty from start is encountered("EMPTY" label), it means the key does not exist in the hash map
                elif self.mappings[index][0] == "EMPTY":
                    return -1
                # if the current index contain the key, return its value
                elif self.mappings[index][0] == key:
                    return self.mappings[index][1]
            # loop terminated, that means none of indices are empty from start, and the key does not exist
            return -1

    def remove(self, key: int) -> None:
        # calculating the bucket index
        index = key % self.size
        
        # if current index contains the key, mark it as empty ("REMOVED" label)
        if self.mappings[index][0] == key:
            self.mappings[index][0] = "REMOVED"
            return
        elif self.mappings[index][0] == "EMPTY":
            return
        else:
            # counter to keep track of iteration
            counter = 0
            while counter <= self.size:
                # incrementing the counter
                counter += 1
                # incrementing the index
                index = (index + 1) % self.size

                # if current index is "REMOVED", skip that index
                if self.mappings[index][0] == "REMOVED":
                    continue
                # if current index is "EMPTY", that key does not exist
                if self.mappings[index][0] == "EMPTY":
                    return
                # if current index contains the key, mark it as empty ("REMOVED" label)
                elif self.mappings[index][0] == key:
                    self.mappings[index][0] = "REMOVED"
                    return
            
            # loop terminated, that means the key does not exist
            return

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)