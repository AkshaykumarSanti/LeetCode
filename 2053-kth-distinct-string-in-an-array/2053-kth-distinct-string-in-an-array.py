class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h = {}

        for i in arr:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1
        
        count = 0

        for i in h:
            if h[i] == 1:
                count += 1
            
            if count == k:
                return i
        
        return ""