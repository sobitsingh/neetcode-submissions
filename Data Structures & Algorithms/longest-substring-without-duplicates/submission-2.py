from collections import deque

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        queue = deque()
        best = 0
        for c in s:
            while c in queue:        # duplicate: remove from the front
                queue.popleft()      # until the old copy is gone
            queue.append(c)          # add the new char at the back
            best = max(best, len(queue))
        return best