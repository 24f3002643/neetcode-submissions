class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l = len(nums)
        window = set()
        leftmost = 0

        for i in range(l):
            if nums[i] in window:
                return True
            window.add(nums[i])
            if len(window) > k:
                window.discard(nums[leftmost])
                leftmost += 1
        
        return False


        