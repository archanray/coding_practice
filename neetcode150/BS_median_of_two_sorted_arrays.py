class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m, n = len(nums1), len(nums2)
        if m > n:
            nums1, nums2 = nums2, nums1
            m, n = n, m
            
        mid_index = (m+n)// 2
        l, r = 0, m - 1
        median = -float("inf")
        
        while True:
            partion1 = (l+r)//2
            partion2 = mid_index - partion1 - 2
            
            left1 = nums1[partion1] if partion1 >= 0 else -float("inf")
            right1 = nums1[partion1+1] if partion1 + 1 < m else float("inf")
            left2 = nums2[partion2] if partion2 >= 0 else -float("inf")
            right2 = nums2[partion2+1] if partion2 + 1 < n else float("inf")

            if left1 <= right2 and left2 <= right1:
                if (m+n) % 2 == 0:
                    median = (max(left1, left2) + min(right1, right2)) / 2.0
                else:
                    print("THIS")
                    median = min(right1, right2)
                return median
            elif left1 > right2:
                r = partion1 - 1
            else:
                l = partion1 + 1
        return None

if __name__ == "__main__":
    q = Solution()
    nums1 = [1,3]
    nums2 = [2,4]
    print(q.findMedianSortedArrays(nums1, nums2))