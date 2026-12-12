# Brute Force
class Solution:
    def validPalindrome(self, s: str) -> bool:
        length = len(s)
        
        for i in range(length):
            if self.isPalindrome(s[:i]+s[i+1:]):
                return True
        return False


    def isPalindrome(self, s):
        lst1 = []
        lst2 = []
        length = len(s)
        for i in range(length):
            lst1.append(s[i])
            lst2.append(s[length-i-1])
        
        for i in range(length):
            if lst1[i] != lst2[i]:
                return False
        
        return True
