class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
             # nums.sort()
        # n = int(len(nums) / 2)
        # return nums[n]

        freq = {}
        max_freq = 0
        max_freq_index = 0

        for i in nums:
            if i in freq : 
                freq[i] +=1
            else:
                freq[i] = 1

        for i, data in freq.items():
            print( i , "  - " , data)
            if data >= max_freq:
                max_freq = data
                max_freq_index = i

        return max_freq_index

        
        