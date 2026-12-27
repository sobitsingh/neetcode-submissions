class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        ans = [0] * len(temperatures)
        temp = []

        for i in range(len(temperatures)):
            # keep looping untill stack is not empty and current temperature value is more than top stack element
            while temp and temperatures[i] > temperatures[temp[-1]]:
                prev = temp.pop()
                ans[prev] = i - prev
            # new temperature add in stack
            temp.append(i)
        return ans
        