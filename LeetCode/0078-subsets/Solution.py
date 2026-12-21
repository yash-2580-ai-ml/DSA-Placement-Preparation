class Solution:
    def generate(self, start: int, nums: List[int], current: List[int], answer: List[List[int]]) ->None:
        answer.append(current.copy())
 
        # Try every candidate available after start.
        for index in range(start, len(nums)):
            current.append(nums[index])
            self.generate(index + 1, nums, current, answer)
            current.pop()
 
    # Generate the power set using backtracking.
    def subsets(self, nums: List[int]) -> List[List[int]]:
        answer: List[List[int]] = []
        current: List[int] = []
        self.generate(0, nums, current, answer)
        return answer
        