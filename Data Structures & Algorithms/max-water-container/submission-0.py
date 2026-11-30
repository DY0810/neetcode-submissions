class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        best = 0
        while l < r:
            if heights[l] <= heights[r]:
                best = max(best, heights[l] * (r - l))
                l += 1
            elif heights[l] > heights[r]:
                best = max(best, heights[r] * (r - l))
                r -= 1

        return best