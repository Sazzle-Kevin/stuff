#### Valid Parentheses ####

## Try 1 (GG)

s1 = "()"
s2 = "()[]{}"
s3 = "(]"
s4 = "([])"


def valid(string):

    dic_starts = {"(": ")", "[": "]", "{": "}"}
    list_ends = []

    for s in string:
        if s in dic_starts:
            list_ends.append(dic_starts[s])
        elif s == list_ends[-1]:
            list_ends.pop()
        else:
            return False

    if list_ends:
        return False
    else:
        return True


print(valid(s1))
print(valid(s2))
print(valid(s3))
print(valid(s4))
