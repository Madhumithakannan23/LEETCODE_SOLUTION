import random

class Solution:
    def __init__(self, nums: List[int]):
        self.d = {}
        for i, x in enumerate(nums):
            self.d.setdefault(x, []).append(i)

    def pick(self, target: int) -> int:
        a = self.d[target]
        return a[random.randrange(len(a))]