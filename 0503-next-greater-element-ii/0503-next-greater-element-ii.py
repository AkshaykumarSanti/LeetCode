class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        maxi = 0
        res = []

        for i in range(len(nums)):
            maxi = -1
            for j in range(1, len(nums)):
                idx = (i + j) % len(nums)

                if nums[idx] > nums[i]:
                    maxi = nums[idx]
                    break
            
            res.append(maxi)

        return res