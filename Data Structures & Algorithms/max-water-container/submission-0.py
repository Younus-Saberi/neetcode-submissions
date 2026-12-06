class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area=0
        l=0
        r=len(heights)-1

        while l<r:
            res=(r-l)*min(heights[l],heights[r])
            area=max(res,area)

            if(heights[l]<heights[r]):
                l+=1
            elif(heights[l]>heights[r]):
                r-=1
            elif(heights[l]==heights[r]):
                l+=1
                r-=1

        return area