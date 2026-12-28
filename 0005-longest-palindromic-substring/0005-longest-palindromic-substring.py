class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans = ""
        
        for i in range(len(s)):
            x = ""
            for j in range(i, len(s)):
                x = x + s[j]

                if len(x) > len(ans) and x == x[::-1]:
                    ans = x
        
        return ans