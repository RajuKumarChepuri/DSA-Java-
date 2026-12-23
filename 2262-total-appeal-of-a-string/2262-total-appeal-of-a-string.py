class Solution(object):
    def appealSum(self, s):
        n = len(s)

        last = [-1] * 26

        ans = 0

        for i in range(n):
            ch = ord(s[i]) - ord('a')

            prev = last[ch]

            contribution = (i - prev) * (n - i)

            ans += contribution

            last[ch] = i

        return ans