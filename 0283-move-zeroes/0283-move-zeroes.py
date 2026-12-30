class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        Lptr = 0
        Rptr = 0

        while Rptr != (len(nums)):
        # for i in range((len(nums) - 1)):
            if nums[Rptr] != 0 :
                temp = nums[Rptr]
                nums[Rptr] = nums[Lptr]
                nums[Lptr] = temp
                Rptr += 1
                Lptr += 1
            # elif Lptr == 0 :
            #     Lptr -= 1
            else:
                Rptr +=1
            



        