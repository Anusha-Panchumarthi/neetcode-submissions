class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n1, n2 = len(nums1), len(nums2) 

        if n1 > n2: 
            nums1, nums2 = nums2, nums1 
        
        n1, n2 = len(nums1), len(nums2)
        l, r = -1, n1 - 1 
        target = (n1 + n2)//2
        idx = 0 
        while l <= r: 
            mid =(l + r)//2
            mid1 = target - mid - 2 

            left1 = nums1[mid] if mid >= 0 else float('-inf')
            right1 = nums1[mid + 1] if mid + 1 < n1 else float('inf')
            left2 = nums2[mid1] if mid1 >= 0 else float('-inf')
            right2 = nums2[mid1 + 1] if mid1 + 1 < n2 else float('inf')

            if left1 <= right2 and left2 <= right1:
                if (n1 + n2) % 2 != 0:
                    return min(right1, right2)
                
                temp1 = max(left1, left2) 
                temp2 = min(right1, right2) 
                return (temp1 + temp2)/2
            elif left1 > right2:
                r = mid - 1
            else:
                l = mid + 1 
        




