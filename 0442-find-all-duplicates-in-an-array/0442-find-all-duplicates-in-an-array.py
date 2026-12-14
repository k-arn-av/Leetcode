class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        hsh=set()
        res=[]
        for i in range(len(nums)):
            if nums[i] in hsh:
                res.append(nums[i])
            else:
                hsh.add(nums[i])
        return res

        