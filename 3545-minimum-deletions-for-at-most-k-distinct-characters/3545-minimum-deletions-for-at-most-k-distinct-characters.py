class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        frequencies = sorted(freq.values())

        deletions = 0

        while len(frequencies) > k:
            deletions += frequencies.pop(0)

        return deletions