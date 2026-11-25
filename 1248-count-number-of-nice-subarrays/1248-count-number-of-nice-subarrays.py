class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        tmp=0
        c=res=0
        l=0
        for i in range(len(nums)):
            if nums[i] %2:
                tmp+=1
                c=0

            while tmp==k:
                c+=1
                if nums[l]%2:
                    tmp-=1
                l+=1
            res+=c

        return res