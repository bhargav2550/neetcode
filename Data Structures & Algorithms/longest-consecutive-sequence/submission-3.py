class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0
        for i in nums:
            if i + 1 not in nums:
                c = 0
                curr = i
                while curr in nums:
                    c += 1
                    curr -= 1
                res = max(res, c)
        return res
            