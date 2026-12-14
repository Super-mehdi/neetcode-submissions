class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = defaultdict(int)
        for num in nums:
            frequencies[num]+=1
        sorted_frequencies = dict(sorted(frequencies.items(), key = lambda x: x[1], reverse = True))
        sorted_keys = list(sorted_frequencies.keys())
        return sorted_keys[:k]