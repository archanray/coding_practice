class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n-1
        while l <= r:
            mid = l + (r-l) // 2
            if target == nums[mid]:
                return mid
            if nums[l] <= nums[mid]:
                if target > nums[mid] or target < nums[l]:
                    l = mid+1
                else:
                    r = mid-1
            else:
                if target < nums[mid] or target > nums[r]:
                    r = mid - 1
                else:
                    l = mid+1
        return -1

nums = [3,4,5,6,1,2]
target = 1
q = Solution()
print(q.search(nums, target))

nums = [3,5,6,0,1,2]
target = 4
print(q.search(nums, target))