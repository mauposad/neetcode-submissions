class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1h = {}
        k = len(s1)
        for val in s1:
            s1h[val] = 1
        print(k)
        l, r = 0,0