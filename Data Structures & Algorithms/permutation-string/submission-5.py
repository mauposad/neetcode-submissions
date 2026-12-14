class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1h, s2h = {}, {}
        k = len(s1)
        l, r = 0,0
        print(f"s1h {s1h}")
        print(f"s2h {s2h}")

        for val in s1:
            s1h[val] += 1
        if s1h == s2h:
            return True

        while r < len(s2h):
            if r - l < k:
                r+=1
                s2h[r] += 1
            s2h[l] += 1
            if s2h == s1h:
                return true