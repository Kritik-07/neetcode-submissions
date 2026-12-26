class Solution:
    def findMin(self, nums: List[int]) -> int:
        length = len(nums)
        #what if equal
        if (nums[0] <= nums[-1]):
            return nums[0]
        left = 0
        right = length -1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                # right
                left = mid + 1
            else:
                # ascending, left halve
                right = mid
        return nums[left]
        