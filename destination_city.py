#### Destination city ####


## Try 1 (GG)

# Example 1
paths1 = [["London", "New York"], ["New York", "Lima"], ["Lima", "Sao Paulo"]]
# Example 2
paths2 = [["B", "C"], ["D", "B"], ["C", "A"]]
# Example 3
paths3 = [["A", "Z"]]


def destination(list):

    dic = {}
    dic.update(list)
    print(dic)
    for x in list:
        if x[1] not in dic:
            return x[1]


print(destination(paths1))
print(destination(paths2))
print(destination(paths3))
