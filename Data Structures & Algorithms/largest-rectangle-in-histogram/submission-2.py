class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        # width = (r - l) + 1 
        # area = min(height[l], [r]) * width

        # precompute what ?
        largestArea = 0

        # first is index, second is height
        stack: list[list[int, int]] = []

        for i, currentHeight in enumerate(heights):
            start = i
        
            while stack and stack[-1][1] > currentHeight:
                leftIndex, leftHeight = stack.pop()
                width = i - leftIndex
                largestArea = max(largestArea, width * leftHeight)
                start = leftIndex

            stack.append([start, currentHeight])

        while stack:
            leftIndex, leftHeight = stack.pop()
            width = len(heights) - leftIndex
            largestArea = max(largestArea, width * leftHeight)

        return largestArea