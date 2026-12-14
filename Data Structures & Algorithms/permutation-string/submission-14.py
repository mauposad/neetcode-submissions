class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1h, s2h = {}, {}
        k = len(s1)
        l, r = 0,0

        for val in s1:
            s1h[val] = s1h.get(val, 0) + 1

        while r < len(s2):
            if r - l < k:
                r+=1
                s2h[s2[r]] = s2h.get(s2[r], 0) + 1
            if r - l > k:
                s2h[s2[l]] -=1
                l+=1
            s2h[s2[l]] = s2h.get(s2[l], 0) + 1
            if s2h == s1h:
                return True
            r+=1
            s2h[s2[r]] = s2h.get(s2[r], 0) + 1

        print(s2h)
        print(s1h)
        return False
