class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        first = m - 1  # pointer for valid elements of nums1
        second = n - 1  # pointer for elements of nums2
        index = m + n - 1  # pointer to place the element in final sorted position

        # The  approach followed is filling the largest value from the end
        # In this approach, when the elements from nums2 is placed in nums1, 
        # then the nums1 is in descending order, and loop should terminate
        while second >= 0: 
            if first >=0: # handles the situation when elements in nums2 are smallest
                if nums2[second] > nums1[first]:
                    nums1[index] = nums2[second]
                    second -= 1
                    index -= 1
                else:
                    nums1[index] = nums1[first]
                    first -= 1
                    index -= 1
            else:
                nums1[index] = nums2[second]
                second -= 1
                index -= 1
        return


# CLEANED VERSION
# Two Pointer Approach
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        first = m - 1
        second = n - 1
        index = m + n - 1
        while second >= 0:
            if first >=0 and nums1[first] > nums2[second]:
                nums1[index] = nums1[first]
                first -= 1
            else:
                nums1[index] = nums2[second]
                second -= 1
            index -= 1
        return

            
        

        
