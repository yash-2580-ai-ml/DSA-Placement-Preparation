class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        min = 0
        max = len(nums) - 1
        found_index = -1
        while min <= max:
            mid = min + (max-min) // 2
            if nums[mid] == target:
                found_index = mid
                break
            elif nums[mid] < target:
                min = mid + 1
            else:
                max = mid - 1 
        if found_index == -1:
            return min
                
        return found_index      
                    

            