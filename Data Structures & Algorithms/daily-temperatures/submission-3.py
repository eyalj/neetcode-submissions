from collections import deque

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)-1 , -1 , -1):
            if len(stack) == 0: 
                res[i] = 0
                stack.append(i)
                continue
            if temperatures[i] < temperatures[stack[-1]]:
                stack.append(i)
                res[i]=1
                continue
            while stack and temperatures[stack[-1]] <= temperatures[i] :
                stack.pop()
            if len(stack) == 0: 
                res[i] = 0
                stack.append(i)
                continue
            res[i] = stack[-1] - i
            stack.append(i)
        return res
                    