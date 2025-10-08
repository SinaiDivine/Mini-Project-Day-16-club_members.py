students = [
    ("Sinai", 30),
    ("James", 21),
    ("John", 19),
    ("David", 22),
    ("Jb", 20)
]

science_club = {"Sinai", "James", "John"}
sports_club = {"Sinai", "David", "Jb"}

print("Science Club:", science_club)
print("Sports Club:", sports_club)

print("Common Members:", science_club & sports_club)
print("Only in Science Club:", science_club - sports_club)
print("Only in Sports Club:", sports_club - science_club)
