
class Solution:
    def longestSubarray(self, nums):

        n = len(nums)

        # Step 1: Create left array
        left = [1] * n

        for i in range(1, n):

            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Step 2: Create right array
        right = [1] * n

        for i in range(n - 2, -1, -1):

            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Step 3: Find the maximum existing length
        ans = min(n, max(left) + 1)

        # Step 4: Try replacing one middle element
        for i in range(1, n - 1):

            if nums[i - 1] <= nums[i + 1]:

                length = left[i - 1] + 1 + right[i + 1]

                ans = max(ans, length)

        return ans
