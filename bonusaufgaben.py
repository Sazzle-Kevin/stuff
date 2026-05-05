#### Bonusaufgaben ####

# Bonusaufgabe:
# Regeln:
# Kein "händisches" Zählen der Indexpositionen erlaubt
# Keine Künstliche Intelligenz
# Suchmaschine deiner Wahl erlaubt

# String
text = "My Python is better than your Python"

print("\nAufgabe 1")
# Finde den Index des Buchtabens "b"
print(text.index("b"))

print("\nAufgabe 2")
# Filtere das Word "better" aus dem Text und weise es einer neuen Variable zu.
not_just_good = text[text.find("better") :]
not_just_good = not_just_good.split()
not_just_good = not_just_good[0]
print(not_just_good)

print("\nAufgabe 3")
# Ändere alle "t"s zu "f"
text = text.replace("t", "f")
print(text)

print("\nAufgabe 4")
# Ändere den Datentyp des Textes in eine Liste
# text = text.split()
## or
text = [text]
print(text)
print(type(text))

print("\nAufgabe 5")
# Mach aus der Liste wieder einen String
# text = " ".join(text)
## or
text = text[0]
print(type(text))

print("\nAufgabe 6")
# Tausche die Position der beiden Buchstaben in dem Wort "is"
# print(text.replace("is", "si"))
# is_ = text.find("is")
# text = text[:is_] + text[is_ + 1] + text[is_] + text[is_ + 2 :]
# print(text)


def swapper(s, word):

    l = []
    ind = s.find(word)
    size = len(word)

    for x in s[ind + size - 1 : ind - 1 : -1]:
        l.append(x)

    return s[:ind] + "".join(l) + s[ind + size :]


print(swapper(text, "is"))
print(swapper(text, "Pyfhon"))


print("\nAufgabe 7")
# Ändere jeden Anfangsbuchstaben eines Wortes zu einem Großbuchstaben
text = text.title()
print(text)

print("\nAufgabe 8")
# Entferne alle Vokale aus dem text
text = "".join(t for t in text if t not in "aeiouAEIOU")
print(text)

print("\nAufgabe 9")
email = "karl@example.org"
# Filtere die Domain heraus und weise sie einer neuen Variable zu.
at = email.find("@")
domain = email[at + 1 :].split(".")[0]
print(domain)

print("\nAufgabe 10")
# Rotiere das Wort python thonpy.
python = "python"


def thonpy__maker(python):

    thonpy = []
    for x in python:
        thonpy.append(x)
    print(thonpy)
    while thonpy[0] != "t":
        thonpy.append(thonpy.pop(0))

    return "".join(thonpy)


print(thonpy__maker(python))

print("\nAufgabe 11")
# Erstelle ein Akronym aus den Anfangsbuchstaben jedes Wortes.
akronym = "".join(x[0] for x in text.split())
print(akronym)

print("\nAufgabe 12")
my_url = "http://www.example.org"
# Überprüfe, ob die Url mit "http://" beginnt.
print(my_url[: len("http://")] == "http://")

print("\nAufgabe 13")
# Filtere die Zahl heraus und wandle sie in ein float um.
price = "The total is 45.99€."
print(float("".join((x[: x.index("€")] for x in price.split() if "€" in x))))

# Lists
colours = ["red", "green", "blue", "yellow"]


print("\nAufgabe 14")
# Ändere "blue" zu "cyan"
colours[colours.index("blue")] = "cyan"
print(colours)

print("\nAufgabe 14")
# Tausche das erste Element mit dem letzten Element
colours[0], colours[-1] = colours[-1], colours[0]
print(colours)

print("\nAufgabe 14")
# Füge "magenta" ans Ende hinzu
colours.append("magenta")
print(colours)

print("\nAufgabe 15")
# Check ob "green" in der Liste ist
print("green" in colours)

print("\nAufgabe 16")
# Entferne "green" aus der Liste.
colours.remove("green")
print(colours)

print("\nAufgabe 17")
# Erstelle eine neue Liste mit den letzten drei Element aus "colours" in umgekehrte Reihenfolge
rev_colours = colours[:-4:-1]
print(rev_colours)

person = {"firstname": "karl", "lastname": "karlsen", "age": 30}

print("\nAufgabe 18")
# Füge einen neuen Key zu person hinzu
person["haustier"] = "Pummeluff"
print(person)

print("\nAufgabe 19")
# Überprüfe, ob "age" als key in person existiert
print("age" in person)

print("\nAufgabe 20")
string_one = "abrakadabra"
# Nutze ein Dictionary um die Häufigkeit jedes einzelnen Buchstaben innerhalb "string_one" zu ermitteln.
# print({x: string_one.count(x) for x in string_one}) # x überschreibt sich immer wenn neues x == altes x
print({x: sum(1 for s in string_one if s == x) for x in string_one})
count = {}
for x in string_one:
    if x in count:
        count[x] += 1
    else:
        count[x] = 1
print(count)


# def count(s):

#     if s == "":
#         return {}

#     dic = count(s[:-1])
#     dic[s[-1]] = dic.get(s[-1], 0) + 1

#     return dic


# print(count(string_one))


print("\nAufgabe 21")
# Nimm die folgende Listen und baue daraus ein Dictionary. Die Element aus first_list sind die keys und die Elemente aus second_list die values.
first_list = [1, 2, 3]
second_list = ["A", "B", "C"]
list_dic = {first_list[x]: second_list[x] for x in range(len(first_list))}
print(list_dic)


print("\nAufgabe 22")
# Schreibe eine Funktion, die uns den Pfad innerhalb dieses Dateisystems zum Ordner "python" wiedergibt.
# Lösung: home/user/desktop/solutions/python

file_system = {
    "home": {
        "user": {
            "projects": [""],
            "desktop": {
                "solutions": {"python": ["two_sum"]},
                "private": {"pictures": ["a.jpg", "b.jpg", "c.jpg"]},
                "job": {"tasks": ["task_a", "task_b"]},
            },
        }
    }
}


def dateipfad(d, s):

    if isinstance(d, dict):
        for x in d:
            if x == s:
                return s

            py = dateipfad(d[x], s)
            if py:
                return x + "/" + py
    else:
        return ""


print(dateipfad(file_system, "python"))

# def dateipfad(d, s):

#     pfad = ""
#     for x in d:
#         print(x)
#         if isinstance(d[x], list) and s not in d[x]:
#             continue
#         if s in d[x]:
#             return x + "/" + s
#         pfad = x + "/" + dateipfad(d[x], s)

#     return pfad


# def dateipfad(d, s):

#     if isinstance(d, dict):
#         for x in d:
#             if x == s:
#                 return s
#             try:
#                 pfad = x + "/" + dateipfad(d[x], s)
#             except KeyError:
#                 return ""
#     else:
#         return ""

#     return pfad
