class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        a=nums[0]
        b=nums[1]
        c=nums[-2]
        d=nums[-1]

        x=10**5

        ans1=a*b*x
        ans2=a*d*(-x)
        ans3=c*d*x

        return max(ans1,ans2,ans3)
       
        