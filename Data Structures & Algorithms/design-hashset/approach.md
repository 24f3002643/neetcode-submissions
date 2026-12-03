# Design Hashset
- Hashset is mainly used for fast lookup, with O(1) lookup time.
- Approaches :
    - Brute Force : Dynamic Array
    - Optimized :
        - Boolean Array
        - Linked list chaining
        - BST chaining
        - Bit manipulation

## Brute Force

### Dynamic Array
- Use dynamic array to store the key.
- To add the key, first search if the key already exists using linear search. If yes, then don't add, else add to the array.
- To remove the key, first search if the key already exists using linear search. If yes, then remove it, else don't do annything.
- To search if key exists, do a linear search.
- Time Complexity : O(n), where n is the number of unique keys.
- Space Complexity : O(n), where n is the number of unique keys.


Problem in this approach :
- This approach beats the whole purpose of hashset of providing O(1) lookup time.

## Optimized Approach
### Boolean Array
- Take a array of size equal to maximum size of set, with all value initialized to False.
- False denotes the key not present in the set, and True denotes the key is present in the set.
- To add an key, set the value at that index to True.
- To remove an key, set the value at that index to False.
- To search whether the key exists in the set, check whether the value at that index is True or False, and return accordingly.
- Time Complexity : O(1)
- Space Complexity : O(1000000)

Problem in this approach:
- Though the lookup time is O(1), but this approach reserves memory for those keys, which do not exists.

### Linked List Chaining
- Use a boolean array with limited size, and provide a way to map each key to one of the index (modulo size).
- For each index, all the keys assigned to this index is chained in the linked list.
- So, this is how a key add happens:
    - first key is divided by the size. The remainder is the index.
    - At that index, the linked list is traversed.
    - If the key does not exists, add the key at the end of the linked list.
- Time Complexity : O(n/k), where k is the size of the boolean array, and n is the total number of keys. Suppose all the keys get mapped to same index, so the length of linked list will become (n/k).
- Space Complexity : O(k+m), where k is the size of the boolean array, and m is the number of unique keys. All the nodes in the linked list across all index will be equal to number of unique keys.


Problem in this approach :
- Lookup time of hash set is O(n/k).

### BST Chaining
- Similar to the linked list chaining, but instead of linked list, a binary search tree is used.
- This makes the time complexity : O(log(n/k))
- There can be two variation :
    - binary search tree
    - AVL tree
- Binary search tree implementation :
    - Time Complexity : O(log(n/k)) on average, and in worst case, it will become O(n/k), when the bst flattens out.
    - Space Complexity : O(m+k), same as linked list one.
- AVL tree implementation :
    - Time complexity : O(log(n/k)) in all cases
    - Space complexity : O(m+k), same as linked list one.
    
### Bit Manipulation
- Note that the integer is of 32 bits, i.e. 32 one's.
- In place of linked list or bst, these bits can be used to represent a key.
- So key idea is to keep the size of set such that each index contains only 32 keys, i.e. 1,000,000 / 32 = 31,250
- Now for each key, two values will be calculated :
    - bucket_idx (bucket index) : key // 32 (to which index , will this key go)
    - bit_pos : key % 32 (what is the bit position of this key)
- For add : Left Shift the 1 to that bit_pos , and do Bit OR-wise operation with bucket_idx 32 bits.
- For remove : Left Shift the 1 to that bit_pos and then invert it, and then do Bit AND-wise operation with bucket_idx 32 bits.
- For search: Left shift the 1 to that bit_pos and do Bit AND-wise operation with bucket_idx 32 bits (If key does not exist, this operation will make the bits zero). If the result is not zero, then the key exists.
- Time Complexity : O(1), because O(1) for accessing the integer at a given bucket index, and O(1) for bit manipulation.
- Space Complexity : O(31251) [0 index and 31,250 indices].



