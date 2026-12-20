from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict()
        for i in nums:
            if i not in seen:
                seen[i] = 1
            else:
                seen[i] += 1

        sorted_scores = dict(sorted(seen.items(), key=lambda item: item[1], reverse=True))
        
        ans = []
        for i in range(k):
            ans.append(list(sorted_scores.keys())[i])
        return ans


        