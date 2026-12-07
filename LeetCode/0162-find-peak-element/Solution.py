class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        low: int = 0
        high: int = len(nums) - 1

        while low < high:

            mid: int = low + (high - low)//2

            if nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid

        return low