class Solution:
    def trap(self, height: List[int]) -> int:
        stack = []
        result = 0
        
        for i in range(len(height)):
            while stack and height[i] > height[stack[-1]]:
                mid = stack.pop()
                # need to find the left wall, if there isnt, then we dont have any trapping water
                if stack:
                    left = stack[-1]
                    width = i - left - 1
                    result += (min(height[left], height[i]) - height[mid]) * width 

            stack.append(i)

        return result