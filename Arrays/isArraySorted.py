def isArraySorted(arr):
    if not arr:raise ValueError("List is empty")
    var=0
    for i in arr[1:]:
        if i<arr[var]:
            return False
        var+=1
    return True
list=[3,4,5,4,45,5]
print(isArraySorted(list))