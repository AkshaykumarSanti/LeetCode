class Solution:
    def isHappy(self, n: int) -> bool:
        a = []

        while n != 1:
            sum = 0
            while n != 0:
                r = n % 10
                n = n // 10
                sum += r * r
            
            if sum in a:
                return False
            else:
                a.append(sum)
            
            n = sum
        
        if n == 1:
            return True