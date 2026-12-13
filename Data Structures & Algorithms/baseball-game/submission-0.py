class Solution:
    def calPoints(self, operations: List[str]) -> int:
        points = []
        for x in operations:
            if x == "C":
                if points:
                    points.pop()
            elif x == "D":
                points.append(points[-1]*2)
            elif x == "+":
                a, b = points[-1], points[-2]
                points.append(a+b)
            else:
                points.append(int(x))
        return sum(points)