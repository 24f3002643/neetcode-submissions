# Optimized two pointers
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        current = 0
        count = 1

        for next in range(1,len(nums)):
            if nums[current] != nums[next]:
                current += 1
                nums[current] = nums[next]
                count += 1
        
        return count
            