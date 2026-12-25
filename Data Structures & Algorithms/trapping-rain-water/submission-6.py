class Solution:
    def trap(self, height: List[int]) -> int:
        # formula trapped water [2] = min(height[left], height[right]) - height[index]
        
        
        leftMax = [0] * len(height)
        rightMax = [0] * len(height)

        leftMax[0] = height[0]
        for i in range(1, len(height)):
            leftMax[i] = max(leftMax[i - 1], height[i])

        rightMax[len(height) - 1] = height[len(height) - 1]
        for i in range(len(height) - 2, -1, -1):
            rightMax[i] = max(rightMax[i + 1], height[i])

        result = 0
        for i in range(len(height)):
            trappedWater = min(leftMax[i], rightMax[i]) - height[i]
            if trappedWater > 0:
                result += trappedWater

        return result