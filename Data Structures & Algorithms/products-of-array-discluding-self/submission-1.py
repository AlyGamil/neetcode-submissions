class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros_counter = 0
        product = 1
        for i in nums:
            if i:
                product *= i
            else:
                zeros_counter += 1

        for i in range(len(nums)):
            if zeros_counter == 1:
                return [product if not i else 0 for i in nums]

            elif zeros_counter > 1:
                return [0] * len(nums)
        return [product // nums[i] for i in range(len(nums))]