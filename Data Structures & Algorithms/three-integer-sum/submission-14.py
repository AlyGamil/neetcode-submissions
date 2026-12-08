class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        results = []
        for i in range(len(nums)):
            l = i + 1
            r = len(nums) - 1
            while l < r:
                if nums[r] == -(nums[l] + nums[i]):
                    if [nums[i], nums[l], nums[r]] not in results:
                        results.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    continue
                if nums[r] < -(nums[l] + nums[i]):
                    l += 1
                    continue
                if nums[r] > -(nums[l] + nums[i]):
                    r -= 1

        return results