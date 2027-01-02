class Solution:
    def sortColors(self, nums):
        min_n = 0
        length = len(nums)
        temp = 0 

        for i in range(len(nums)):
            min_n = i
            for j in range(length - 1 , i , -1):

                if nums[j] < nums[min_n]:
                    nums[min_n] , nums[j] = nums[j] , nums[min_n]

            
            nums[min_n] , nums[i] = nums[i] , nums[min_n]
                    
        return nums
        
        