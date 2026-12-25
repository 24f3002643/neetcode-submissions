# Brute Force - Set Data Structure
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        s = set(nums)
        s = sorted(s)
        l = len(s)

        for i in range(l):
            nums[i] = s[i]

        return l
