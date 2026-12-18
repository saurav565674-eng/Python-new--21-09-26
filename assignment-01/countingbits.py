class Solution(object):
    def countBits(self, n):
        arr=[]
        for i in range(0,n+1):
            count=0
            temp=i
            while temp:
                if temp&1==1:
                    count+=1
                temp=temp>>1
            arr.append(count)
        return arr