# Brute Force
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        lst1 = []
        for i in s:
            if i.isalnum():
                lst1.append(i)
        
        lst2 = []
        for j in s[::-1]:
            if j.isalnum():
                lst2.append(j)
        print(lst1)
        print(lst2)
        for i in range(len(lst1)):
            if lst1[i] != lst2[i]:
                return False
        
        return True
        