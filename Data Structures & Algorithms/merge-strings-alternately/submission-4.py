# Two Pointers - 2
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        first = 0
        second = 0
        mergedStr = []

        l1 = len(word1)
        l2 = len(word2)

        while first < l1 or second < l2:
            if first < l1:
                mergedStr.append(word1[first])
                first += 1
            if second < l2:
                mergedStr.append(word2[second])
                second += 1
        
        return "".join(mergedStr)
        

        