class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n=len(arr)
        nse=[-1]*n

        stack=[]

        for i in range(n-1,-1,-1):
            while stack and stack[-1][0]>arr[i]:
                stack.pop()

            if stack:
                nse[i]=stack[-1][1]
            stack.append((arr[i],i))

        pse=[-1]*n
        stack=[]
        for i in range(n):
            while stack and stack[-1][0]>=arr[i]:
                stack.pop()

            if stack:
                pse[i]=stack[-1][1]
            stack.append((arr[i],i))
        res=0
        for i in range(n):
            left = i - pse[i] if pse[i] != -1 else i + 1
            right = nse[i] - i if nse[i] != -1 else n - i
            
            res+=(left*right*arr[i])

        return res%((10**9)+7)