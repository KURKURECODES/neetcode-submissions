class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n = len(t)
        m = len(s)
        if n > m:
            return ""
        count = n
        fmap = {}
        sol = ""
        minl = float('inf')
        for i in range(n):
            fmap[t[i]] = fmap.get(t[i], 0) + 1
        l = 0
        r = 0
        while r < m:
            if s[r] in fmap:
                if fmap[s[r]] > 0:
                    count -= 1
                fmap[s[r]] -= 1
            while count == 0:
                if r - l + 1 < minl:
                    minl = r - l + 1
                    sol = s[l:r + 1]
                if s[l] in fmap:
                    fmap[s[l]] += 1
                    if fmap[s[l]] > 0:
                        count += 1
                l += 1
            r += 1
        return sol