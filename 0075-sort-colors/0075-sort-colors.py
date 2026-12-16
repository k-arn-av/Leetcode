class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zerotrack=0
        twotrack=len(nums)-1
        read=0
        while read<=twotrack:
            if nums[read]==0:
                nums[read],nums[zerotrack]=nums[zerotrack], nums[read]
                read+=1
                zerotrack+=1
            elif nums[read] == 2:
                nums[read],nums[twotrack]=nums[twotrack], nums[read]
                twotrack-=1
                
            else:
                read+=1


            
                

        