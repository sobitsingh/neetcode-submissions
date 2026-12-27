class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = {}
        for i in s1:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1

        for i in range(len(s2)-len(s1)+1):
            temp = s2[i:i+len(s1)]
            temp_freq = {}
            for j in temp:
                if j not in temp_freq:
                    temp_freq[j] = 1
                else:
                    temp_freq[j] += 1
            
            if temp_freq == freq:
                return True
        return False
        