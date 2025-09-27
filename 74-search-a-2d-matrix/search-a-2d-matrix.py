class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        row_len=len(matrix)
        col_len=len(matrix[0])

        left=0
        right=(row_len*col_len)-1

        while left<=right:
            mid=left+(right-left)//2

            row=mid//col_len
            col=mid%col_len

            val=matrix[row][col]
            
            if target==val:
                return True
            elif val<target:
                left=mid+1 
            else:
                right=mid-1
        return False

        