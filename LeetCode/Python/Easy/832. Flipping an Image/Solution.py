class Solution(object):
    def flipAndInvertImage(self, A):
        """
        :type image: List[List[int]]
        :rtype: List[List[int]]
        """
        return [[1^i for i in reversed(row)] for row in A]