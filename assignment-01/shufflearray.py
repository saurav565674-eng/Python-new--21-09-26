def shuffleArray(arr: list[int], n: int) -> list[int]:
    shu=[]
    for i in range(n):
        shu.append(arr[i])
        shu.append(arr[i+n])
    return shu