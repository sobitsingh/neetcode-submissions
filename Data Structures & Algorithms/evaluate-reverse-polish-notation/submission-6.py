from collections import deque
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        temp = deque()
        ans = tokens[0]
        for i in range(0,len(tokens)):
            if tokens[i]=='+':
                num1 = temp.pop()
                ans = num1 + temp.pop()
                temp.append(ans)
            elif tokens[i]=='-':
                num1 = temp.pop()
                ans = temp.pop() - num1
                temp.append(ans)
            elif tokens[i]=='*':
                num1 = temp.pop()
                ans = num1 * temp.pop()
                temp.append(ans)
            elif tokens[i]=='/':
                num1 = temp.pop()
                ans = temp.pop() / num1
                temp.append(int(ans))
            else:
                temp.append(int(tokens[i]))
        return int(ans)
 