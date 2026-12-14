class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1h = {}
        for val in s1:
            s1h[val] = 1
        print(s1h)