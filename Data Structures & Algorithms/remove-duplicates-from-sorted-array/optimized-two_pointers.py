class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        current = 0  # pointer for current element
        next = 1  # pointer for next element
        l = len(nums)
        count = 1

        while next < l:
            if nums[current] == nums[next]:
                next += 1
            else:
                current += 1
                nums[current] = nums[next]
                next += 1
                count += 1
        
        return count
