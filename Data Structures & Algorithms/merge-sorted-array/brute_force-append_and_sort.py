# Brute force
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        lst1 = []
        for i in range(m):
            lst1.append(nums1[i])
        for i in range(n):
            lst1.append(nums2[i])

        lst1.sort()

        for i in range(m+n):
            nums1[i] = lst1[i]
        
        print(nums1)
        return
                    
