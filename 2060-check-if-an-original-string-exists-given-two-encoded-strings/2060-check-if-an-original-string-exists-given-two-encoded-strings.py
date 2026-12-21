
class Solution(object):
    def possiblyEquals(self, s1, s2):

        n = len(s1)
        m = len(s2)
        memo = {}

        def dfs(i, j, diff):

            state = (i, j, diff)

            if state in memo:
                return memo[state]

            if i == n and j == m:
                return diff == 0

            # Read numbers from s1
            if i < n and s1[i].isdigit():

                num = 0
                k = i

                while k < n and s1[k].isdigit():

                    num = num * 10 + int(s1[k])
                    k += 1

                    if dfs(k, j, diff + num):
                        memo[state] = True
                        return True

            # Read numbers from s2
            if j < m and s2[j].isdigit():

                num = 0
                k = j

                while k < m and s2[k].isdigit():

                    num = num * 10 + int(s2[k])
                    k += 1

                    if dfs(i, k, diff - num):
                        memo[state] = True
                        return True

            # Match letters
            if diff == 0:

                if i < n and j < m:

                    if s1[i].isalpha() and s2[j].isalpha():

                        if s1[i] == s2[j]:
                            if dfs(i + 1, j + 1, 0):
                                memo[state] = True
                                return True

            # s1 has extra unmatched characters
            if diff > 0:

                if j < m and s2[j].isalpha():

                    if dfs(i, j + 1, diff - 1):
                        memo[state] = True
                        return True

            # s2 has extra unmatched characters
            if diff < 0:

                if i < n and s1[i].isalpha():

                    if dfs(i + 1, j, diff + 1):
                        memo[state] = True
                        return True

            memo[state] = False
            return False

        return dfs(0, 0, 0)
