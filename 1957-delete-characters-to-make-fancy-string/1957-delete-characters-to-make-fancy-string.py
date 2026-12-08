class Solution:
    def makeFancyString(self, s: str) -> str:
        count = 0
        res = ""
        prev = ""

        for i in s:
            if i == prev:
                count += 1
            else:
                count = 1
            
            if count <= 2:
                res += i
            
            prev = i
        
        return res