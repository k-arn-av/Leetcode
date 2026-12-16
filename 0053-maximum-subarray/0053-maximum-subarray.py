class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        runningSum=0
        maxsum= float("-inf")
        
        for i in range(len(nums)):
            runningSum+=nums[i]
            maxsum=max(maxsum, runningSum)
            if runningSum<0:
                runningSum=0

        return maxsum