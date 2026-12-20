class Solution(object):
    def isPrefixString(self, s, words):
        result = ""

        for word in words:
            result = result + word

            if result == s:
                return True

        return False