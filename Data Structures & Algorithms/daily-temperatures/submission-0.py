class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  # store temperatures idx
        result = [0 for _ in range(len(temperatures))]
        
        for i in range(len(temperatures)):
            if not stack:
                stack.append(i)
                continue
            
            while temperatures[i] > temperatures[stack[len(stack) - 1]]:
                pop = stack.pop()
                result[pop] = i - pop
                if not stack: break
            stack.append(i)
        return result
