# Brute Force
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        nums1 = []
        l = len(nums)

        for i in range(l):
            count = 0
            for j in range(i+1, l):
                if nums[i] == nums[j]:
                    count += 1
                if count >= 1:
                    break
            if count == 0:
                nums1.append(nums[i])



        l1 = len(nums1)
        for i in range(l1):
            nums[i] = nums1[i]

        return l1     