class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (hi - lo) // 2 + lo
            if nums[mid] < nums[mid - 1]:
                return nums[mid]
            elif nums[mid] < nums[hi]:
                hi = mid - 1
            elif nums[mid] > nums[hi]:
                lo = mid + 1
        
        return nums[mid]