class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros_counter = nums.count(0)
        if zeros_counter > 1:
            return [0] * len(nums)
        product = 1
        for i in nums:
            if i:
                product *= i

        result = []
        for i in range(len(nums)):
            if zeros_counter:
                if not nums[i]:
                    result.append(product)
                else:
                    result.append(0)
            else:
                result.append(int(product / nums[i]))
        return result
