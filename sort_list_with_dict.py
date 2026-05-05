#### liste mit dictionaries sortieren (dictionaries mit personen und deren alter) ####

people = ["Bob", "Bob2", "Peter", "Anne", "Justus", "Kaiba"]
dict = {"Bob": 12, "Justus": 13, "Kaiba": 17, "Anne": 21, "Peter": 40, "Bob2": 81}

people.sort(key=lambda x: dict[x])
print(people)
