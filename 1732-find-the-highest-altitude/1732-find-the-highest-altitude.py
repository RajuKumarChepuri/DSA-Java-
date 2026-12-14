class Solution(object):
    def largestAltitude(self, gain):
        current =0
        highest=0

        for num in gain:
            current=current+num
            highest=max(current,highest)

        return highest
        