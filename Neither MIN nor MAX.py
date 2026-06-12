class Solution(object):
    def findNonMinOrMax(self, nums):
        if len(nums)<=2:
            return -1
        nums.sort()
        # print(nums)
        return nums[1]
nums=list(map(int,input().split()))
solution=Solution() 
print(solution.findNonMinOrMax(nums))
