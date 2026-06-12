class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        right = len(nums)-1
        left = 0
        pos = right
        result = [0]*len(nums)
        while left <= right:
            
            if (abs(nums[right]) > abs(nums[left])):
                result[pos] = nums[right]**2
                right -= 1
            else:
                result[pos] = nums[left]**2
                left += 1

            pos -= 1
        return result
