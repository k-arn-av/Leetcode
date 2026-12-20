from collections import Counter
class Solution:
    def findLonely(self, nums: list[int]) -> list[int]:
        res=[]
        hsh=Counter(nums)

        for i in range(len(nums)):

            if hsh.get(nums[i],0)<2 and nums[i]-1 not in hsh and nums[i]+1 not in hsh:
                res.append(nums[i])
            
        return res




        