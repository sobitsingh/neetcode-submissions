from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:
        temp = deque()
        for i in range(len(s)):
            # new character found and only closing
            if s[i]==")" or s[i]=="]" or s[i]=='}':
                if len(temp)==0:
                    return False
                prev = temp.pop()
                if prev=='{' and s[i]!="}":
                    return False
                elif prev=='(' and s[i]!=")":
                    return False
                elif prev=='[' and s[i]!="]":
                    return False
            else:
                # opening add in stack
                temp.append(s[i])
        if len(temp)!=0:
            return False
        return True

        