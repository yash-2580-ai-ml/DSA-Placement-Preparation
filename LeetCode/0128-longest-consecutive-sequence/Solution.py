class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        prevMap = set(nums)
        longest = 0
        

        for i in prevMap:
            if i-1 not in prevMap:
                count = 1
                current = i

                while current + 1 in prevMap:
                    current += 1
                    count += 1

                longest = max(longest,count)

        return longest
        
        
        
        
        # nums.sort()
        # prevMap = {}
        # sum = 0
        # longest = 0
        # for n,i in enumerate(nums):
        #     if n == 0 or i != nums[n-1]:
        #         if n == 0 or i != nums[n-1] + 1:
        #             current = 1
        #         else:
        #             current += 1

        #         longest = max(longest,current)
        # return longest