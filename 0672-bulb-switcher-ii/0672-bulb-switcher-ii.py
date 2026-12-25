class Solution(object):
    def flipLights(self, n, presses):

        if presses == 0:
            return 1

        patterns = set()

        for b1 in range(2):
            for b2 in range(2):
                for b3 in range(2):
                    for b4 in range(2):

                        total = b1 + b2 + b3 + b4

                        if total > presses:
                            continue

                        if (presses - total) % 2 != 0:
                            continue

                        bulbs = ""

                        for i in range(1, min(n, 6) + 1):

                            flip = b1

                            if i % 2 == 0:
                                flip ^= b2
                            else:
                                flip ^= b3

                            if (i - 1) % 3 == 0:
                                flip ^= b4

                            bulbs += str(1 ^ flip)

                        patterns.add(bulbs)

        return len(patterns)