class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums = list(set(nums))
        nums.sort()
        print(nums)
        maxSeq = 1
        cnt = 1
        for i in range(len(nums)):
            if nums[i] == nums[i-1]+1:
                cnt += 1
            else :
                maxSeq = max(cnt,maxSeq)
                cnt = 1
        maxSeq = max(cnt,maxSeq)
        return maxSeq
