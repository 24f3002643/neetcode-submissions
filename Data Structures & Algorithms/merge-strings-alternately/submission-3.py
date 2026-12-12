# Two Pointers
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        first = 0
        second = 0
        mergedStr = []

        while first < len(word1) and second < len(word2):
            mergedStr.append(word1[first])
            mergedStr.append(word2[second])
            first += 1
            second += 1
            if first == len(word1):
                mergedStr.extend(word2[second:])
            if second == len(word2):
                mergedStr.extend(word1[first:])

        return "".join(mergedStr)