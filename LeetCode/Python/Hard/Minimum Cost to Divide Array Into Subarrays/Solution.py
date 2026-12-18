from typing import List
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n=len(nums)
        p=[0]*(n+1)
        c=[0]*(n+1)
        for i in range(n):
            p[i+1]=p[i]+nums[i]
            c[i+1]=c[i]+cost[i]
        dp=[0]+[float("inf")]*n
        for l in range(n):
            base=dp[l]+k*(c[n]-c[l])
            for r in range(l+1,n+1):
                candidate=base+p[r]*(c[r]-c[l])
                if candidate<dp[r]:
                    dp[r]=candidate
        return dp[n]
