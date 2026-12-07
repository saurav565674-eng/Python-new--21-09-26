def sumOfUnique(nums: list[int]) -> int:
    freq={}
    for x in nums:
        freq[x]=freq.get(x,0)+1
    total =0
    for x,count in freq.items():
        if count==1:
            total += x
    return total