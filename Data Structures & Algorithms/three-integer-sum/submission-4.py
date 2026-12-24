class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        pos1 = 0
        ans = []
        while pos1 < len(nums) - 2:
            if pos1 > 0 and sorted_nums[pos1] == sorted_nums[pos1 - 1]:
                pos1 += 1                       # fix 3: same first number, skip
                continue
            target = -sorted_nums[pos1]         # fix 1: negative
            start = pos1 + 1                    # fix 2: search only to the right
            end = len(nums) - 1
            while start < end:
                if sorted_nums[start] + sorted_nums[end] == target:
                    ans.append([sorted_nums[pos1], sorted_nums[start], sorted_nums[end]])
                    start += 1
                    end -= 1
                    while start < end and sorted_nums[start] == sorted_nums[start - 1]:
                        start += 1              # fix 3: skip repeated start values
                elif sorted_nums[start] + sorted_nums[end] > target:
                    end -= 1
                else:
                    start += 1
            pos1 += 1

        return ans