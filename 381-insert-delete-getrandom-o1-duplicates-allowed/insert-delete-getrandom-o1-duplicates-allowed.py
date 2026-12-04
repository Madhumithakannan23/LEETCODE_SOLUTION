import random

class RandomizedCollection:

    def __init__(self):
        self.nums = []
        self.pos = {}

    def insert(self, val: int) -> bool:
        ans = val not in self.pos

        if val not in self.pos:
            self.pos[val] = set()

        self.pos[val].add(len(self.nums))
        self.nums.append(val)

        return ans

    def remove(self, val: int) -> bool:
        if val not in self.pos or not self.pos[val]:
            return False

        i = self.pos[val].pop()
        last = self.nums[-1]

        self.nums[i] = last
        self.pos[last].add(i)
        self.pos[last].discard(len(self.nums) - 1)

        self.nums.pop()

        if not self.pos[val]:
            del self.pos[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)