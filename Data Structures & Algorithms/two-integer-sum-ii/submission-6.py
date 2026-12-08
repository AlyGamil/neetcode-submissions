class Solution:
    def twoSum(self, numbers: List[int], target: int) -> list[int]:
        l, r = 0, len(numbers) - 1
        while l < r:
            summation = numbers[l] + numbers[r]
            if summation == target:
                return [l + 1, r + 1]
            if summation < target:
                l += 1
            else:
                r -= 1