class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        p1, p2, p3 = 0, 1, len(nums) - 1
        res = []
        nums.sort()

        while p1 < len(nums) - 2:

            target = 0 - nums[p1]
            
            while p2 < p3:
                tgth = nums[p2] + nums[p3]
                if tgth < target:
                    p2 += 1
                elif tgth > target:
                    p3 -= 1
                else:
                    res.append([nums[p1], nums[p2], nums[p3]])
                    p2 += 1
                    p3 -= 1
    
            p1 += 1
            p2 = p1 + 1
            p3 = len(nums) - 1
        
        seen = set()

        for triplets in res:
            triplets.sort()
            seen.add(tuple(triplets))

        return list(seen)