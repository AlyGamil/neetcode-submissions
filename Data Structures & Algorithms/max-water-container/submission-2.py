class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = lambda i, j: min(heights[i], heights[j]) * (j - i)
        max_area = 0
        l, r = 0, len(heights) - 1
        while l < r:
            max_area = max(max_area, area(l, r))
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return max_area