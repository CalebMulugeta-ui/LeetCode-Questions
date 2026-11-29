class Solution(object):
    def maxSlidingWindow(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        queue = deque() #1, 2
        output = []
        l,r=0,0

        while r < len(nums):
            while queue and nums[queue[-1]] < nums[r]:
                queue.pop()

            queue.append(r)

            if l > queue[0]:
                queue.popleft()
            
            if (r+1) >= k:
                output.append(nums[queue[0]])
                l+=1

            r+=1

        return output     