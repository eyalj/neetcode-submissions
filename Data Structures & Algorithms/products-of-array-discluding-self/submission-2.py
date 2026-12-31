class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1 for _ in range(0,len(nums))]
        right = [1 for _ in range (0,len(nums))]
        res = [1 for _ in range(0,len(nums))]
        nums_reversed = nums[::-1]
        for i in range(0,len(nums) - 1):
            left[i+1] = left[i] * nums[i]
            right[i+1] = right[i] * nums_reversed[i]
        right = right[::-1]
        for i in range(0,len(nums)):
            res[i] = left[i] * right[i]
        return res
