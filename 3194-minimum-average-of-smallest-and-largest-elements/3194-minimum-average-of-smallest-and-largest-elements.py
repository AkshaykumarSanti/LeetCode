class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        nums.sort()

        i = 0
        j = len(nums) - 1
        result = float("inf")

        while i < j:
            avg = (nums[i] + nums[j]) / 2
            result = min(result, avg)

            i += 1
            j -= 1
        
        return result