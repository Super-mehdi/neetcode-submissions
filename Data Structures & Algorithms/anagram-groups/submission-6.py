def hashString(s):
    freq = [0] * 26
    for c in s:
        freq[ord(c) - ord('a')] += 1
    return tuple(freq)


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            res[hashString(s)].append(s)
        return list(res.values())

