class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        res=[]
        n=len(asteroids)
        
        for i in range(n):
            while res and res[-1]>=0 and asteroids[i]<0:
                if abs(res[-1])<abs(asteroids[i]):
                    res.pop()
                elif abs(res[-1])==abs(asteroids[i]):
                    res.pop()
                    break
                else:
                    break
            
            else:
                res.append(asteroids[i])
        return res
