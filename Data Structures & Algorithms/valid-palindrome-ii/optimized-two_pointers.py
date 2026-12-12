# Optimized - Two Pointers
class Solution:
    def validPalindrome(self, s: str) -> bool:
        start = 0
        end = len(s) - 1
        while start < end:
            if s[start] != s[end]:
                if self.isPalindrome(s, start+1, end) or self.isPalindrome(s, start, end-1):
                    return True
                else:
                    return False
            start += 1
            end -= 1
        return True
    
    def isPalindrome(self, s, start, end):
        while start < end:
            if s[start] != s[end]:
                return False
            start += 1
            end -= 1
        return True

