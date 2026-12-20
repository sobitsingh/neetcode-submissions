class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique_num = set(nums)
        if len(nums) == len(unique_num):
            return False
        else:
            return True
        