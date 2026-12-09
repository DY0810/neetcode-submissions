class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if h == len(piles):
            return max(piles)
        
        lo, hi = 1, max(piles)

        while lo < hi:
            mid = (hi - lo) // 2 + lo
            time = sum((p + mid - 1) // mid for p in piles)
            
            if time <= h:
                hi = mid
            else:
                lo = mid + 1
        return lo