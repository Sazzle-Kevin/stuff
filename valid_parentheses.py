#### Valid Parentheses ####

## Try 1 (GG)

s1 = "()"
s2 = "()[]{}"
s3 = "(]"
s4 = "([])"
s5 = "def my_func(a,x)"


def valid(string):

    dic_starts = {"(": ")", "[": "]", "{": "}"}
    list_ends = []

    for s in string:
        if s in dic_starts:
            list_ends.append(dic_starts[s])
        elif s == list_ends.pop():
            continue
        else:
            return False

    if list_ends:
        return False
    else:
        return True


# def valid(s, l=None):

#     if s == "" and l == []:
#         return True

#     if l == None:
#         l = []

#     d = {"(": ")", "[": "]", "{": "}"}

#     if s and s[0] in d:
#         l.append(d[s[0]])
#     elif s and l and s[0] == l[-1]:
#         l.pop()
#     else:
#         return False

#     return valid(s[1:], l)


# print(valid(s1))
# print(valid(s2))
# print(valid(s3))
# print(valid(s4))
print(valid(s5))
