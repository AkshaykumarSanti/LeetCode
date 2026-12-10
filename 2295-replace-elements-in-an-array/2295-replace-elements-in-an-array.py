class Solution:
    def arrayChange(self, nums: list[int], oper: list[list[int]]) -> list[int]:
        h = {}

        for i in range(len(nums)):
            h[nums[i]] = i
        
        for old, new in oper:
            idx = h[old]

            nums[idx] = new

            h[new] = idx
            del h[old]

        return nums