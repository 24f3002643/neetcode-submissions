# Optimized - One Pointer
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        if not word1:
            return word2
        if not word2:
            return word1
        
        l1 = len(word1)
        l2 = len(word2)
        l = max(l1, l2)
        

        lst3 = []
        for i in range(l):
            if i < l1:
                lst3.append(word1[i])
            if i < l2:
                lst3.append(word2[i])
        return "".join(lst3)
