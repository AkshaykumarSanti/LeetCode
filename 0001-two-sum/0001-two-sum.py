class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        
        for i in range(len(nums)):
            j = target - nums[i]
            if j in h:
                return [h[j],i]
            else:
                h[nums[i]] = i