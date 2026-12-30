class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        result = []
        bucket = [set() for _ in range (len(nums)+1)]
        for num in nums:
            if num in count:
                index = count[num]
                bucket[index].remove(num)
                bucket[index + 1].add(num)
                count[num] +=1
            else:
                count[num] = 1
                bucket[1].add(num)
        for group in reversed(bucket):
            for num in group:
                result.append(num)
                k -=1
                if k == 0:
                    return result
        return result
                