class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums) 

        l, r = 0, n-1 
        res = float('inf')

        if nums[l] <= nums[r]:
            return nums[l]
        while l <= r:
            mid = (l + r)//2
            res = min(res, nums[mid]) 
            if nums[r] < nums[mid]:
                # left half is sorted  
                l = mid + 1 
            else:
                
                r = mid - 1 

        return res 