class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l = len(nums)
        window = set()
        leftmost = 0

        for i in range(l):
            if len(window) > k:
                window.remove(nums[leftmost])
                leftmost += 1
            if nums[i] in window:
                return True
            window.add(nums[i])
        
        return False


        