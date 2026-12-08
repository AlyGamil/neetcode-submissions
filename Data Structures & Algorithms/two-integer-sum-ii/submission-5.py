class Solution:
    def twoSum(self, numbers: List[int], target: int) -> list[int]:
        l, r = 0, 1
        while True:
            if numbers[l] + numbers[r] < target:
                if r + 1 < len(numbers):
                    r += 1
                else:
                    l += 1
                continue

            while numbers[l] + numbers[r] > target:
                r -= 1
            if numbers[l] + numbers[r] == target:
                return [l + 1, r + 1]
            l += 1