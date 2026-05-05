from collections import deque

de = deque([])

string = "()[]{}"


def fill_deque(string):
    for char in string:
        de.append(char)


fill_deque(string)

print(de)


def valid_par(deque):
    valid = False
    test = deque.popleft()
    for char in deque:
        if test == "(":
            if ")" not in deque:
                return valid
            elif char == ")":
                deque.remove(char)
                valid = True
                if len(deque) > 0:
                    valid_par(deque)
                else:
                    return valid
            else:
                continue
        if test == "[":
            if "]" not in deque:
                return valid
            elif char == "]":
                deque.remove(char)
                valid = True
                if len(deque) > 0:
                    valid_par(deque)  # weshalb springt er dahin nach dem return
                else:
                    return valid
            else:
                continue
        if test == "{":
            if "}" not in deque:
                return valid
            if char == "}":
                deque.remove(char)
                valid = True
                if len(deque) > 0:
                    valid_par(deque)
                else:
                    return valid
            else:
                continue


print(valid_par(de))
