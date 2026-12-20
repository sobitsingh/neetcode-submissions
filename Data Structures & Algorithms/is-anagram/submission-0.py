class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}
        for i in s:
            if i not in freq:
                freq[i] = [1,0]
            else:
                freq[i][0]= freq[i][0] + 1

        for i in t:
            if i not in freq:
                return False
            else:
                freq[i][1]= freq[i][1] + 1

        for i in freq:
            if freq[i][0] != freq[i][1]:
                return False
        return True
        