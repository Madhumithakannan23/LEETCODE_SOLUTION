class SummaryRanges:

    def __init__(self):
        self.s = set()

    def addNum(self, value: int) -> None:
        self.s.add(value)

    def getIntervals(self) -> List[List[int]]:
        ans = []

        for x in sorted(self.s):
            if not ans or x > ans[-1][1] + 1:
                ans.append([x, x])
            else:
                ans[-1][1] = x

        return ans