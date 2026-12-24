class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start,end = 0, len(heights) - 1
        area,max_area = 0,0
        while start<end:
            l = end - start
            h = min(heights[start],heights[end])
            area = l * h
            if area > max_area:
                max_area = area
            if heights[start] > heights[end]:
                end -=1
            else:
                start +=1
        
        return max_area
                
            
        