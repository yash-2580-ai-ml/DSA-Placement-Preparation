class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}

        for i,n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff],i]

            prevMap[n] = i
        
        return


        # n = len(nums)

        # if n < 2:
        #     return []
             
        # current_sum = 0
        # for first in range(n-1):
        #     for second in range(first+1,n):
        #         current_sum = nums[first] + nums[second]

        #         if current_sum == target:
        #             return [first,second]

        # return []