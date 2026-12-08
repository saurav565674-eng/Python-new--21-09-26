class Solution(object):
    def isPowerOfTwo(self, n):
        i=0
        while True:
            if (1<<i==n):
                return True
            if (1<<i)>n:
                return False
            i+=1
