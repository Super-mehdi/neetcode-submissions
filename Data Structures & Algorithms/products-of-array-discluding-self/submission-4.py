class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prod = 1
        if nums.count(0) > 1 :
            output= [0]*len(nums)
        elif nums.count(0) == 1 :
            for num in nums:
                if num != 0:
                    prod *= num
            for num in nums:
                if num != 0:
                    output.append(0)
                else:
                    output.append(prod)
        else:
            for num in nums:
                prod *= num
            for num in nums:
                output.append(prod//num)
        return output
