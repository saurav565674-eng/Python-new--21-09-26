def findCommonElements(list1: list[int], list2: list[int]) -> list[int]:
    def elements(head):
        values=set()
        curr=head
        while curr is not None:
            values.add(curr.val)
            curr=curr.next
        return values
    a=elements(list1)
    b=elements(list2)
    return sorted(a&b)