class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if set(s) != set(t) or len(s) != len(t):
            return False
        
        d1 = defaultdict(int)
        d2 = defaultdict(int)

        for c in s:
            d1[c] += 1
        
        for c in t:
            d2[c] += 1
        
        for c in set(s):
            if d1[c] != d2[c]:
                return False
        return True

