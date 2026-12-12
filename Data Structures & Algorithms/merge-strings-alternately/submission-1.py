# Brute Force
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # if not word1:
        #     return word2
        # if not word2:
        #     return word1
        lst1 = []
        lst2 = []
        
        for i in word1:
            lst1.append(i)
        
        for i in word2:
            lst2.append(i)
        
        l1 = len(word1)
        l2 = len(word2)
        l = min(l1, l2)

        lst3 = []
        i = 0
        flag = False
        while not flag:
            lst3.append(lst1[i])
            lst3.append(lst2[i])
            i += 1

            if i == l1:
                lst3.extend(lst2[i:])
                flag = True
            if i == l2:
                lst3.extend(lst1[i:])
                flag = True
        
        return "".join(lst3)