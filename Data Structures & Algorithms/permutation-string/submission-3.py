class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size = len(s1)
        if size > len(s2):
            return False

        # count s1
        freq = {}
        for c in s1:
            freq[c] = freq.get(c, 0) + 1

        # count the first window: s2[0 : size]
        window = {}
        for c in s2[:size]:
            window[c] = window.get(c, 0) + 1
        if window == freq:
            return True

        # slide the window one step at a time
        for right in range(size, len(s2)):
            # 1. the new letter comes in on the right
            new = s2[right]
            window[new] = window.get(new, 0) + 1

            # 2. the oldest letter leaves on the left
            old = s2[right - size]
            window[old] -= 1
            if window[old] == 0:
                del window[old]        # remove zeros, or the == check fails

            # 3. compare
            if window == freq:
                return True

        return False