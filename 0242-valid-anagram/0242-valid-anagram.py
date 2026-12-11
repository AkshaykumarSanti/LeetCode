class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h1 = {}
        h2 = {}

        if len(s) != len(t):
            return False
            
        for i in s:
            if i in h1:
                h1[i] = h1[i] + 1
            else:
                h1[i] = 1
        
        for i in t:
            if i in h2:
                h2[i] = h2[i] + 1
            else:
                h2[i] = 1
        
        for i in h1:
            if i not in h2:
                return False
            elif h1[i] != h2[i]:
                return False
        return True 