class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n
        n -= 1
        for i in range(1, len(nums)):
            # pre *= nums[i]
            # suf *= nums[n-i]
            prefix[i] = prefix[i-1] * nums[i-1]
            suffix[n-i] = suffix[n-i+1] * nums[n-i+1]
        out = []
        for i in range(len(nums)):
            out.append(prefix[i] * suffix[i])
        return(out)

#[1,2,4,6]
#[1,1,2,8] pre
#[48,24,6,1] suffix


        