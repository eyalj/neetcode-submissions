import heapq
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
                continue
            for a, b in self.twosum(nums, -num, i + 1):
                res.append([num, a, b])
        return res

    def twosum(self, nums:List[int],target, start_index) -> List[int]:
        pairs = []
        i, j = start_index, len(nums) - 1
        while i < j:
            total = nums[i] + nums[j]
            if total == target:
                pairs.append([nums[i], nums[j]])
                i += 1
                j -= 1
                while i < j and nums[i] == nums[i - 1]:
                    i += 1
            elif total > target:
                j -= 1
            else:
                i += 1
        return pairs