class Solution(object):
    def mySqrt(self, x):
        a,b=0,x
        while a<=b:
            mid =(a+b)//2
            sq=mid*mid
            if sq==x:
                return mid
            if sq <x:
                a=mid+1
            else:
                b=mid-1
        return b