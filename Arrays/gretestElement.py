def gretest(arr):
    if not arr:raise ValueError("List is empty")
    great=arr[0]
    for i in arr[1:]:
        if great<i:
            great=i
    return great
list=[4,3,5,3,4,2,323,4,234]
print(gretest(list))