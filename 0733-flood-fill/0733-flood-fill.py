class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        rows=len(image)
        col=len(image[0])
        target=image[sr][sc]
        def change(r,c):
            if r<rows and r>-1 and c<col and c>-1:
                if image[r][c] == target and image[r][c]!=color:
                    image[r][c]=color
                    change(r-1,c)
                    change(r,c-1)
                    change(r+1,c)
                    change(r,c+1)

        change(sr,sc)
        return image