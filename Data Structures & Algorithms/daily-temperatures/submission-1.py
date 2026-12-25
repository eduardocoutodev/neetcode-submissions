class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # [temperature, index]
        stack: list[list[int, int]] = []
        result = [0] * len(temperatures)

        for index, temperature in enumerate(temperatures):
            while stack and temperature > stack[-1][0]:
                _ , indexPreviousDay = stack.pop()
                result[indexPreviousDay] = index - indexPreviousDay
            stack.append([temperature, index])

        return result 